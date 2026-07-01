"""
Lambda: radar_runner
Versão Serverless de: 4_Automacao_IA/radar_engine.py
Substitui Workflow: .github/workflows/radar-automation.yml

Responsabilidade:
  - Extrai eventos de alto impacto do calendário econômico (Investing.com)
  - Usa arquitetura multi-motor com fallback: curl_cffi → Jina Reader → Firecrawl
  - Processa o HTML bruto com DeepSeek para extrair JSON estruturado
  - Persiste o resultado na tabela DynamoDB 'trilha-market-data' (registro RADAR_DATA)

Acionamento: Amazon EventBridge (Cron: 07:50 BRT, dias úteis)
Custo estimado: ~$0.00 (Free Tier Lambda) + custo mínimo DeepSeek por token

Author: Trilha dos Juros — Arquitetura AWS v1.0 | Account: 376129883634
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
INVESTING_CALENDAR_URL = "https://www.investing.com/economic-calendar"

# Cliente DynamoDB (fora do handler para warm-start)
dynamodb = boto3.resource("dynamodb", region_name=REGION)
table = dynamodb.Table(TABLE_NAME)


def call_deepseek(prompt: str) -> str | None:
    """Chama DeepSeek via urllib.request puro — sem SDK, sem pydantic, compatível com Lambda Linux."""
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        logger.error("DEEPSEEK_API_KEY não configurada nas variáveis do Lambda.")
        return None

    payload = json.dumps({
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "Você é um extrator JSON preciso."},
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
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["choices"][0]["message"]["content"].strip()
    except Exception as e:
        logger.error(f"Erro na chamada DeepSeek: {e}")
        return None


def fetch_html_motor1(url: str) -> str | None:
    """Motor 1: requests simples com User-Agent realista."""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }
    try:
        logger.info("[Motor 1] Tentando requests direto (Chrome UA)...")
        res = requests.get(url, headers=headers, timeout=15)
        if res.status_code == 200:
            logger.info("  [Motor 1] Sucesso!")
            return res.text
        logger.warning(f"  [Motor 1] Falha (Status {res.status_code})")
    except Exception as e:
        logger.warning(f"  [Motor 1] Exceção: {e}")
    return None


def fetch_html_motor2(url: str) -> str | None:
    """Motor 2: Jina Reader API (gratuito, contorna Cloudflare)."""
    logger.info("[Motor 2] Tentando Jina Reader API...")
    try:
        jina_url = f"https://r.jina.ai/{url}"
        jina_key = os.environ.get("JINA_API_KEY")
        headers = {"Authorization": f"Bearer {jina_key}"} if jina_key else {}
        res = requests.get(jina_url, headers=headers, timeout=20)
        if res.status_code == 200:
            logger.info("  [Motor 2] Sucesso via Jina Reader!")
            return res.text
        logger.warning(f"  [Motor 2] Falha (Status {res.status_code})")
    except Exception as e:
        logger.warning(f"  [Motor 2] Exceção: {e}")
    return None


def fetch_html_motor3(url: str) -> str | None:
    """Motor 3: Firecrawl (Lifeboat — último recurso)."""
    logger.info("[Motor 3] Tentando Firecrawl (Lifeboat)...")
    fc_key = os.environ.get("FIRECRAWL_API_KEY")
    if not fc_key:
        logger.info("  [Motor 3] Ignorado (FIRECRAWL_API_KEY não configurada).")
        return None
    try:
        fc_url = "https://api.firecrawl.dev/v1/scrape"
        payload = {"url": url, "formats": ["markdown"]}
        headers = {"Authorization": f"Bearer {fc_key}", "Content-Type": "application/json"}
        res = requests.post(fc_url, json=payload, headers=headers, timeout=30)
        if res.status_code == 200:
            content = res.json().get("data", {}).get("markdown", "")
            logger.info("  [Motor 3] Sucesso via Firecrawl!")
            return content
        logger.warning(f"  [Motor 3] Falha (Status {res.status_code})")
    except Exception as e:
        logger.warning(f"  [Motor 3] Exceção: {e}")
    return None


def extract_with_deepseek(html_content: str) -> dict | None:
    """Processa o HTML bruto com DeepSeek para extrair JSON de eventos econômicos."""
    # Otimiza o buffer para economizar tokens (espelha o original)
    if 'id="economicCalendarData"' in html_content:
        start_idx = html_content.find('id="economicCalendarData"')
        html_content = html_content[start_idx : start_idx + 250000]
    else:
        html_content = html_content[:250000]

    prompt = f"""
    Você é um extrator de dados financeiros de elite. Abaixo está o conteúdo extraído de um calendário econômico.
    Sua missão é extrair os 4 eventos de MAIOR IMPACTO (High Impact) de HOJE.
    Retorne APENAS um JSON no formato:
    {{
      "events": [
        {{
          "time": "HH:MM",
          "country": "Nome do País",
          "event": "Nome do Evento traduzido para Português",
          "atual": "Valor 'Actual' (ou '---')",
          "proj": "Valor 'Forecast' (ou '---')",
          "prev": "Valor 'Previous' (ou '---')"
        }}
      ]
    }}
    CONTEÚDO:
    {html_content}
    """

    logger.info("Chamando DeepSeek (urllib puro) para processar o HTML...")
    text_response = call_deepseek(prompt)
    if not text_response:
        return None

    # Limpeza de markdown por precaução
    if "```json" in text_response:
        text_response = text_response.split("```json")[1].split("```")[0]
    elif "```" in text_response:
        text_response = text_response.split("```")[1].split("```")[0]

    return json.loads(text_response)


def persist_to_dynamodb(radar_data: dict) -> None:
    """Persiste o radar econômico no DynamoDB."""
    now_brt = datetime.now(BRT)
    item = {
        "record_type": "RADAR_DATA",
        "date_key": now_brt.strftime("%Y-%m-%d"),
        "last_update": now_brt.strftime("%Y-%m-%d %H:%M:%S BRT"),
        "payload": json.dumps(radar_data, ensure_ascii=False),
        "ttl": int((now_brt + timedelta(hours=24)).timestamp()),
    }
    table.put_item(Item=item)
    logger.info(f"Radar persistido no DynamoDB (Tabela: {TABLE_NAME})")


def lambda_handler(event, context):
    """Entrypoint da AWS Lambda."""
    logger.info(
        f"[radar_runner] Iniciando — {datetime.now(BRT).strftime('%Y-%m-%d %H:%M:%S BRT')}"
    )

    # Valida configuração do DeepSeek antes de qualquer coisa
    if not os.environ.get("DEEPSEEK_API_KEY"):
        return {"statusCode": 500, "body": "DeepSeek não configurado."}

    # Cascata de motores de extração (espelha o radar_engine.py original)
    html_content = (
        fetch_html_motor1(INVESTING_CALENDAR_URL)
        or fetch_html_motor2(INVESTING_CALENDAR_URL)
        or fetch_html_motor3(INVESTING_CALENDAR_URL)
    )

    if not html_content:
        logger.error("Falha catastrófica: Todos os 3 motores de extração falharam.")
        return {"statusCode": 502, "body": "Falha total na extração do calendário econômico."}

    try:
        radar_data = extract_with_deepseek(html_content)
    except Exception as e:
        logger.error(f"Erro no processamento DeepSeek: {e}")
        return {"statusCode": 500, "body": f"Erro no DeepSeek: {e}"}

    if not radar_data or "events" not in radar_data:
        logger.error("DeepSeek retornou payload inválido ou vazio.")
        return {"statusCode": 502, "body": "Payload inválido do DeepSeek."}

    # Enriquece os eventos com data e impacto (espelha o original)
    current_date_short = datetime.now(BRT).strftime("%d/%m")
    for ev in radar_data["events"]:
        ev["date"] = current_date_short
        ev["impact"] = "High"

    radar_data["last_update"] = datetime.now(BRT).strftime("%d/%m/%Y %H:%M:%S")

    persist_to_dynamodb(radar_data)

    logger.info(f"Sucesso! {len(radar_data['events'])} eventos de alto impacto extraídos.")
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Radar econômico atualizado com sucesso.",
            "events_count": len(radar_data["events"]),
        }),
    }
