"""
Lambda: radar_runner (v2.0 — Arquitetura JSON Estruturado Dual-Engine)
Versão Serverless de: 4_Automacao_IA/radar_engine.py

Responsabilidade:
  - Extrai eventos econômicos de alto impacto do dia (BR, US, EU, GB, JP, CN)
  - Arquitetura multi-motor 100% JSON estruturado (sem bloqueios Cloudflare):
      Motor 1 (Primário): TradingView Economic Calendar API (inclui Brasil/BR)
      Motor 2 (Fallback): Faireconomy / ForexFactory JSON Feed
  - Traduz os títulos selecionados para Português (PT-BR) via DeepSeek
    (com fallback gracioso para título original se DeepSeek estiver indisponível)
  - Persiste o resultado na tabela DynamoDB 'trilha-market-data' (registro RADAR_DATA)
    com TTL de 7 dias para resiliência em feriados prolongados e fins de semana.

Acionamento: Amazon EventBridge (Cron: 07:50 BRT, dias úteis)
Custo estimado: ~$0.00 (Free Tier Lambda) + custo mínimo DeepSeek (~200 tokens/dia)

Author: Trilha dos Juros — Arquitetura AWS Serverless v2.0
"""

import json
import logging
import os
import urllib.request
import urllib.error
from datetime import datetime, timedelta, timezone
import boto3
import requests

# Logging estruturado para CloudWatch
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Constantes
REGION = "us-east-1"
TABLE_NAME = "trilha-market-data"
BRT = timezone(timedelta(hours=-3))
TRADINGVIEW_CALENDAR_URL = "https://economic-calendar.tradingview.com/events"
FAIRECONOMY_CALENDAR_URL = "https://nfs.faireconomy.media/ff_calendar_thisweek.json"
MAX_EVENTS = 6

CURRENCY_TO_COUNTRY = {
    "USD": "US",
    "EUR": "EU",
    "GBP": "GB",
    "JPY": "JP",
    "CNY": "CN",
    "BRL": "BR",
    "CAD": "CA",
    "AUD": "AU",
    "CHF": "CH",
}

# Cliente DynamoDB (fora do handler para warm-start)
dynamodb = boto3.resource("dynamodb", region_name=REGION)
table = dynamodb.Table(TABLE_NAME)


def _format_value(val, unit: str = "", scale: str = "") -> str:
    """Formata valores numéricos (actual/forecast/previous) com unidade."""
    if val is None or val == "":
        return "---"
    try:
        num = float(val)
        if num == int(num) and abs(num) >= 100:
            formatted = f"{int(num)}"
        else:
            formatted = f"{num:.2f}".rstrip("0").rstrip(".")
        suffix = f"{scale or ''}{unit or ''}".strip()
        return f"{formatted}{suffix}" if suffix else formatted
    except (ValueError, TypeError):
        return str(val).strip() or "---"


def fetch_events_tradingview(now_brt: datetime) -> list[dict] | None:
    """Motor 1: TradingView Economic Calendar API (JSON estruturado com BR, US, EU, GB, JP, CN)."""
    logger.info("[Motor 1] Consultando TradingView Economic Calendar API...")
    try:
        # Janela ampla (hoje BRT 00:00 até amanhã BRT 23:59 em UTC)
        start_brt = now_brt.replace(hour=0, minute=0, second=0, microsecond=0)
        end_brt = start_brt + timedelta(days=2)
        params = {
            "from": start_brt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
            "to": end_brt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
            "countries": "BR,US,EU,GB,JP,CN",
        }
        headers = {
            "Origin": "https://www.tradingview.com",
            "Referer": "https://www.tradingview.com/",
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/131.0.0.0 Safari/537.36"
            ),
            "Accept": "application/json",
        }
        res = requests.get(TRADINGVIEW_CALENDAR_URL, params=params, headers=headers, timeout=15)
        if res.status_code != 200:
            logger.warning(f"  [Motor 1] TradingView retornou status {res.status_code}")
            return None

        raw_events = res.json().get("result", [])
        if not raw_events:
            logger.warning("  [Motor 1] TradingView retornou lista vazia.")
            return None

        today_str = now_brt.strftime("%Y-%m-%d")
        parsed_today = []
        parsed_upcoming = []

        for ev in raw_events:
            iso_date = ev.get("date")
            if not iso_date:
                continue
            try:
                dt_utc = datetime.fromisoformat(iso_date.replace("Z", "+00:00"))
                dt_brt = dt_utc.astimezone(BRT)
            except ValueError:
                continue

            importance = ev.get("importance", -1)
            # 1 = High, 0 = Medium, -1 = Low
            if importance < 0:
                continue

            impact_label = "High" if importance >= 1 else "Medium"
            country = (ev.get("country") or "--").upper()
            unit = ev.get("unit") or ""
            scale = ev.get("scale") or ""

            item = {
                "time": dt_brt.strftime("%H:%M"),
                "date": dt_brt.strftime("%d/%m"),
                "country": country,
                "event": (ev.get("title") or "").strip(),
                "atual": _format_value(ev.get("actual"), unit, scale),
                "proj": _format_value(ev.get("forecast"), unit, scale),
                "prev": _format_value(ev.get("previous"), unit, scale),
                "impact": impact_label,
                "_priority": (
                    0 if importance >= 1 else 1,
                    0 if country in ("BR", "US") else 1,
                    dt_brt.timestamp(),
                ),
            }
            if not item["event"]:
                continue

            if dt_brt.strftime("%Y-%m-%d") == today_str:
                parsed_today.append(item)
            else:
                parsed_upcoming.append(item)

        pool = parsed_today if parsed_today else parsed_upcoming
        if not pool:
            logger.warning("  [Motor 1] Nenhum evento High/Medium encontrado na janela.")
            return None

        pool.sort(key=lambda x: x["_priority"])
        selected = pool[:MAX_EVENTS]
        # Ordena os selecionados cronologicamente por horário
        selected.sort(key=lambda x: (x["date"], x["time"]))
        for item in selected:
            item.pop("_priority", None)

        logger.info(f"  [Motor 1] Sucesso via TradingView: {len(selected)} eventos selecionados.")
        return selected

    except Exception as e:
        logger.warning(f"  [Motor 1] Exceção TradingView: {e}")
        return None


def fetch_events_faireconomy(now_brt: datetime) -> list[dict] | None:
    """Motor 2 (Fallback): Faireconomy / ForexFactory JSON Feed semanal."""
    logger.info("[Motor 2] Consultando Faireconomy / ForexFactory JSON...")
    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/131.0.0.0 Safari/537.36"
            ),
            "Accept": "application/json",
        }
        res = requests.get(FAIRECONOMY_CALENDAR_URL, headers=headers, timeout=15)
        if res.status_code != 200:
            logger.warning(f"  [Motor 2] Faireconomy retornou status {res.status_code}")
            return None

        raw_events = res.json()
        if not isinstance(raw_events, list) or not raw_events:
            logger.warning("  [Motor 2] Faireconomy retornou payload vazio.")
            return None

        today_str = now_brt.strftime("%Y-%m-%d")
        parsed_today = []
        parsed_week = []

        for ev in raw_events:
            impact = (ev.get("impact") or "").strip()
            if impact not in ("High", "Medium"):
                continue

            iso_date = ev.get("date")
            if not iso_date:
                continue
            try:
                dt_brt = datetime.fromisoformat(iso_date).astimezone(BRT)
            except ValueError:
                continue

            currency = (ev.get("country") or "").upper()
            country = CURRENCY_TO_COUNTRY.get(currency, currency[:2] or "--")

            item = {
                "time": dt_brt.strftime("%H:%M"),
                "date": dt_brt.strftime("%d/%m"),
                "country": country,
                "event": (ev.get("title") or "").strip(),
                "atual": "---",
                "proj": (ev.get("forecast") or "").strip() or "---",
                "prev": (ev.get("previous") or "").strip() or "---",
                "impact": impact,
                "_priority": (
                    0 if impact == "High" else 1,
                    0 if country in ("US", "EU", "BR") else 1,
                    dt_brt.timestamp(),
                ),
            }
            if not item["event"]:
                continue

            if dt_brt.strftime("%Y-%m-%d") == today_str:
                parsed_today.append(item)
            elif dt_brt >= now_brt - timedelta(hours=12):
                parsed_week.append(item)

        pool = parsed_today if parsed_today else parsed_week
        if not pool:
            return None

        pool.sort(key=lambda x: x["_priority"])
        selected = pool[:MAX_EVENTS]
        selected.sort(key=lambda x: (x["date"], x["time"]))
        for item in selected:
            item.pop("_priority", None)

        logger.info(f"  [Motor 2] Sucesso via Faireconomy: {len(selected)} eventos selecionados.")
        return selected

    except Exception as e:
        logger.warning(f"  [Motor 2] Exceção Faireconomy: {e}")
        return None


def translate_events_ptbr(events: list[dict]) -> list[dict]:
    """Traduz os títulos dos eventos para PT-BR financeiro via DeepSeek (fallback gracioso)."""
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key or not events:
        return events

    titles = [ev["event"] for ev in events]
    prompt = (
        "Traduza os nomes dos indicadores econômicos abaixo para Português do Brasil (PT-BR) "
        "usando terminologia concisa do mercado financeiro brasileiro (ex: 'Initial Jobless Claims' -> "
        "'Pedidos Iniciais por Seguro-Desemprego', 'ECB Interest Rate Decision' -> 'Decisão de Juros do BCE').\n"
        'Retorne APENAS JSON no formato: {"translations": ["...", "..."]} na mesma ordem.\n'
        f"LISTA: {json.dumps(titles, ensure_ascii=False)}"
    )

    payload = json.dumps({
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "Você é um tradutor financeiro PT-BR conciso. Retorne apenas JSON válido."},
            {"role": "user", "content": prompt},
        ],
        "stream": False,
        "response_format": {"type": "json_object"},
    }).encode("utf-8")

    req = urllib.request.Request(
        "https://api.deepseek.com/chat/completions",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
            parsed = json.loads(content)
            translations = parsed.get("translations", [])
            if isinstance(translations, list) and len(translations) == len(events):
                for ev, translated in zip(events, translations):
                    if isinstance(translated, str) and translated.strip():
                        ev["event"] = translated.strip()
                logger.info("Títulos traduzidos para PT-BR via DeepSeek.")
    except Exception as e:
        logger.warning(f"Tradução DeepSeek indisponível (mantendo títulos originais): {e}")

    return events


def persist_to_dynamodb(radar_data: dict, now_brt: datetime) -> None:
    """Persiste o radar econômico no DynamoDB com TTL de 7 dias."""
    item = {
        "record_type": "RADAR_DATA",
        "date_key": now_brt.strftime("%Y-%m-%d"),
        "last_update": now_brt.strftime("%Y-%m-%d %H:%M:%S BRT"),
        "payload": json.dumps(radar_data, ensure_ascii=False),
        "ttl": int((now_brt + timedelta(days=7)).timestamp()),
    }
    table.put_item(Item=item)
    logger.info(f"Radar persistido no DynamoDB (Tabela: {TABLE_NAME}, TTL: 7 dias)")


def lambda_handler(event, context):
    """Entrypoint da AWS Lambda."""
    now_brt = datetime.now(BRT)
    logger.info(f"[radar_runner v2.0] Iniciando — {now_brt.strftime('%Y-%m-%d %H:%M:%S BRT')}")

    # Cascata de motores JSON estruturados (sem scraping HTML vulnerável a Cloudflare)
    source = "tradingview"
    events = fetch_events_tradingview(now_brt)
    if not events:
        source = "faireconomy"
        events = fetch_events_faireconomy(now_brt)

    if not events:
        logger.error("Falha: Todos os motores de calendário econômico falharam.")
        return {"statusCode": 502, "body": "Falha na extração do calendário econômico."}

    events = translate_events_ptbr(events)

    radar_data = {
        "events": events,
        "source": source,
        "last_update": now_brt.strftime("%d/%m/%Y %H:%M:%S"),
    }

    persist_to_dynamodb(radar_data, now_brt)

    logger.info(f"Sucesso! {len(events)} eventos salvos (fonte: {source}).")
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Radar econômico atualizado com sucesso.",
            "source": source,
            "events_count": len(events),
        }, ensure_ascii=False),
    }
