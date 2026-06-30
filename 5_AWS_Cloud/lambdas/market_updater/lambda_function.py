"""
Lambda: market_updater
Versão Serverless de: 4_Automacao_IA/update_market_data.py
Substitui Workflow: .github/workflows/atualizar_mercado_hg.yml

Responsabilidade:
  - Busca cotações em tempo real via HG Brasil API (Câmbio, Ibovespa, FIIs, Ações)
  - Aplica overrides de Selic/CDI a partir de parâmetros SSM Parameter Store (ex-macro_context.json)
  - Persiste os dados consolidados na tabela DynamoDB 'trilha-market-data'
  - Nunca mais commita JSON no repositório Git

Acionamento: Amazon EventBridge (Cron: 08:00, 12:00, 18:00 BRT)
Custo estimado: ~$0.00 (Free Tier vitalício: 1M invocações/mês)

Author: Trilha dos Juros — Arquitetura AWS v1.0 | Account: 376129883634
"""

import json
import os
import logging
from datetime import datetime, timezone, timedelta
import boto3
import requests
from botocore.exceptions import ClientError

# Configuração de logging estruturado (CloudWatch)
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Constantes
REGION = "us-east-1"
TABLE_NAME = "trilha-market-data"
BRT = timezone(timedelta(hours=-3))

# Tickers de FIIs e Ações monitorados (sincronizado com o original)
TICKERS = ["MXRF11", "HGLG11", "XPML11", "BTLG11", "KNCR11", "PETR4", "VALE3", "ITUB4"]

# Clientes AWS (inicializados fora do handler para reutilização entre invocações quentes)
dynamodb = boto3.resource("dynamodb", region_name=REGION)
ssm = boto3.client("ssm", region_name=REGION)
table = dynamodb.Table(TABLE_NAME)


def get_ssm_parameter(name: str, default=None):
    """Lê parâmetro do SSM Parameter Store (substitui macro_context.json)."""
    try:
        response = ssm.get_parameter(Name=name, WithDecryption=True)
        return response["Parameter"]["Value"]
    except ClientError as e:
        if e.response["Error"]["Code"] == "ParameterNotFound":
            logger.warning(f"SSM Parameter '{name}' não encontrado. Usando default: {default}")
        else:
            logger.error(f"Erro ao ler SSM '{name}': {e}")
        return default


def fetch_hg_market_data(api_key: str) -> dict:
    """Busca cotações principais (câmbio, Ibovespa, impostos/Selic) via HG Brasil."""
    url = f"https://api.hgbrasil.com/finance?key={api_key}"
    logger.info("Buscando cotações principais via HG Brasil...")

    response = requests.get(url, timeout=15)
    response.raise_for_status()
    return response.json()


def fetch_ticker_quote(api_key: str, ticker: str) -> dict | None:
    """Busca cotação individual de FII ou Ação via HG Brasil."""
    url = f"https://api.hgbrasil.com/finance/stock_price?key={api_key}&symbol={ticker}"
    try:
        res = requests.get(url, timeout=10)
        if res.ok:
            data = res.json()
            if "results" in data and ticker in data["results"]:
                return data["results"][ticker]
    except Exception as e:
        logger.warning(f"Falha ao buscar ticker {ticker}: {e}")
    return None


def apply_macro_overrides(data: dict) -> dict:
    """
    Aplica overrides de Selic e CDI vindos do SSM Parameter Store.
    Substitui a leitura do arquivo macro_context.json local.
    """
    selic_override = get_ssm_parameter("/trilha-dos-juros/selic_override")
    cdi_override = get_ssm_parameter("/trilha-dos-juros/cdi_override")

    if selic_override and "taxes" in data.get("results", {}):
        data["results"]["taxes"][0]["selic"] = float(selic_override)
        logger.info(f"[OVERRIDE] Selic forçada para {selic_override}% via SSM.")

    if cdi_override and "taxes" in data.get("results", {}):
        data["results"]["taxes"][0]["cdi"] = float(cdi_override)
        logger.info(f"[OVERRIDE] CDI forçado para {cdi_override}% via SSM.")

    return data


def persist_to_dynamodb(data: dict) -> None:
    """
    Persiste o payload de mercado no DynamoDB.
    Chave primária: record_type='MARKET_DATA' (sempre sobrescreve o registro vigente).
    """
    now_brt = datetime.now(BRT)
    item = {
        "record_type": "MARKET_DATA",           # Partition Key
        "date_key": now_brt.strftime("%Y-%m-%d"),  # Sort Key
        "last_update": now_brt.strftime("%Y-%m-%d %H:%M:%S BRT"),
        "payload": json.dumps(data, ensure_ascii=False),
        "ttl": int((now_brt + timedelta(hours=24)).timestamp())  # Auto-expira em 24h
    }
    table.put_item(Item=item)
    logger.info(f"Dados de mercado persistidos no DynamoDB (Tabela: {TABLE_NAME})")


def lambda_handler(event, context):
    """
    Entrypoint da AWS Lambda.
    Compatível com acionamento por EventBridge (Cron), API Gateway e invocação direta.
    """
    logger.info(f"[market_updater] Iniciando execução — {datetime.now(BRT).strftime('%Y-%m-%d %H:%M:%S BRT')}")

    # Recupera API Key via variável de ambiente (setada no Lambda Environment Variables)
    api_key = os.environ.get("HG_API_KEY")
    if not api_key:
        logger.critical("HG_API_KEY não configurada nas variáveis de ambiente do Lambda!")
        return {"statusCode": 500, "body": "Configuração inválida: HG_API_KEY ausente."}

    try:
        # 1. Busca dados principais de mercado
        market_data = fetch_hg_market_data(api_key)

        # 2. Busca cotações individuais de FIIs e Ações
        fii_quotes = {}
        import concurrent.futures
        
        def _fetch_wrap(t):
            return t, fetch_ticker_quote(api_key, t)
            
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
            futures = [executor.submit(_fetch_wrap, ticker) for ticker in TICKERS]
            for future in concurrent.futures.as_completed(futures):
                t, quote = future.result()
                if quote:
                    fii_quotes[t] = quote
                    logger.info(f"  ✓ {t} sincronizado.")
        market_data["results"]["fii_quotes"] = fii_quotes
        logger.info(f"Total de {len(fii_quotes)}/{len(TICKERS)} tickers sincronizados.")

        # 3. Aplica overrides macroeconômicos (Selic/CDI via SSM)
        market_data = apply_macro_overrides(market_data)

        # 4. Persiste no DynamoDB (fim dos commits de JSON no Git)
        persist_to_dynamodb(market_data)

        # Log de conferência rápida (espelha o print original)
        res = market_data.get("results", {})
        usd = res.get("currencies", {}).get("USD", {})
        ibov = res.get("stocks", {}).get("IBOVESPA", {})
        logger.info(f"Dólar: R$ {usd.get('buy')} | Ibov: {ibov.get('points')} pts")

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Market data atualizado com sucesso.",
                "tickers_synced": len(fii_quotes),
                "usd_buy": usd.get("buy"),
                "ibov_points": ibov.get("points"),
            })
        }

    except requests.exceptions.RequestException as e:
        logger.error(f"Erro de rede ao buscar HG Brasil: {e}")
        return {"statusCode": 502, "body": f"Erro de rede: {e}"}
    except Exception as e:
        logger.exception(f"Erro crítico no market_updater: {e}")
        return {"statusCode": 500, "body": f"Erro interno: {e}"}
