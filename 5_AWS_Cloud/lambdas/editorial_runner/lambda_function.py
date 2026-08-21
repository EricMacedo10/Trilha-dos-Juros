"""
Lambda: editorial_runner
Versão Serverless de: 4_Automacao_IA/editorial_engine.py
Substitui Workflows: editorial-morning.yml, editorial-coffee.yml, editorial-evening.yml

Responsabilidade:
  - Wrapper Lambda que orquestra o motor editorial (Morning Call, Coffee Break, Evening)
  - Recebe o 'edition_type' via evento de entrada (ex: {"edition": "morning"})
  - Busca contexto de mercado do DynamoDB (market_data + commodity_data)
  - Invoca a lógica de geração de texto do editorial_engine.py (via import)
  - Persiste o feed editorial gerado na tabela 'trilha-editorial-feed'
  - Elimina dependência de commits no GitHub para publicar conteúdo

Acionamento: Amazon EventBridge
  - morning:  08:05 BRT
  - coffee:   12:47 BRT
  - evening:  17:05 BRT

Custo estimado: ~$0.00 (Free Tier Lambda) + custo de tokens DeepSeek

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
import feedparser

# Logging estruturado para CloudWatch
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Constantes
REGION = "us-east-1"
MARKET_TABLE = "trilha-market-data"
EDITORIAL_TABLE = "trilha-editorial-feed"
BRT = timezone(timedelta(hours=-3))

DIAS_SEMANA = {
    "Monday": "Segunda-feira", "Tuesday": "Terça-feira", "Wednesday": "Quarta-feira",
    "Thursday": "Quinta-feira", "Friday": "Sexta-feira", "Saturday": "Sábado", "Sunday": "Domingo",
}

MESES = {
    "January": "Janeiro", "February": "Fevereiro", "March": "Março", "April": "Abril",
    "May": "Maio", "June": "Junho", "July": "Julho", "August": "Agosto",
    "September": "Setembro", "October": "Outubro", "November": "Novembro", "December": "Dezembro"
}

# Fontes RSS idênticas ao editorial_engine.py original
NEWS_SOURCES = {
    "Brasil_Investing": "https://br.investing.com/rss/market_overview.rss",
    "Brasil_Yahoo": "https://br.financas.yahoo.com/rss",
    "Global_Yahoo": "https://finance.yahoo.com/rss/topstories",
    "InfoMoney": "https://www.infomoney.com.br/feed/",
    "Valor_Economico": "https://valor.globo.com/rss/valor/",
    "MoneyTimes": "https://www.moneytimes.com.br/feed/",
    "InvestNews": "https://investnews.com.br/feed/",
    "Forbes_Brasil": "https://forbes.com.br/feed/",
}

EDITION_CONFIG = {
    "morning": {
        "label": "Morning Call",
        "emoji": "☀️",
        "tone": "energético e otimista, focado em abrir o dia do investidor",
    },
    "coffee": {
        "label": "Coffee Break",
        "emoji": "☕",
        "tone": "analítico e didático, com foco no meio do pregão",
    },
    "evening": {
        "label": "Resumo do Dia",
        "emoji": "🌙",
        "tone": "reflexivo e conclusivo, fechando o dia do investidor",
    },
}

# Clientes AWS (warm-start)
dynamodb = boto3.resource("dynamodb", region_name=REGION)
market_table = dynamodb.Table(MARKET_TABLE)
editorial_table = dynamodb.Table(EDITORIAL_TABLE)


def call_deepseek(prompt: str) -> str | None:
    """Chama a API DeepSeek via HTTP puro (sem SDK openai/pydantic)."""
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        logger.error("DEEPSEEK_API_KEY não configurada.")
        return None

    payload = json.dumps({
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "Você é um editor financeiro sênior, preciso e didático."},
            {"role": "user", "content": prompt},
        ],
        "stream": False,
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


def fetch_market_context_from_dynamo() -> dict:
    """Lê o contexto de mercado mais recente do DynamoDB (substitui leitura de hg.json)."""
    today = datetime.now(BRT).strftime("%Y-%m-%d")
    try:
        resp = market_table.get_item(Key={"record_type": "MARKET_DATA", "date_key": today})
        if "Item" in resp:
            return json.loads(resp["Item"]["payload"])
    except Exception as e:
        logger.warning(f"Falha ao ler MARKET_DATA do DynamoDB: {e}")
    return {}


def fetch_commodity_context_from_dynamo() -> dict:
    """Lê cotações de commodities do DynamoDB (substitui leitura do Gist)."""
    today = datetime.now(BRT).strftime("%Y-%m-%d")
    try:
        resp = market_table.get_item(Key={"record_type": "COMMODITY_DATA", "date_key": today})
        if "Item" in resp:
            return json.loads(resp["Item"]["payload"])
    except Exception as e:
        logger.warning(f"Falha ao ler COMMODITY_DATA do DynamoDB: {e}")
    return {}


def fetch_news_headlines() -> list[str]:
    """Coleta manchetes RSS das fontes financeiras (mesma lógica do editorial_engine.py)."""
    context = []
    logger.info(f"Coletando notícias de {len(NEWS_SOURCES)} fontes RSS...")
    for category, url in NEWS_SOURCES.items():
        try:
            res = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
            feed = feedparser.parse(res.content)
            if feed.entries:
                for entry in feed.entries[:3]:
                    pub_date = entry.get("published", "Data desconhecida")
                    title = entry.get("title", "")
                    desc = entry.get("description", "")
                    context.append(f"[{category}] DATA: {pub_date} | {title}: {desc}")
        except Exception as e:
            logger.warning(f"Erro em {category}: {e}")
    logger.info(f"Total: {len(context)} manchetes coletadas.")
    return context


def build_editorial_prompt(edition: str, market_ctx: dict, commodity_ctx: dict, news: list[str]) -> str:
    """Constrói o prompt para a IA gerar o editorial."""
    config = EDITION_CONFIG.get(edition, EDITION_CONFIG["morning"])
    now_brt = datetime.now(BRT)
    day_name = DIAS_SEMANA.get(now_brt.strftime("%A"), now_brt.strftime("%A"))
    month_name = MESES.get(now_brt.strftime("%B"), now_brt.strftime("%B"))
    date_str = f"{day_name}, {now_brt.strftime('%d')} de {month_name} de {now_brt.strftime('%Y')}"

    # Extrai indicadores-chave do contexto de mercado
    results = market_ctx.get("results", {})
    usd = results.get("currencies", {}).get("USD", {})
    ibov = results.get("stocks", {}).get("IBOVESPA", {})
    taxes = results.get("taxes", [{}])[0] if results.get("taxes") else {}

    usd_buy = usd.get('buy', 'N/D')
    usd_fmt = f"{usd_buy:.2f}".replace('.', ',') if isinstance(usd_buy, (int, float)) else str(usd_buy)
    
    selic_val = taxes.get('selic', 'N/D')
    try:
        selic_fmt = f"{float(selic_val):.2f}".replace('.', ',')
    except (ValueError, TypeError):
        selic_fmt = str(selic_val)

    cdi_val = taxes.get('cdi', 'N/D')
    try:
        cdi_fmt = f"{float(cdi_val):.2f}".replace('.', ',')
    except (ValueError, TypeError):
        cdi_fmt = str(cdi_val)

    market_summary = f"""
DADOS DE MERCADO REAIS (FONTE: BASE OFICIAL — VIA AWS DYNAMODB):
- Data: {date_str}
- Dólar (USD/BRL): R$ {usd_fmt} (variação: {usd.get('variation', 'N/D')}%)
- Ibovespa: {ibov.get('points', 'N/D')} pts (variação: {ibov.get('variation', 'N/D')}%)
- Selic: {selic_fmt}% a.a.
- CDI: {cdi_fmt}% a.a.

COMMODITIES (FONTE: YAHOO FINANCE — VIA AWS DYNAMODB):
- Ouro: USD {commodity_ctx.get('gold', {}).get('price', 'N/D')} ({commodity_ctx.get('gold', {}).get('variation', 'N/D')}%)
- Petróleo Brent: USD {commodity_ctx.get('oil', {}).get('price', 'N/D')} ({commodity_ctx.get('oil', {}).get('variation', 'N/D')}%)
- Café: USD {commodity_ctx.get('coffee', {}).get('price', 'N/D')} ({commodity_ctx.get('coffee', {}).get('variation', 'N/D')}%)
"""

    news_text = "\n".join(news[:20]) if news else "Sem manchetes disponíveis."

    return f"""
Você é o editor-chefe da newsletter financeira "Trilha dos Juros". Escreva um {config['label']} {config['emoji']} com tom {config['tone']}.

REGRAS ANTI-ALUCINAÇÃO (RIGOROSAS):
- Use APENAS os dados numéricos fornecidos abaixo. Nunca invente preços ou índices.
- VERDADE MONETÁRIA: A Taxa Selic oficial é RIGOROSAMENTE {selic_fmt}% a.a. Se qualquer notícia mencionar 14,25% ou outra taxa, IGNORE a notícia e utilize estritamente {selic_fmt}% a.a.
- DÓLAR E CÂMBIO: O valor do Dólar deve ser grafado com exatamente duas casas decimais no padrão brasileiro (ex: R$ {usd_fmt}), sendo terminantemente PROIBIDO truncar como 'R$ 5,1'.
- A data de hoje é rigorosamente {date_str}. Inicie o texto com essa data exata e não invente dias futuros ou passados.
- O texto deve ter no máximo 400 palavras.
- Estruture em: Abertura impactante → Análise dos indicadores → Resumo das Manchetes.
- REGRA DE COMPLIANCE (MUITO IMPORTANTE): É ESTRITAMENTE PROIBIDO dar conselhos de investimento, sugerir compras/vendas de ativos ou fazer qualquer simulação de rentabilidade futura (ex: "se investir R$ X terá Y"). Mantenha a postura estritamente jornalística e analítica, descrevendo apenas o que aconteceu no mercado.
- Finalize com uma frase curta motivacional focada puramente em educação financeira e paciência, sem jamais citar valores monetários ou taxas.

{market_summary}

MANCHETES DO DIA:
{news_text}
"""


def persist_editorial_to_dynamo(edition: str, content: str, title: str) -> None:
    """Persiste o editorial gerado no DynamoDB (substitui commit do editorial_feed.json)."""
    now_brt = datetime.now(BRT)
    item = {
        "edition_type": edition,                           # Partition Key
        "date_key": now_brt.strftime("%Y-%m-%d"),          # Sort Key
        "title": title,
        "content": content,
        "generated_at": now_brt.strftime("%Y-%m-%d %H:%M:%S BRT"),
        "ttl": int((now_brt + timedelta(days=3)).timestamp()),  # Expira em 3 dias
    }
    editorial_table.put_item(Item=item)
    logger.info(f"Editorial '{edition}' persistido no DynamoDB (Tabela: {EDITORIAL_TABLE})")


def lambda_handler(event, context):
    """
    Entrypoint da AWS Lambda.

    Parâmetros do evento (EventBridge ou invocação direta):
      {"edition": "morning"}  |  {"edition": "coffee"}  |  {"edition": "evening"}
    """
    edition = event.get("edition", "morning")
    config = EDITION_CONFIG.get(edition, EDITION_CONFIG["morning"])

    logger.info(
        f"[editorial_runner] Gerando {config['label']} — "
        f"{datetime.now(BRT).strftime('%Y-%m-%d %H:%M:%S BRT')}"
    )

    # 1. Busca contexto de mercado e commodities do DynamoDB
    market_ctx = fetch_market_context_from_dynamo()
    commodity_ctx = fetch_commodity_context_from_dynamo()

    # 2. Coleta manchetes RSS
    news = fetch_news_headlines()

    # 3. Constrói e executa o prompt
    prompt = build_editorial_prompt(edition, market_ctx, commodity_ctx, news)

    deepseek_result = call_deepseek(prompt)
    if not deepseek_result:
        return {"statusCode": 500, "body": "Erro ao gerar editorial via DeepSeek."}

    try:
        generated_text = deepseek_result
        logger.info(f"Editorial gerado com sucesso ({len(generated_text)} caracteres).")
    except Exception as e:
        logger.error(f"Erro ao processar resposta DeepSeek: {e}")
        return {"statusCode": 500, "body": f"Erro ao processar editorial: {e}"}

    # 4. Persiste no DynamoDB
    title = f"{config['emoji']} {config['label']} — {datetime.now(BRT).strftime('%d/%m/%Y')}"
    persist_editorial_to_dynamo(edition, generated_text, title)

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": f"{config['label']} gerado com sucesso.",
            "edition": edition,
            "title": title,
            "characters": len(generated_text),
        }),
    }
