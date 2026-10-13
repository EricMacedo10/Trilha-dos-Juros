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
from boto3.dynamodb.conditions import Key
from datetime import datetime, timedelta, timezone

# Logging estruturado para CloudWatch
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Constantes
REGION = 'us-east-1'
BRT = timezone(timedelta(hours=-3))

# Clientes AWS (warm-start — fora do handler)
dynamodb = boto3.resource('dynamodb', region_name=REGION)
market_table   = dynamodb.Table('trilha-market-data')
editorial_table = dynamodb.Table('trilha-editorial-feed')

CORS_HEADERS = {
    'Access-Control-Allow-Origin': '*',
    'Content-Type': 'application/json',
}


# =============================================================================
# HELPERS: Busca com Fallback Temporal Resiliente (Query Decrescente)
# =============================================================================

def find_item_with_fallback(table, key_name: str, key_value: str) -> tuple[dict | None, str | None]:
    """
    Tenta buscar um item no DynamoDB para hoje (get_item direto).
    Se não encontrar (antes da abertura do pregão, finais de semana ou feriados),
    executa uma query ordenada decrescente para retornar o último pregão disponível.

    Retorna:
      - (item, date_key_encontrado) se encontrou
      - (None, None) se a base estiver vazia
    """
    now_brt = datetime.now(BRT)
    today = now_brt.strftime('%Y-%m-%d')
    try:
        resp = table.get_item(Key={key_name: key_value, 'date_key': today})
        if 'Item' in resp:
            return resp['Item'], today
    except Exception as e:
        logger.warning(f"Erro ao buscar '{key_value}' para hoje ({today}): {e}")

    # Fallback sênior: query decrescente pelo registro mais recente
    try:
        query_resp = table.query(
            KeyConditionExpression=Key(key_name).eq(key_value),
            ScanIndexForward=False,
            Limit=1
        )
        items = query_resp.get('Items', [])
        if items:
            latest = items[0]
            found_date = latest.get('date_key')
            logger.info(f"Fallback ativo: dados de {found_date} usados para '{key_value}'.")
            return latest, found_date
    except Exception as e:
        logger.warning(f"Erro na query de fallback para '{key_value}': {e}")

    logger.warning(f"Nenhum dado encontrado para '{key_value}' na base.")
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
    """GET /market — Dados HG Brasil com fallback resiliente."""
    item, found_date = find_item_with_fallback(market_table, 'record_type', 'MARKET_DATA')
    if item:
        is_fallback = (found_date != today)
        return build_response(200, item.get('payload'), is_fallback=is_fallback, fallback_date=found_date)
    return build_response(404, {'error': 'Market data não encontrado.'})


def handle_commodities(today: str) -> dict:
    """GET /commodities — Dados de Commodities com fallback resiliente."""
    item, found_date = find_item_with_fallback(market_table, 'record_type', 'COMMODITY_DATA')
    if item:
        is_fallback = (found_date != today)
        return build_response(200, item.get('payload'), is_fallback=is_fallback, fallback_date=found_date)
    return build_response(404, {'error': 'Commodity data não encontrado.'})


def handle_radar(today: str) -> dict:
    """GET /radar — Radar de Eventos Econômicos com fallback resiliente."""
    item, found_date = find_item_with_fallback(market_table, 'record_type', 'RADAR_DATA')
    if item:
        is_fallback = (found_date != today)
        return build_response(200, item.get('payload'), is_fallback=is_fallback, fallback_date=found_date)
    return build_response(404, {'error': 'Radar data não encontrado.'})


def handle_editorial(today: str) -> dict:
    """
    GET /editorial — Feed editorial completo com fallback resiliente via Query.

    Estratégia:
      1. Busca os turnos do DIA DE HOJE no DynamoDB.
      2. Para turnos ainda não gerados hoje, busca a edição mais recente disponível via query.
      3. Injeta o campo 'is_fallback' para o Frontend renderizar a badge correta.
    """
    editions = ['morning', 'coffee', 'evening']
    result = {}
    global_is_fallback = False
    global_fallback_date = None
    now_brt = datetime.now(BRT)

    for ed in editions:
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

        # Fallback resiliente via query decrescente
        try:
            query_resp = editorial_table.query(
                KeyConditionExpression=Key('edition_type').eq(ed),
                ScanIndexForward=False,
                Limit=1
            )
            items = query_resp.get('Items', [])
            if items:
                item = items[0]
                cand_date = item.get('date_key', '')
                cand_parts = cand_date.split('-')
                cand_pt = f"{cand_parts[2]}/{cand_parts[1]}/{cand_parts[0]}" if len(cand_parts) == 3 else cand_date
                result[ed] = {
                    'date': cand_pt,
                    'title': item.get('title', ''),
                    'body': item.get('content', ''),
                    'is_fallback': True,
                    'fallback_date': cand_pt,
                }
                global_is_fallback = True
                if not global_fallback_date or cand_date > global_fallback_date:
                    global_fallback_date = cand_date
                logger.info(f"Fallback editorial: turno '{ed}' de {cand_pt} usado.")
        except Exception as e:
            logger.warning(f"Erro ao buscar fallback editorial '{ed}': {e}")

    # Busca o Termo do Dia (daily_term)
    try:
        term_resp = editorial_table.query(
            KeyConditionExpression=Key('edition_type').eq('daily_term'),
            ScanIndexForward=False,
            Limit=1
        )
        term_items = term_resp.get('Items', [])
        if term_items:
            t_item = term_items[0]
            result['daily_term'] = {
                'term': t_item.get('term', ''),
                'definition': t_item.get('definition', ''),
            }
    except Exception as e:
        logger.warning(f"Erro ao buscar daily_term: {e}")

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
