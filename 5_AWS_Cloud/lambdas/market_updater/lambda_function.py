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

Author: Trilha dos Juros — Arquitetura AWS v2.0
"""

import json
import os
import re
import logging
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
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
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
        "Accept": "application/json"
    }
    try:
        res = requests.get(url, headers=headers, timeout=12)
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


def fetch_yahoo_currencies():
    """Motor 2 (Resiliente AWS): Busca cotações de moedas e Bitcoin via Yahoo Finance."""
    logger.info("[Moedas Motor 2] Buscando câmbio e BTC via Yahoo Finance...")
    fx_map = {
        "USD": ("USDBRL=X", "Dollar", True),
        "EUR": ("EURBRL=X", "Euro", True),
        "GBP": ("GBPBRL=X", "Pound Sterling", False),
        "ARS": ("ARSBRL=X", "Argentine Peso", False),
        "CAD": ("CADBRL=X", "Canadian Dollar", False),
        "AUD": ("AUDBRL=X", "Australian Dollar", False),
        "JPY": ("JPYBRL=X", "Japanese Yen", False),
        "CNY": ("CNYBRL=X", "Renminbi", False),
    }

    quotes = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        futures = {executor.submit(fetch_yahoo_quote, sym): code for code, (sym, _, _) in fx_map.items()}
        futures[executor.submit(fetch_yahoo_quote, "BTC-USD")] = "BTC_USD"
        for future in concurrent.futures.as_completed(futures):
            code = futures[future]
            q = future.result()
            if q and q.get("price"):
                quotes[code] = q

    if "USD" not in quotes or "EUR" not in quotes:
        logger.warning("[Moedas Motor 2] Yahoo Finance falhou para USD/EUR.")
        return None, None

    currencies = {"source": "BRL"}
    for code, (_, name, has_sell) in fx_map.items():
        q = quotes.get(code)
        if q:
            price = round(float(q["price"]), 4)
            currencies[code] = {
                "name": name,
                "buy": price,
                "sell": round(price * 1.0005, 4) if has_sell else None,
                "variation": round(float(q["change_percent"]), 2)
            }

    usd_buy = currencies["USD"]["buy"]
    btc_q = quotes.get("BTC_USD")
    btc_usd = round(float(btc_q["price"]), 2) if btc_q else 0.0
    btc_var = round(float(btc_q["change_percent"]), 2) if btc_q else 0.0
    btc_brl = round(btc_usd * usd_buy, 2) if btc_usd else 0.0

    if btc_brl > 0:
        currencies["BTC"] = {
            "name": "Bitcoin",
            "buy": btc_brl,
            "sell": btc_brl,
            "variation": btc_var
        }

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
            "last": btc_brl,
            "buy": btc_brl,
            "sell": btc_brl,
            "variation": btc_var
        }
    }

    logger.info(f"[Moedas Motor 2] Sucesso via Yahoo: USD={usd_buy} | EUR={currencies['EUR']['buy']} | BTC=${btc_usd}")
    return currencies, bitcoin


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
                    is_fx = str(symbol).endswith("=X")
                    decimals = 4 if is_fx else 2
                    return {
                        "price": round(float(current_price), decimals),
                        "prev_close": round(float(prev_close), decimals),
                        "change_price": round(float(diff), decimals),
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


# =============================================================================
# ÁGORA INVESTIMENTOS — LIVES AUTOMATION (ZERO CUSTO / NATIVO AWS)
# =============================================================================

AGORA_CHANNEL_ID = "UCWbptFn7mT9OMHX4ErtenJg"
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

LIVES_CONFIG = [
    {
        "id": "morning_call",
        "titulo_display": "Morning Call",
        "horario": "08h30",
        "keywords": ["Morning Call", "Morning"],
        "descricao": "Análise pré-abertura do mercado com especialistas da Ágora Investimentos.",
        "categoria_label": "Ao Vivo · 08h30"
    },
    {
        "id": "sala_do_trade",
        "titulo_display": "Sala do Trade",
        "horario": "09h00",
        "keywords": ["Sala do Trade", "Day Trade", "Trade ao Vivo"],
        "descricao": "Operações ao vivo e análise técnica do mercado em tempo real.",
        "categoria_label": "Ao Vivo · 09h00"
    },
    {
        "id": "fechamento",
        "titulo_display": "Fechamento de Mercado",
        "horario": "18h00",
        "keywords": ["Fechamento de Mercado", "Fechamento"],
        "descricao": "Resumo do pregão e perspectivas para o próximo dia de mercado.",
        "categoria_label": "Ao Vivo · 18h00"
    }
]

FALLBACK_DATA = {
    "morning_call": {
        "video_id": "ex_aulRjo3o",
        "titulo_completo": "Morning Call - Análise Pré-Abertura",
        "tema_do_dia": "Análise de Pré-Abertura"
    },
    "sala_do_trade": {
        "video_id": "GKPhBApnJS8",
        "titulo_completo": "Sala do Trade – Day Trade ao Vivo",
        "tema_do_dia": "Operações e Análise Técnica"
    },
    "fechamento": {
        "video_id": "vnbkdP8QDjI",
        "titulo_completo": "Fechamento de Mercado - Resumo do Pregão",
        "tema_do_dia": "Resumo do Pregão & Perspectivas"
    }
}


def extract_live_topic(raw_title: str, program_name: str) -> str:
    """Extrai a manchete/tema dinâmico do dia a partir do título do YouTube."""
    if not raw_title:
        return program_name

    cleaned = re.sub(r'[\s\-|–—:]+\d{1,2}/\d{1,2}(?:/\d{2,4})?\s*$', '', raw_title, flags=re.IGNORECASE).strip()

    if cleaned.lower() in [program_name.lower(), "fechamento", "fechamento de mercado", "morning call", "sala do trade"]:
        return program_name

    prefix_pat = r'^(?:' + re.escape(program_name) + r'|Morning\s*Call|Fechamento\s+de\s+Mercado|Fechamento|Sala\s+do\s+Trade)\s*[\-|–—:]+\s*'
    cleaned = re.sub(prefix_pat, '', cleaned, flags=re.IGNORECASE).strip()
    cleaned = re.sub(r'^[\s\-|–—:]+|[\s\-|–—:]+$', '', cleaned).strip()

    return cleaned if cleaned else program_name


def fetch_channel_streams_tab(channel_handle="@AgoraInvestimentos") -> list[dict]:
    """Busca todas as transmissões da aba /streams pública (ao vivo, agendadas e recentes)."""
    url = f"https://www.youtube.com/{channel_handle}/streams"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
    )
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            html = resp.read().decode('utf-8')
        
        init_data_match = re.search(r'var ytInitialData = ({.*?});</script>', html)
        if not init_data_match:
            return []
        
        data = json.loads(init_data_match.group(1))
        tabs = data.get('contents', {}).get('twoColumnBrowseResultsRenderer', {}).get('tabs', [])
        streams = []
        for tab in tabs:
            tab_title = tab.get('tabRenderer', {}).get('title', '')
            if tab_title in ['Ao vivo', 'Streams', 'Live']:
                contents = tab.get('tabRenderer', {}).get('content', {}).get('richGridRenderer', {}).get('contents', [])
                for item in contents:
                    content = item.get('richItemRenderer', {}).get('content', {})
                    lockup = content.get('lockupViewModel', {})
                    metadata = lockup.get('metadata', {}).get('lockupMetadataViewModel', {})
                    title = metadata.get('title', {}).get('content', '')
                    renderer_context = lockup.get('rendererContext', {})
                    video_id = renderer_context.get('commandContext', {}).get('onTap', {}).get('innertubeCommand', {}).get('watchEndpoint', {}).get('videoId', '')
                    if video_id and title:
                        streams.append({"video_id": video_id, "title": title})
        return streams
    except Exception as e:
        logger.warning(f"Aviso: Falha ao consultar aba /streams pública: {e}")
        return []


def fetch_channel_rss_videos() -> list[dict]:
    """Busca os últimos vídeos via RSS público oficial (camada secundária de redundância)."""
    url = f"https://www.youtube.com/feeds/videos.xml?channel_id={AGORA_CHANNEL_ID}"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            tree = ET.fromstring(resp.read())
            ns = {'atom': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015'}
            items = []
            for entry in tree.findall('atom:entry', ns):
                title_elem = entry.find('atom:title', ns)
                vid_elem = entry.find('yt:videoId', ns)
                if title_elem is not None and vid_elem is not None:
                    items.append({
                        "video_id": (vid_elem.text or "").strip(),
                        "title": (title_elem.text or "").strip()
                    })
            return items
    except Exception as e:
        logger.warning(f"Aviso: Falha ao consultar feed RSS público: {e}")
        return []


def search_agora_live(keywords: list[str], program_name: str, cached_streams: list[dict], cached_rss: list[dict]) -> dict | None:
    """Busca live ativa ou agendada com cascata resiliente."""
    for kw in keywords:
        kw_lower = kw.lower()
        for item in cached_streams:
            raw_title = item.get("title", "")
            if kw_lower in raw_title.lower():
                video_id = item["video_id"]
                topic = extract_live_topic(raw_title, program_name)
                logger.info(f"[LIVES] Aba /streams: '{kw}' -> {video_id} ('{topic}')")
                return {"video_id": video_id, "titulo_completo": raw_title, "tema_do_dia": topic}

    # Fallback RSS
    for kw in keywords:
        kw_lower = kw.lower()
        for item in cached_rss:
            raw_title = item.get("title", "")
            if kw_lower in raw_title.lower():
                video_id = item["video_id"]
                topic = extract_live_topic(raw_title, program_name)
                logger.info(f"[LIVES] RSS: '{kw}' -> {video_id} ('{topic}')")
                return {"video_id": video_id, "titulo_completo": raw_title, "tema_do_dia": topic}

    return None


def collect_agora_lives() -> dict:
    """Coleta e monta o payload completo das lives da Ágora."""
    now_brt = datetime.now(BRT)
    cached_streams = fetch_channel_streams_tab()
    cached_rss = fetch_channel_rss_videos()

    lives = []
    for cfg in LIVES_CONFIG:
        found = search_agora_live(cfg["keywords"], cfg["titulo_display"], cached_streams, cached_rss)
        is_fallback = found is None

        if not is_fallback:
            video_id = found["video_id"]
            titulo_completo = found.get("titulo_completo") or cfg["titulo_display"]
            tema_do_dia = found.get("tema_do_dia") or cfg["titulo_display"]
        else:
            fb = FALLBACK_DATA.get(cfg["id"], {})
            video_id = fb.get("video_id", "")
            titulo_completo = fb.get("titulo_completo", cfg["titulo_display"])
            tema_do_dia = fb.get("tema_do_dia", cfg["titulo_display"])

        lives.append({
            "id": cfg["id"],
            "video_id": video_id,
            "is_fallback": is_fallback,
            "titulo_display": cfg["titulo_display"],
            "tema_do_dia": tema_do_dia,
            "titulo_completo": titulo_completo,
            "descricao": cfg["descricao"],
            "categoria_label": cfg["categoria_label"],
            "horario": cfg["horario"]
        })

    return {
        "_updated_at": now_brt.strftime("%Y-%m-%dT%H:%M:%S-03:00"),
        "_date": now_brt.strftime("%d/%m/%Y"),
        "lives": lives
    }


def persist_lives_to_dynamodb(lives_data: dict) -> None:
    """Persiste o payload de lives da Ágora no DynamoDB com TTL de 7 dias."""
    now_brt = datetime.now(BRT)
    item = {
        "record_type": "LIVES_DATA",
        "date_key": now_brt.strftime("%Y-%m-%d"),
        "last_update": now_brt.strftime("%Y-%m-%d %H:%M:%S BRT"),
        "payload": json.dumps(lives_data, ensure_ascii=False),
        "ttl": int((now_brt + timedelta(days=7)).timestamp())
    }
    table.put_item(Item=item)
    logger.info(f"Dados de Lives persistidos no DynamoDB (Tabela: {TABLE_NAME})")


def lambda_handler(event, context):
    """Entrypoint da AWS Lambda."""
    logger.info(f"[market_updater v2.0] Iniciando execução — {datetime.now(BRT).strftime('%Y-%m-%d %H:%M:%S BRT')}")

    try:
        # 1. Coleta Moedas & Cripto (Motor 1: AwesomeAPI -> Motor 2: Yahoo Finance -> Fallback)
        currencies, bitcoin = fetch_awesome_currencies()
        if not currencies:
            logger.warning("AwesomeAPI indisponível na AWS. Acionando Motor 2 (Yahoo Finance FX/Cripto)...")
            currencies, bitcoin = fetch_yahoo_currencies()
        if not currencies:
            logger.error("Todos os motores de câmbio falharam. Usando fallback de emergência.")
            currencies = {
                "source": "BRL",
                "USD": {"name": "Dollar", "buy": 5.75, "sell": 5.76, "variation": 0.0},
                "EUR": {"name": "Euro", "buy": 6.15, "sell": 6.16, "variation": 0.0},
                "GBP": {"name": "Pound Sterling", "buy": 7.30, "sell": None, "variation": 0.0},
                "BTC": {"name": "Bitcoin", "buy": 265000.0, "sell": 265000.0, "variation": 0.0}
            }
            bitcoin = {
                "blockchain_info": {"name": "Blockchain.info", "format": ["USD", "en_US"], "last": 46000.0, "buy": 46000.0, "sell": 46000.0, "variation": 0.0},
                "mercadobitcoin": {"name": "Mercado Bitcoin", "format": ["BRL", "pt_BR"], "last": 265000.0, "buy": 265000.0, "sell": 265000.0, "variation": 0.0}
            }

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
                "selic_daily": selic_val,
                "cdi_daily": cdi_val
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

        # 5. Coleta e Persiste Lives da Ágora (Isolamento de Falha Não-Fatal)
        lives_synced = 0
        try:
            lives_payload = collect_agora_lives()
            if lives_payload and lives_payload.get("lives"):
                persist_lives_to_dynamodb(lives_payload)
                lives_synced = len(lives_payload["lives"])
                logger.info(f"Lives Ágora sincronizadas com sucesso no DynamoDB: {lives_synced} lives")
        except Exception as e_lives:
            logger.warning(f"Aviso: Falha não fatal ao coletar lives da Ágora: {e_lives}")

        usd = currencies.get("USD", {})
        ibov = stocks.get("IBOVESPA", {})
        logger.info(f"Dólar: R$ {usd.get('buy')} | Ibov: {ibov.get('points')} pts | Tickers: {len(fii_quotes)} | Lives: {lives_synced}")

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Market data e Lives (Zero Custo) atualizados com sucesso.",
                "tickers_synced": len(fii_quotes),
                "lives_synced": lives_synced,
                "usd_buy": usd.get("buy"),
                "ibov_points": ibov.get("points")
            })
        }

    except Exception as e:
        logger.exception(f"Erro crítico no market_updater: {e}")
        return {"statusCode": 500, "body": f"Erro interno: {e}"}
