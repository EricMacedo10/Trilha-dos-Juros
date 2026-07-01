import json
import boto3
from datetime import datetime, timedelta, timezone

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
market_table = dynamodb.Table('trilha-market-data')
editorial_table = dynamodb.Table('trilha-editorial-feed')
radar_table = dynamodb.Table('trilha-market-data')
BRT = timezone(timedelta(hours=-3))

def lambda_handler(event, context):
    path = event.get('path', '')
    
    # Tolerância a falhas: aceita com ou sem '/v1'
    if path.startswith('/v1'):
        path = path[3:]
        
    today = datetime.now(BRT).strftime('%Y-%m-%d')
    
    headers = {
        'Access-Control-Allow-Origin': '*',
        'Content-Type': 'application/json'
    }

    try:
        if path == '/market':
            resp = market_table.get_item(Key={'record_type': 'MARKET_DATA', 'date_key': today})
            if 'Item' in resp:
                return {'statusCode': 200, 'headers': headers, 'body': resp['Item']['payload']}
            return {'statusCode': 404, 'headers': headers, 'body': json.dumps({'error': 'Market data not found for today'})}
            
        elif path == '/commodities':
            resp = market_table.get_item(Key={'record_type': 'COMMODITY_DATA', 'date_key': today})
            if 'Item' in resp:
                return {'statusCode': 200, 'headers': headers, 'body': resp['Item']['payload']}
            return {'statusCode': 404, 'headers': headers, 'body': json.dumps({'error': 'Commodities not found'})}
            
        elif path == '/radar':
            resp = radar_table.get_item(Key={'record_type': 'RADAR_DATA', 'date_key': today})
            if 'Item' in resp:
                return {'statusCode': 200, 'headers': headers, 'body': resp['Item']['payload']}
            return {'statusCode': 404, 'headers': headers, 'body': json.dumps({'error': 'Radar data not found'})}
            
        elif path == '/editorial':
            editions = ['morning', 'coffee', 'evening']
            result = {}
            for ed in editions:
                resp = editorial_table.get_item(Key={'edition_type': ed, 'date_key': today})
                if 'Item' in resp:
                    result[ed] = {
                        'date': datetime.now(BRT).strftime('%d/%m/%Y'),
                        'title': resp['Item'].get('title'),
                        'body': resp['Item'].get('content')
                    }
            return {'statusCode': 200, 'headers': headers, 'body': json.dumps(result)}
            
        else:
            return {'statusCode': 404, 'headers': headers, 'body': json.dumps({'error': f'Endpoint Not Found: {path}'})}
            
    except Exception as e:
        return {'statusCode': 500, 'headers': headers, 'body': json.dumps({'error': str(e)})}
