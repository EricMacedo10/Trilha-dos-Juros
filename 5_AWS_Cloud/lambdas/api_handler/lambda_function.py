"""
Lambda: api_handler
Versão: v2.0 — Fallback D-1/D-3 + Arquitetura Resiliente

Responsabilidade:
  - Serve como API Gateway único para todos os endpoints do Frontend.
  - Implementa busca com fallback temporal (hoje → D-1 → D-2 → D-3)
    para nunca retornar 404 antes dos motores rodarem (ex: antes das 08:05 BRT).
  - O campo 'is_fallback' e 'fallback_date' na resposta permite que o Frontend
    exiba a badge "Último Pregão" de forma correta e automática.

Endpoints:
  GET /market        → Dados HG Brasil (IBOVESPA, Dólar, Taxas)
  GET /commodities   → Dados de commodities (Ouro, Petróleo, Café)
  GET /radar         → Radar de eventos econômicos de alto impacto
  GET /editorial     → Feed editorial (morning, coffee, evening, daily_term)

Author: Trilha dos Juros — Arquitetura AWS v2.0 | Account: 376129883634
"""

import json
import logging
import boto3
from datetime import datetime, timedelta, timezone

# Logging estruturado para CloudWatch
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Constantes
REGION = 'us-east-1'
BRT = timezone(timedelta(hours=-3))
MAX_FALLBACK_DAYS = 3  # Busca até D-3 antes de desistir

# Clientes AWS (warm-start — fora do handler)
dynamodb = boto3.resource('dynamodb', region_name=REGION)
market_table   = dynamodb.Table('trilha-market-data')
editorial_table = dynamodb.Table('trilha-editorial-feed')

CORS_HEADERS = {
    'Access-Control-Allow-Origin': '*',
    'Content-Type': 'application/json',
}


# =============================================================================
# HELPERS: Busca com Fallback Temporal
# =============================================================================

def find_item_with_fallback(table, key_name: str, key_value: str) -> tuple[dict | None, str | None]:
    """
    Tenta buscar um item no DynamoDB para hoje e, se não encontrar,
    faz fallback para D-1, D-2 e D-3 (dias úteis e fins de semana).

    Retorna:
      - (item, date_key_encontrado) se encontrou
      - (None, None) se não encontrou em nenhum dia
    """
    now_brt = datetime.now(BRT)
    for days_back in range(MAX_FALLBACK_DAYS + 1):
        candidate_date = (now_brt - timedelta(days=days_back)).strftime('%Y-%m-%d')
        try:
            resp = table.get_item(Key={key_name: key_value, 'date_key': candidate_date})
            if 'Item' in resp:
                if days_back > 0:
                    logger.info(f"Fallback ativo: dados de D-{days_back} ({candidate_date}) usados para '{key_value}'.")
                return resp['Item'], candidate_date
        except Exception as e:
            logger.warning(f"Erro ao buscar '{key_value}' em {candidate_date}: {e}")
            continue

    logger.warning(f"Nenhum dado encontrado para '{key_value}' nos últimos {MAX_FALLBACK_DAYS} dias.")
    return None, None


def build_response(status_code: int, body: dict | str | None, is_fallback: bool = False, fallback_date: str | None = None) -> dict:
    """Constrói a resposta padronizada da Lambda, injetando metadados de fallback."""
    if isinstance(body, str):
        # O payload já é uma string JSON (vindo diretamente do DynamoDB)
        try:
            parsed_body = json.loads(body)
        except (json.JSONDecodeError, TypeError):
            parsed_body = {'raw': body}
    elif body is None:
        parsed_body = {}
    else:
        parsed_body = body

    # Injeta metadados de fallback para que o Frontend saiba se os dados são de hoje ou não
    if is_fallback and fallback_date:
        parsed_body['is_fallback'] = True
        parsed_body['fallback_date'] = fallback_date

    return {
        'statusCode': status_code,
        'headers': CORS_HEADERS,
        'body': json.dumps(parsed_body, ensure_ascii=False),
    }


# =============================================================================
# HANDLERS POR ENDPOINT
# =============================================================================

def handle_market(today: str) -> dict:
    """GET /market — Dados HG Brasil com fallback D-3."""
    item, found_date = find_item_with_fallback(market_table, 'record_type', 'MARKET_DATA')
    if item:
        is_fallback = (found_date != today)
        return build_response(200, item.get('payload'), is_fallback=is_fallback, fallback_date=found_date)
    return build_response(404, {'error': 'Market data não encontrado nos últimos 3 dias.'})


def handle_commodities(today: str) -> dict:
    """GET /commodities — Dados de Commodities com fallback D-3."""
    item, found_date = find_item_with_fallback(market_table, 'record_type', 'COMMODITY_DATA')
    if item:
        is_fallback = (found_date != today)
        return build_response(200, item.get('payload'), is_fallback=is_fallback, fallback_date=found_date)
    return build_response(404, {'error': 'Commodity data não encontrado nos últimos 3 dias.'})


def handle_radar(today: str) -> dict:
    """GET /radar — Radar de Eventos Econômicos com fallback D-3."""
    item, found_date = find_item_with_fallback(market_table, 'record_type', 'RADAR_DATA')
    if item:
        is_fallback = (found_date != today)
        return build_response(200, item.get('payload'), is_fallback=is_fallback, fallback_date=found_date)
    return build_response(404, {'error': 'Radar data não encontrado nos últimos 3 dias.'})


def handle_editorial(today: str) -> dict:
    """
    GET /editorial — Feed editorial completo com fallback D-3.

    Estratégia:
      1. Busca os 3 turnos do DIA DE HOJE no DynamoDB.
      2. Se nenhum turno for encontrado para hoje (motores ainda não rodaram),
         usa os dados mais recentes disponíveis (D-1, D-2 ou D-3).
      3. Injeta o campo 'is_fallback' para o Frontend renderizar a badge correta.
    """
    editions = ['morning', 'coffee', 'evening']
    result = {}
    global_is_fallback = False
    global_fallback_date = None
    now_brt = datetime.now(BRT)

    for ed in editions:
        # Tenta buscar o turno específico para hoje primeiro
        try:
            resp_today = editorial_table.get_item(Key={'edition_type': ed, 'date_key': today})
            if 'Item' in resp_today:
                item = resp_today['Item']
                result[ed] = {
                    'date': now_brt.strftime('%d/%m/%Y'),
                    'title': item.get('title', ''),
                    'body': item.get('content', ''),
                    'is_fallback': False,
                }
                continue
        except Exception as e:
            logger.warning(f"Erro ao buscar editorial '{ed}' de hoje: {e}")

        # Fallback temporal: busca D-1 até D-3
        for days_back in range(1, MAX_FALLBACK_DAYS + 1):
            candidate_date = (now_brt - timedelta(days=days_back)).strftime('%Y-%m-%d')
            candidate_date_pt = (now_brt - timedelta(days=days_back)).strftime('%d/%m/%Y')
            try:
                resp_fallback = editorial_table.get_item(Key={'edition_type': ed, 'date_key': candidate_date})
                if 'Item' in resp_fallback:
                    item = resp_fallback['Item']
                    result[ed] = {
                        'date': candidate_date_pt,
                        'title': item.get('title', ''),
                        'body': item.get('content', ''),
                        'is_fallback': True,
                        'fallback_date': candidate_date_pt,
                    }
                    global_is_fallback = True
                    # Registra a data de fallback mais recente encontrada
                    if not global_fallback_date or candidate_date > global_fallback_date:
                        global_fallback_date = candidate_date
                    logger.info(f"Fallback editorial: turno '{ed}' de D-{days_back} ({candidate_date_pt}) usado.")
                    break
            except Exception as e:
                logger.warning(f"Erro ao buscar fallback editorial '{ed}' de D-{days_back}: {e}")
                continue

    # Busca o Termo do Dia (daily_term) — segue a mesma lógica de fallback
    # Mas é armazenado no editorial_table com edition_type='daily_term'
    for days_back in range(MAX_FALLBACK_DAYS + 1):
        candidate_date = (now_brt - timedelta(days=days_back)).strftime('%Y-%m-%d')
        try:
            resp_term = editorial_table.get_item(Key={'edition_type': 'daily_term', 'date_key': candidate_date})
            if 'Item' in resp_term:
                item = resp_term['Item']
                result['daily_term'] = {
                    'term': item.get('term', ''),
                    'definition': item.get('definition', ''),
                }
                break
        except Exception as e:
            logger.warning(f"Erro ao buscar daily_term de D-{days_back}: {e}")
            continue

    # Injeta metadados globais de fallback na resposta
    if global_is_fallback:
        result['is_fallback'] = True
        result['fallback_date'] = global_fallback_date

    return build_response(200, result)


def handle_lives(today: str) -> dict:
    """GET /lives — Lives da Ágora Investimentos com fallback D-3."""
    item, found_date = find_item_with_fallback(market_table, 'record_type', 'LIVES_DATA')
    if item:
        is_fallback = (found_date != today)
        return build_response(200, item.get('payload'), is_fallback=is_fallback, fallback_date=found_date)
    return build_response(404, {'error': 'Lives data não encontrado nos últimos 3 dias.'})


# =============================================================================
# HANDLER PRINCIPAL
# =============================================================================

def lambda_handler(event, context):
    """Entrypoint da AWS Lambda — roteador principal."""
    path = event.get('path', '')

    # Tolerância a falhas: aceita com ou sem '/v1'
    if path.startswith('/v1'):
        path = path[3:]

    today = datetime.now(BRT).strftime('%Y-%m-%d')
    logger.info(f"[api_handler] Requisição: {path} | Hoje BRT: {today}")

    try:
        if path == '/market':
            return handle_market(today)
        elif path == '/commodities':
            return handle_commodities(today)
        elif path == '/radar':
            return handle_radar(today)
        elif path == '/editorial':
            return handle_editorial(today)
        elif path == '/lives':
            return handle_lives(today)
        else:
            return build_response(404, {'error': f'Endpoint não encontrado: {path}'})

    except Exception as e:
        logger.error(f"Erro não tratado no api_handler: {e}", exc_info=True)
        return build_response(500, {'error': str(e)})
