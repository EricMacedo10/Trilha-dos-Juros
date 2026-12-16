#!/bin/bash
# =============================================================================
# deploy_lambdas.sh — Empacotamento e Deploy de todos os Lambdas (Trilha dos Juros)
# =============================================================================
# Pré-requisito: AWS CLI configurado + Python 3.11 instalado + setup_dynamodb.sh executado
# Region: us-east-1 (Account ID resolvido dinamicamente via AWS CLI / AWS_ACCOUNT_ID)
#
# Uso: bash infrastructure/deploy_lambdas.sh
# =============================================================================

set -e

REGION="${AWS_REGION:-us-east-1}"
ACCOUNT_ID="${AWS_ACCOUNT_ID:-$(aws sts get-caller-identity --query Account --output text)}"
ROLE_NAME="trilha-lambda-execution-role"
ROLE_ARN="arn:aws:iam::${ACCOUNT_ID}:role/${ROLE_NAME}"
LAMBDAS_DIR="$(cd "$(dirname "$0")/../lambdas" && pwd)"
BUILD_DIR="/tmp/trilha_lambda_build"

echo "=============================================="
echo " Trilha dos Juros — Deploy de Lambdas"
echo " Account: $ACCOUNT_ID | Region: $REGION"
echo "=============================================="

# --- ETAPA 0: Criar IAM Role de execução (se não existir) ---
echo ""
echo "[IAM] Verificando role de execução: $ROLE_NAME..."
if ! aws iam get-role --role-name "$ROLE_NAME" --output text >/dev/null 2>&1; then
  echo "  Criando IAM Role '$ROLE_NAME'..."
  aws iam create-role \
    --role-name "$ROLE_NAME" \
    --assume-role-policy-document '{
      "Version": "2012-10-17",
      "Statement": [{
        "Effect": "Allow",
        "Principal": { "Service": "lambda.amazonaws.com" },
        "Action": "sts:AssumeRole"
      }]
    }' \
    --description "Role de execução dos Lambdas Trilha dos Juros" \
    --region "$REGION" \
    --output text >/dev/null

  # Anexa políticas necessárias
  aws iam attach-role-policy \
    --role-name "$ROLE_NAME" \
    --policy-arn "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"

  aws iam attach-role-policy \
    --role-name "$ROLE_NAME" \
    --policy-arn "arn:aws:iam::aws:policy/AmazonDynamoDBFullAccess"

  aws iam attach-role-policy \
    --role-name "$ROLE_NAME" \
    --policy-arn "arn:aws:iam::aws:policy/AmazonSSMReadOnlyAccess"

  echo "  ✓ Role criada. Aguardando propagação IAM (15s)..."
  sleep 15
else
  echo "  ✓ Role '$ROLE_NAME' já existe."
fi

# --- Função auxiliar para empacotar e fazer deploy de um Lambda ---
deploy_lambda() {
  local LAMBDA_NAME="$1"
  local SOURCE_DIR="$LAMBDAS_DIR/$LAMBDA_NAME"
  local ZIP_FILE="$BUILD_DIR/${LAMBDA_NAME}.zip"
  local ENV_VARS="$2"  # JSON de variáveis de ambiente

  echo ""
  echo "-------------------------------------------"
  echo " Deployando Lambda: $LAMBDA_NAME"
  echo "-------------------------------------------"

  # Limpa e cria diretório de build temporário
  rm -rf "$BUILD_DIR/$LAMBDA_NAME"
  mkdir -p "$BUILD_DIR/$LAMBDA_NAME"

  # Copia o código-fonte
  cp "$SOURCE_DIR/lambda_function.py" "$BUILD_DIR/$LAMBDA_NAME/"

  # Instala dependências no diretório de build (se requirements.txt existir)
  if [ -f "$SOURCE_DIR/requirements.txt" ]; then
    echo "  Instalando dependências..."
    pip install \
      -r "$SOURCE_DIR/requirements.txt" \
      -t "$BUILD_DIR/$LAMBDA_NAME/" \
      --quiet \
      --upgrade
  fi

  # Compacta tudo em um .zip
  (cd "$BUILD_DIR/$LAMBDA_NAME" && zip -r "$ZIP_FILE" . -q)
  echo "  ✓ Pacote criado: $(du -sh "$ZIP_FILE" | cut -f1)"

  # Verifica se o Lambda já existe
  if aws lambda get-function --function-name "$LAMBDA_NAME" --region "$REGION" --output text >/dev/null 2>&1; then
    echo "  Atualizando Lambda existente..."
    aws lambda update-function-code \
      --function-name "$LAMBDA_NAME" \
      --zip-file "fileb://$ZIP_FILE" \
      --region "$REGION" \
      --output text >/dev/null
    echo "  ✓ Código atualizado."
  else
    echo "  Criando novo Lambda..."
    aws lambda create-function \
      --function-name "$LAMBDA_NAME" \
      --runtime "python3.11" \
      --role "$ROLE_ARN" \
      --handler "lambda_function.lambda_handler" \
      --zip-file "fileb://$ZIP_FILE" \
      --timeout 300 \
      --memory-size 256 \
      --environment "Variables=${ENV_VARS}" \
      --description "Trilha dos Juros — $LAMBDA_NAME" \
      --region "$REGION" \
      --tags "Project=TrilhaDosjuros,Environment=Production" \
      --output text >/dev/null
    echo "  ✓ Lambda '$LAMBDA_NAME' criado com sucesso."
  fi
}

# --- DEPLOY DE CADA LAMBDA ---
# ATENÇÃO: Substitua os valores <SUA_CHAVE_AQUI> pelas suas chaves reais antes de executar.
# Recomendado: Use AWS Secrets Manager no lugar de variáveis de ambiente para chaves sensíveis.

mkdir -p "$BUILD_DIR"

deploy_lambda "market_updater" \
  '{"HG_API_KEY":"<SUA_HG_API_KEY>"}'

deploy_lambda "commodity_scraper" \
  '{}'

deploy_lambda "radar_runner" \
  '{"DEEPSEEK_API_KEY":"<SUA_DEEPSEEK_KEY>","JINA_API_KEY":"<SUA_JINA_KEY>","FIRECRAWL_API_KEY":"<SUA_FIRECRAWL_KEY>"}'

deploy_lambda "editorial_runner" \
  '{"DEEPSEEK_API_KEY":"<SUA_DEEPSEEK_KEY>"}'

# Limpeza do build temporário
rm -rf "$BUILD_DIR"

echo ""
echo "=============================================="
echo " Deploy de Lambdas CONCLUÍDO!"
echo " 4 funções Lambda deployadas na AWS:"
echo "   ✓ market_updater"
echo "   ✓ commodity_scraper"
echo "   ✓ radar_runner"
echo "   ✓ editorial_runner"
echo ""
echo " Próximo passo: bash infrastructure/setup_eventbridge.sh"
echo "=============================================="
