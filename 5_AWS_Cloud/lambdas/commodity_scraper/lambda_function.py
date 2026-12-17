"""
Lambda: commodity_scraper
Versão Serverless de: 4_Automacao_IA/scraper.py
Substitui Workflow: .github/workflows/update_prices.yml

Responsabilidade:
  - Coleta cotações de 5 commodities estratégicas via Yahoo Finance (Gratuito, sem API Key)
  - Gold, Silver, Brent Oil, Coffee, Iron Ore
  - Persiste os dados na tabela DynamoDB 'trilha-market-data' (registro COMMODITY_DATA)
  - Elimina a dependência do GitHub Gist como canal de distribuição de dados

Acionamento: Amazon EventBridge (Cron: 07:45 BRT, dias úteis)
Custo estimado: ~$0.00 (Free Tier vitalício)

Author: Trilha dos Juros — Arquitetura AWS v1.0
"""

import json
import logging
from datetime import datetime, timedelta, timezone
import boto3
import requests
from botocore.exceptions import ClientError

# Logging estruturado para CloudWatch
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Constantes
REGION = "us-east-1"
TABLE_NAME = "trilha-market-data"
BRT = timezone(timedelta(hours=-3))

# Mapeamento exato do scraper.py original
SYMBOLS_MAP = {
    "gold":   "GC=F",   # Gold Futures (USD/troy oz)
    "silver": "SI=F",   # Silver Futures (USD/troy oz)
    "oil":    "BZ=F",   # Brent Crude Oil Futures (USD/barril)
    "coffee": "KC=F",   # Coffee C Futures (USD/libra)
    "iron":   "TIO=F",  # Iron Ore Futures (USD/tonelada)
}

# Headers realistas para evitar bot-detection do Yahoo Finance
YAHOO_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json",
}

# Cliente DynamoDB (fora do handler para reutilização)
dynamodb = boto3.resource("dynamodb", region_name=REGION)
table = dynamodb.Table(TABLE_NAME)


def fetch_commodity_price(key: str, ticker: str) -> dict | None:
    """
    Busca cotação individual de uma commodity via Yahoo Finance API não-oficial.
    Mesma lógica do scraper.py original — sem custo, sem chave de API.
    """
    url = f"https://query2.finance.yahoo.com/v8/finance/chart/{ticker}"
    params = {"interval": "1d", "range": "5d"}

    try:
        res = requests.get(url, headers=YAHOO_HEADERS, params=params, timeout=15)
        res.raise_for_status()
        data = res.json()

        result_block = data.get("chart", {}).get("result", [])
        if not result_block:
            logger.warning(f"{key.upper()} ({ticker}): Sem resultado no payload.")
            return None

        meta = result_block[0].get("meta", {})
        closes_raw = (
            result_block[0]
            .get("indicators", {})
            .get("quote", [{}])[0]
            .get("close", [])
        )
        valid_closes = [float(c) for c in closes_raw if c is not None and float(c) > 0]

        current_price = meta.get("regularMarketPrice")
        prev_close = meta.get("chartPreviousClose") or meta.get("previousClose")

        if current_price is None and valid_closes:
            current_price = valid_closes[-1]
        if current_price is None:
            logger.warning(f"{key.upper()} ({ticker}): regularMarketPrice ausente.")
            return None

        current_price = float(current_price)

        # Guarda de sanidade contra glitches de rollover de contratos futuros no Yahoo (ex: TIO=F)
        if valid_closes:
            last_close = valid_closes[-1]
            if last_close > 0 and abs(current_price - last_close) / last_close > 0.25:
                logger.warning(
                    f"{key.upper()} ({ticker}): anomalia detectada em regularMarketPrice "
                    f"({current_price:.2f} vs último fechamento {last_close:.2f}). Usando fechamento real."
                )
                current_price = last_close
                prev_close = valid_closes[-2] if len(valid_closes) >= 2 else last_close
            elif len(valid_closes) >= 2:
                # Prefere o penúltimo fechamento real para variação diária (evita chartPreviousClose de 5 dias atrás)
                prev_close = valid_closes[-2] if abs(current_price - last_close) / last_close < 0.0001 else last_close

        current_price = round(current_price, 2)
        variation = 0.0
        if prev_close and float(prev_close) != 0:
            variation = round(
                ((current_price - float(prev_close)) / float(prev_close)) * 100, 2
            )

        logger.info(f"  ✓ {key.upper():6s} ({ticker:10s}): {current_price:>10.2f}  |  {variation:+.2f}%")
        return {"price": current_price, "variation": variation}

    except Exception as e:
        logger.error(f"[ERRO] {key.upper()} ({ticker}): {e}")
        return None


def persist_to_dynamodb(prices: dict) -> None:
    """
    Persiste as cotações de commodities no DynamoDB.
    Substitui a atualização do GitHub Gist e do arquivo cota_hoje.json local.
    """
    now_brt = datetime.now(BRT)
    item = {
        "record_type": "COMMODITY_DATA",           # Partition Key
        "date_key": now_brt.strftime("%Y-%m-%d"),  # Sort Key
        "last_update": now_brt.strftime("%Y-%m-%d %H:%M:%S BRT"),
        "payload": json.dumps(prices, ensure_ascii=False),
        "ttl": int((now_brt + timedelta(days=7)).timestamp()),  # TTL de 7 dias para resiliência em feriados
    }
    table.put_item(Item=item)
    logger.info(f"Commodities persistidas no DynamoDB (Tabela: {TABLE_NAME})")


def lambda_handler(event, context):
    """
    Entrypoint da AWS Lambda.
    Compatível com EventBridge (Cron), API Gateway e invocação direta.
    """
    logger.info(
        f"[commodity_scraper] Iniciando — {datetime.now(BRT).strftime('%Y-%m-%d %H:%M:%S BRT')}"
    )
    logger.info("Iniciando Sincronização via Yahoo Finance (Gratuito, Sem Chave)")

    prices = {}
    for key, ticker in SYMBOLS_MAP.items():
        result = fetch_commodity_price(key, ticker)
        if result:
            prices[key] = result

    if not prices:
        logger.error("Nenhum dado de commodity obtido. Abortando persistência.")
        return {
            "statusCode": 502,
            "body": "Falha total na coleta de commodities via Yahoo Finance.",
        }

    # Adiciona metadado de horário (espelha o original)
    prices["last_update"] = datetime.now(BRT).strftime("%Y-%m-%d %H:%M:%S")

    # Persiste no DynamoDB (substitui o Gist e o arquivo local)
    persist_to_dynamodb(prices)

    logger.info(f"Sucesso! {len(prices) - 1} commodities sincronizadas.")
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Commodities atualizadas com sucesso.",
            "commodities_synced": len(prices) - 1,  # -1 para excluir last_update
            "data": prices,
        }),
    }
