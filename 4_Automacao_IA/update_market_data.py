"""
update_market_data.py — Trilha dos Juros (v2.0 - Arquitetura Custo Zero)

Substitui 100% a API paga da HG Brasil (economia de R$ 25,00/mês):
  - Moedas & Cripto: AwesomeAPI (USD, EUR, GBP, ARS, CAD, AUD, JPY, CNY, BTC)
  - Índices & Ações/FIIs B3: Yahoo Finance REST / yfinance
  - Taxas Oficiais: Banco Central do Brasil SGS + macro_context.json overrides
  - Saída: 3_Front_End/hg.json (Preserva 100% do schema legado com Nuclear Safety)
"""

import sys
import os
import json
import time
import requests
import concurrent.futures
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv

# Configuração de Fuso BRT e Encoding
BRT = timezone(timedelta(hours=-3))
load_dotenv()

if hasattr(sys.stdout, 'reconfigure'):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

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

def fetch_awesome_currencies():
    """Busca cotações de moedas e Bitcoin em tempo real via AwesomeAPI (100% Grátis)."""
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,GBP-BRL,ARS-BRL,CAD-BRL,AUD-BRL,JPY-BRL,CNY-BRL,BTC-BRL"
    print("-> [AwesomeAPI] Buscando moedas e criptomoedas em tempo real...")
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
        print(f"   ! [AwesomeAPI] Falha: {e}")
    return None, None


def fetch_yahoo_quote(symbol, is_index=False):
    """Busca cotação e variação de ativo ou índice via Yahoo Finance REST API (100% Grátis)."""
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
        pass
    return None


def fetch_all_stocks_and_fiis():
    """Busca índices mundiais e cotações da B3 em paralelo via Yahoo Finance."""
    print("-> [Yahoo Finance] Buscando índices globais e ativos B3 em paralelo...")
    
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
        futures_indices = {executor.submit(fetch_yahoo_quote, symbol, True): (key, name, loc) for key, (symbol, name, loc) in indices_map.items()}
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
                # Fallback de segurança para IBOVESPA se indisponível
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

    print(f"   - {len(stocks)} índices e {len(fii_quotes)} ativos B3 sincronizados com sucesso.")
    return stocks, fii_quotes


def update_hg_data():
    """Função Principal: Executa coleta multi-fonte gratuita e gera hg.json resiliente."""
    print("\n[Trilha dos Juros] Iniciando Sincronizador de Mercado (Zero Custo $0/mês)...")
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dest_path = os.path.abspath(os.path.join(script_dir, "..", "3_Front_End", "hg.json"))

    # Carrega dados existentes para fallback de emergência (Nuclear Safety)
    existing_data = {}
    if os.path.exists(dest_path):
        try:
            with open(dest_path, "r", encoding="utf-8") as f:
                existing_data = json.load(f)
        except Exception as e:
            print(f"   ! Aviso ao ler hg.json existente: {e}")

    # 1. Coleta Moedas & Cripto
    currencies, bitcoin = fetch_awesome_currencies()
    if not currencies:
        currencies = existing_data.get("results", {}).get("currencies", {})
        bitcoin = existing_data.get("results", {}).get("bitcoin", {})

    # 2. Coleta Índices e Ações B3
    stocks, fii_quotes = fetch_all_stocks_and_fiis()
    if not stocks:
        stocks = existing_data.get("results", {}).get("stocks", {})
    if not fii_quotes:
        fii_quotes = existing_data.get("results", {}).get("fii_quotes", {})

    # 3. Taxas Oficiais (Selic / CDI) & Overrides
    now_date_str = datetime.now(BRT).strftime("%Y-%m-%d")
    now_time_str = datetime.now(BRT).strftime("%H:%M")
    
    selic_val = 13.75
    cdi_val = 13.65

    # Tenta obter taxa real diretamente da API oficial do Banco Central (SGS série 432)
    try:
        bcb_res = requests.get("https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados/ultimos/1?formato=json", timeout=10)
        if bcb_res.ok:
            bcb_data = bcb_res.json()
            if bcb_data and len(bcb_data) > 0:
                s_val = float(bcb_data[0]["valor"])
                if 0 < s_val < 50:
                    selic_val = s_val
                    cdi_val = round(selic_val - 0.10, 2)
                    print(f"-> [BCB SGS] Taxa Selic oficial obtida: {selic_val}% (CDI: {cdi_val}%)")
    except Exception as be:
        print(f"   ! Aviso ao consultar BCB SGS: {be}")

    macro_path = os.path.join(script_dir, "macro_context.json")
    if os.path.exists(macro_path):
        try:
            with open(macro_path, "r", encoding="utf-8") as f:
                macro = json.load(f)
                if macro.get("selic_override") is not None:
                    selic_val = float(macro["selic_override"])
                if macro.get("cdi_override") is not None:
                    cdi_val = float(macro["cdi_override"])
        except Exception as me:
            print(f"   ! Aviso no macro_context: {me}")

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

    # Monta árvore JSON final preservando rigorosamente o schema
    output = {
        "by": "trilha_zero_cost_engine",
        "valid_key": True,
        "results": {
            "time": now_time_str,
            "currencies": currencies,
            "stocks": stocks,
            "available_sources": ["BRL"],
            "bitcoin": bitcoin or {},
            "taxes": taxes,
            "fii_quotes": fii_quotes
        }
    }

    # Salva no front-end
    with open(dest_path, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=4)

    print(f"\n[OK] SUCESSO! Cotacoes consolidadas gravadas em: {dest_path}")
    
    # Resumo visual
    usd = currencies.get("USD", {})
    btc = currencies.get("BTC", {})
    ibov = stocks.get("IBOVESPA", {})
    print(f"   -> Dolar: R$ {usd.get('buy')} ({usd.get('variation')}%)")
    print(f"   -> Bitcoin: R$ {btc.get('buy'):,.2f} ({btc.get('variation')}%)")
    print(f"   -> Ibovespa: {ibov.get('points'):,.2f} pts ({ibov.get('variation')}%)")
    print(f"   -> Selic: {selic_val}% | CDI: {cdi_val}%")
    print(f"   -> FIIs e Acoes sincronizados: {list(fii_quotes.keys())}")


if __name__ == "__main__":
    update_hg_data()
