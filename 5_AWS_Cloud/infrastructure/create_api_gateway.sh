#!/bin/bash
# =============================================================================
# create_api_gateway.sh — Criação da API Pública REST (Trilha dos Juros)
# =============================================================================
# Expõe os dados do DynamoDB via endpoints HTTP para o Front-End Vercel
# Pré-requisito: deploy_lambdas.sh + setup_eventbridge.sh executados
# Region: us-east-1 (Account ID resolvido dinamicamente via AWS CLI / AWS_ACCOUNT_ID)
#
# Uso: bash infrastructure/create_api_gateway.sh
# =============================================================================

set -e

REGION="${AWS_REGION:-us-east-1}"
ACCOUNT_ID="${AWS_ACCOUNT_ID:-$(aws sts get-caller-identity --query Account --output text)}"
API_NAME="trilha-dos-juros-api"
STAGE_NAME="v1"

echo "=============================================="
echo " Trilha dos Juros — Criação da API Gateway"
echo " Account: $ACCOUNT_ID | Region: $REGION"
echo "=============================================="

# --- Verifica se a API já existe ---
EXISTING_API_ID=$(aws apigateway get-rest-apis \
  --region "$REGION" \
  --query "items[?name=='$API_NAME'].id" \
  --output text 2>/dev/null | tr -d '[:space:]')

if [ -n "$EXISTING_API_ID" ] && [ "$EXISTING_API_ID" != "None" ]; then
  echo "  API '$API_NAME' já existe (ID: $EXISTING_API_ID). Usando existente."
  API_ID="$EXISTING_API_ID"
else
  echo "  Criando nova API REST: $API_NAME..."
  API_ID=$(aws apigateway create-rest-api \
    --name "$API_NAME" \
    --description "API pública de dados financeiros — Trilha dos Juros" \
    --endpoint-configuration "types=REGIONAL" \
    --region "$REGION" \
    --query "id" \
    --output text)
  echo "  ✓ API criada. ID: $API_ID"
fi

# Pega o Root Resource ID
ROOT_ID=$(aws apigateway get-resources \
  --rest-api-id "$API_ID" \
  --region "$REGION" \
  --query "items[?path=='/'].id" \
  --output text)

echo "  Root Resource ID: $ROOT_ID"

# --- Função auxiliar: cria recurso + integração Lambda ---
create_lambda_endpoint() {
  local PATH_PART="$1"
  local LAMBDA_NAME="$2"
  local PAYLOAD_TEMPLATE="$3"

  LAMBDA_ARN="arn:aws:lambda:${REGION}:${ACCOUNT_ID}:function:${LAMBDA_NAME}"

  echo ""
  echo "  Criando endpoint: /$STAGE_NAME/$PATH_PART → $LAMBDA_NAME"

  # Cria o recurso
  RESOURCE_ID=$(aws apigateway create-resource \
    --rest-api-id "$API_ID" \
    --parent-id "$ROOT_ID" \
    --path-part "$PATH_PART" \
    --region "$REGION" \
    --query "id" \
    --output text 2>/dev/null || \
    aws apigateway get-resources \
      --rest-api-id "$API_ID" \
      --region "$REGION" \
      --query "items[?pathPart=='$PATH_PART'].id" \
      --output text)

  # Cria método GET
  aws apigateway put-method \
    --rest-api-id "$API_ID" \
    --resource-id "$RESOURCE_ID" \
    --http-method "GET" \
    --authorization-type "NONE" \
    --region "$REGION" \
    --output text >/dev/null 2>&1 || true

  # Integra com Lambda (invocação síncrona)
  aws apigateway put-integration \
    --rest-api-id "$API_ID" \
    --resource-id "$RESOURCE_ID" \
    --http-method "GET" \
    --type "AWS_PROXY" \
    --integration-http-method "POST" \
    --uri "arn:aws:apigateway:${REGION}:lambda:path/2015-03-31/functions/${LAMBDA_ARN}/invocations" \
    --request-templates "{\"application/json\": \"${PAYLOAD_TEMPLATE}\"}" \
    --region "$REGION" \
    --output text >/dev/null

  # Permissão para API Gateway invocar Lambda
  aws lambda add-permission \
    --function-name "$LAMBDA_NAME" \
    --statement-id "allow-apigw-${PATH_PART}-$(date +%s)" \
    --action "lambda:InvokeFunction" \
    --principal "apigateway.amazonaws.com" \
    --source-arn "arn:aws:execute-api:${REGION}:${ACCOUNT_ID}:${API_ID}/*" \
    --region "$REGION" \
    --output text >/dev/null 2>&1 || true

  echo "  ✓ /$PATH_PART configurado."
}

# --- CRIAÇÃO DOS ENDPOINTS ---
create_lambda_endpoint "market"      "market_updater"    "{}"
create_lambda_endpoint "commodities" "commodity_scraper" "{}"
create_lambda_endpoint "radar"       "radar_runner"      "{}"
create_lambda_endpoint "editorial"   "editorial_runner"  "{\"edition\":\"morning\"}"

# --- DEPLOY DO STAGE ---
echo ""
echo "  Fazendo deploy do stage '$STAGE_NAME'..."
aws apigateway create-deployment \
  --rest-api-id "$API_ID" \
  --stage-name "$STAGE_NAME" \
  --description "Deploy inicial — Trilha dos Juros v1.0" \
  --region "$REGION" \
  --output text >/dev/null

API_URL="https://${API_ID}.execute-api.${REGION}.amazonaws.com/${STAGE_NAME}"

echo ""
echo "=============================================="
echo " API Gateway CONCLUÍDA!"
echo ""
echo " ENDPOINTS DISPONÍVEIS:"
echo "   GET $API_URL/market"
echo "   GET $API_URL/commodities"
echo "   GET $API_URL/radar"
echo "   GET $API_URL/editorial"
echo ""
echo " PRÓXIMO PASSO (OPCIONAL):"
echo "   Atualizar as URLs no Front-End Vercel (3_Front_End/js/)"
echo "   para consumir esta API em vez dos arquivos JSON estáticos."
echo "=============================================="
