"""
Lambda: market_updater (v2.0 — Custo Zero $0/mês)
Substitui 100% a API paga da HG Brasil na AWS Cloud.

Responsabilidade:
  - Busca cotações de moedas e Bitcoin via AwesomeAPI
  - Busca índices globais e ações/FIIs da B3 via Yahoo Finance REST API
  - Aplica overrides de Selic/CDI a partir de parâmetros SSM Parameter Store
  - Persiste os dados consolidados na tabela DynamoDB 'trilha-market-data'
  - Nunca mais depende de chave ou plano pago da HG Brasil

Acionamento: Amazon EventBridge (Cron: 08:00, 12:00, 18:00 BRT)
Custo: $0.00 (Free Tier vitalício AWS)

Author: Trilha dos Juros — Arquitetura AWS v2.0 | Account: 376129883634
"""

import json
import os
import logging
import concurrent.futures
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

HEADERS_YAHOO = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Accept": "application/json"
}

FII_NAMES = {
    "MXRF11": {"name": "FII Maxi Ren", "company": "Maxi Renda Fundo Investimento Imobiliario FII", "kind": "fii"},
    "HGLG11": {"name": "FII HGLG Pax", "company": "Pátria Log Fundo Investimento Imobiliário", "kind": "fii"},
    "XPML11": {"name": "FII XP Malls", "company": "XP Malls Fundo Investimento Imobiliario", "kind": "fii"},
    "BTLG11": {"name": "FII BTG Log", "company": "BTG Pactual Logística FII", "kind": "fii"},
    "KNCR11": {"name": "FII Kinea Rend", "company": "Kinea Rendimentos Imobiliários FII", "kind": "fii"},
    "PETR4":  {"name": "Petrobras", "company": "Petróleo Brasileiro S.A. Petrobras", "kind": "stock"},
    "VALE3":  {"name": "Vale", "company": "Vale S.A.", "kind": "stock"},
    "ITUB4":  {"name": "Itaú Unibanco", "company": "Itaú Unibanco Holding S.A.", "kind": "stock"}
}

# Clientes AWS (inicializados fora do handler para reutilização entre invocações quentes)
dynamodb = boto3.resource("dynamodb", region_name=REGION)
ssm = boto3.client("ssm", region_name=REGION)
table = dynamodb.Table(TABLE_NAME)


def get_ssm_parameter(name: str, default=None):
    """Lê parâmetro do SSM Parameter Store."""
    try:
        response = ssm.get_parameter(Name=name, WithDecryption=True)
        return response["Parameter"]["Value"]
    except ClientError as e:
        if e.response["Error"]["Code"] == "ParameterNotFound":
            logger.info(f"SSM Parameter '{name}' não configurado. Usando default: {default}")
        else:
            logger.warning(f"Erro ao ler SSM '{name}': {e}")
        return default


def fetch_awesome_currencies():
    """Busca cotações de moedas e Bitcoin em tempo real via AwesomeAPI (100% Grátis)."""
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,GBP-BRL,ARS-BRL,CAD-BRL,AUD-BRL,JPY-BRL,CNY-BRL,BTC-BRL"
    logger.info("Buscando moedas via AwesomeAPI...")
    try:
        res = requests.get(url, timeout=12)
        if res.ok:
            data = res.json()
            currencies = {
                "source": "BRL",
                "USD": {
                    "name": "Dollar",
                    "buy": round(float(data.get("USDBRL", {}).get("bid", 5.10)), 4),
                    "sell": round(float(data.get("USDBRL", {}).get("ask", 5.11)), 4),
                    "variation": round(float(data.get("USDBRL", {}).get("pctChange", 0.0)), 3)
                },
                "EUR": {
                    "name": "Euro",
                    "buy": round(float(data.get("EURBRL", {}).get("bid", 5.90)), 4),
                    "sell": round(float(data.get("EURBRL", {}).get("ask", 5.91)), 4),
                    "variation": round(float(data.get("EURBRL", {}).get("pctChange", 0.0)), 3)
                },
                "GBP": {
                    "name": "Pound Sterling",
                    "buy": round(float(data.get("GBPBRL", {}).get("bid", 6.85)), 4),
                    "sell": None,
                    "variation": round(float(data.get("GBPBRL", {}).get("pctChange", 0.0)), 3)
                },
                "ARS": {
                    "name": "Argentine Peso",
                    "buy": round(float(data.get("ARSBRL", {}).get("bid", 0.0035)), 4),
                    "sell": None,
                    "variation": round(float(data.get("ARSBRL", {}).get("pctChange", 0.0)), 3)
                },
                "CAD": {
                    "name": "Canadian Dollar",
                    "buy": round(float(data.get("CADBRL", {}).get("bid", 3.65)), 4),
                    "sell": None,
                    "variation": round(float(data.get("CADBRL", {}).get("pctChange", 0.0)), 3)
                },
                "AUD": {
                    "name": "Australian Dollar",
                    "buy": round(float(data.get("AUDBRL", {}).get("bid", 3.55)), 4),
                    "sell": None,
                    "variation": round(float(data.get("AUDBRL", {}).get("pctChange", 0.0)), 3)
                },
                "JPY": {
                    "name": "Japanese Yen",
                    "buy": round(float(data.get("JPYBRL", {}).get("bid", 0.033)), 4),
                    "sell": None,
                    "variation": round(float(data.get("JPYBRL", {}).get("pctChange", 0.0)), 3)
                },
                "CNY": {
                    "name": "Renminbi",
                    "buy": round(float(data.get("CNYBRL", {}).get("bid", 0.75)), 4),
                    "sell": None,
                    "variation": round(float(data.get("CNYBRL", {}).get("pctChange", 0.0)), 3)
                },
                "BTC": {
                    "name": "Bitcoin",
                    "buy": round(float(data.get("BTCBRL", {}).get("bid", 350000.0)), 2),
                    "sell": round(float(data.get("BTCBRL", {}).get("ask", 350000.0)), 2),
                    "variation": round(float(data.get("BTCBRL", {}).get("pctChange", 0.0)), 2)
                }
            }
            
            btc_val = currencies["BTC"]["buy"]
            usd_val = currencies["USD"]["buy"] or 5.10
            btc_usd = round(btc_val / usd_val, 2)
            btc_var = currencies["BTC"]["variation"]

            bitcoin = {
                "blockchain_info": {
                    "name": "Blockchain.info",
                    "format": ["USD", "en_US"],
                    "last": btc_usd,
                    "buy": btc_usd,
                    "sell": btc_usd,
                    "variation": btc_var
                },
                "mercadobitcoin": {
                    "name": "Mercado Bitcoin",
                    "format": ["BRL", "pt_BR"],
                    "last": btc_val,
                    "buy": btc_val,
                    "sell": currencies["BTC"]["sell"],
                    "variation": btc_var
                }
            }
            return currencies, bitcoin
    except Exception as e:
        logger.warning(f"Erro AwesomeAPI: {e}")
    return None, None


def fetch_yahoo_quote(symbol):
    """Busca cotação e variação via Yahoo Finance REST API."""
    try:
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?interval=1d&range=1d"
        res = requests.get(url, headers=HEADERS_YAHOO, timeout=8)
        if res.ok:
            data = res.json()
            result = data.get("chart", {}).get("result", [])
            if result:
                meta = result[0].get("meta", {})
                current_price = meta.get("regularMarketPrice")
                prev_close = meta.get("chartPreviousClose") or meta.get("previousClose") or current_price
                
                if current_price is not None and prev_close:
                    diff = current_price - prev_close
                    pct_change = round((diff / prev_close) * 100, 2) if prev_close else 0.0
                    return {
                        "price": round(float(current_price), 2),
                        "prev_close": round(float(prev_close), 2),
                        "change_price": round(float(diff), 2),
                        "change_percent": pct_change,
                        "volume": meta.get("regularMarketVolume", 0) or 0
                    }
    except Exception as e:
        logger.warning(f"Falha Yahoo quote {symbol}: {e}")
    return None


def fetch_all_stocks_and_fiis():
    """Busca índices mundiais e cotações da B3 em paralelo."""
    logger.info("Buscando índices globais e ativos B3...")
    
    indices_map = {
        "IBOVESPA": ("^BVSP", "BM&F BOVESPA", "Sao Paulo, Brazil"),
        "IFIX":     ("IFIX.SA", "Índice de Fundos Imobiliários B3", "Sao Paulo, Brazil"),
        "NASDAQ":   ("^IXIC", "NASDAQ Stock Market", "New York City, United States"),
        "DOWJONES": ("^DJI", "Dow Jones Industrial Average", "New York City, United States"),
        "CAC":      ("^FCHI", "CAC 40", "Paris, French"),
        "NIKKEI":   ("^N225", "Nikkei 225", "Tokyo, Japan")
    }

    stocks = {}
    fii_quotes = {}
    now_str = datetime.now(BRT).strftime("%Y-%m-%d %H:%M:%S")

    # 1. Busca Índices
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
        futures_indices = {executor.submit(fetch_yahoo_quote, symbol): (key, name, loc) for key, (symbol, name, loc) in indices_map.items()}
        for future in concurrent.futures.as_completed(futures_indices):
            key, name, loc = futures_indices[future]
            q = future.result()
            if q:
                stocks[key] = {
                    "name": name,
                    "location": loc,
                    "points": q["price"],
                    "variation": q["change_percent"]
                }
            else:
                if key == "IBOVESPA":
                    stocks[key] = {"name": name, "location": loc, "points": 168000.0, "variation": 0.0}

    # 2. Busca FIIs e Blue Chips
    tickers = ["MXRF11", "HGLG11", "XPML11", "BTLG11", "KNCR11", "PETR4", "VALE3", "ITUB4"]
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
        futures_fiis = {executor.submit(fetch_yahoo_quote, f"{t}.SA"): t for t in tickers}
        for future in concurrent.futures.as_completed(futures_fiis):
            t = futures_fiis[future]
            q = future.result()
            info = FII_NAMES.get(t, {"name": t, "company": t, "kind": "fii"})
            if q:
                fii_quotes[t] = {
                    "kind": info["kind"],
                    "symbol": t,
                    "name": info["name"],
                    "company_name": info["company"],
                    "price": q["price"],
                    "change_percent": q["change_percent"],
                    "change_price": q["change_price"],
                    "volume": q["volume"],
                    "currency": "BRL",
                    "updated_at": now_str
                }

    return stocks, fii_quotes


def persist_to_dynamodb(data: dict) -> None:
    """Persiste o payload de mercado no DynamoDB."""
    now_brt = datetime.now(BRT)
    item = {
        "record_type": "MARKET_DATA",
        "date_key": now_brt.strftime("%Y-%m-%d"),
        "last_update": now_brt.strftime("%Y-%m-%d %H:%M:%S BRT"),
        "payload": json.dumps(data, ensure_ascii=False),
        "ttl": int((now_brt + timedelta(hours=24)).timestamp())
    }
    table.put_item(Item=item)
    logger.info(f"Dados de mercado persistidos no DynamoDB (Tabela: {TABLE_NAME})")


def lambda_handler(event, context):
    """Entrypoint da AWS Lambda."""
    logger.info(f"[market_updater v2.0] Iniciando execução — {datetime.now(BRT).strftime('%Y-%m-%d %H:%M:%S BRT')}")

    try:
        # 1. Coleta Moedas & Cripto
        currencies, bitcoin = fetch_awesome_currencies()
        if not currencies:
            currencies = {"USD": {"name": "Dollar", "buy": 5.10, "variation": 0.0}}
            bitcoin = {}

        # 2. Coleta Índices e Ações
        stocks, fii_quotes = fetch_all_stocks_and_fiis()

        # 3. Taxas Oficiais (Selic/CDI) & SSM Overrides
        now_date_str = datetime.now(BRT).strftime("%Y-%m-%d")
        now_time_str = datetime.now(BRT).strftime("%H:%M")
        
        selic_val = 13.75
        cdi_val = 13.65

        # Tenta obter taxa real oficial do Banco Central (SGS série 432)
        try:
            bcb_res = requests.get("https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados/ultimos/1?formato=json", timeout=8)
            if bcb_res.ok:
                bcb_data = bcb_res.json()
                if bcb_data and len(bcb_data) > 0:
                    s_val = float(bcb_data[0]["valor"])
                    if 0 < s_val < 50:
                        selic_val = s_val
                        cdi_val = round(selic_val - 0.10, 2)
                        logger.info(f"Taxa Selic obtida do BCB SGS: {selic_val}% (CDI: {cdi_val}%)")
        except Exception as e:
            logger.warning(f"Erro ao consultar BCB SGS: {e}")

        # SSM Overrides (se configurado com número específico diferente de 'auto')
        ssm_selic = get_ssm_parameter("/trilha-dos-juros/selic_override")
        if ssm_selic and str(ssm_selic).strip().lower() not in ("auto", "none", ""):
            try:
                selic_val = float(ssm_selic)
            except ValueError:
                pass

        ssm_cdi = get_ssm_parameter("/trilha-dos-juros/cdi_override")
        if ssm_cdi and str(ssm_cdi).strip().lower() not in ("auto", "none", ""):
            try:
                cdi_val = float(ssm_cdi)
            except ValueError:
                pass

        taxes = [
            {
                "date": now_date_str,
                "cdi": cdi_val,
                "selic": selic_val,
                "daily_factor": 0.0,
                "selic_daily": round(selic_val + 0.15, 2),
                "cdi_daily": round(cdi_val + 0.15, 2)
            }
        ]

        market_data = {
            "by": "trilha_zero_cost_aws_engine",
            "valid_key": True,
            "results": {
                "time": now_time_str,
                "currencies": currencies,
                "stocks": stocks,
                "available_sources": ["BRL"],
                "bitcoin": bitcoin,
                "taxes": taxes,
                "fii_quotes": fii_quotes
            }
        }

        # 4. Persiste no DynamoDB
        persist_to_dynamodb(market_data)

        usd = currencies.get("USD", {})
        ibov = stocks.get("IBOVESPA", {})
        logger.info(f"Dólar: R$ {usd.get('buy')} | Ibov: {ibov.get('points')} pts | Tickers: {len(fii_quotes)}")

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Market data (Zero Custo) atualizado com sucesso.",
                "tickers_synced": len(fii_quotes),
                "usd_buy": usd.get("buy"),
                "ibov_points": ibov.get("points")
            })
        }

    except Exception as e:
        logger.exception(f"Erro crítico no market_updater: {e}")
        return {"statusCode": 500, "body": f"Erro interno: {e}"}
