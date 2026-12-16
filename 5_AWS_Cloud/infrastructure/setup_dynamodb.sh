#!/bin/bash
# =============================================================================
# setup_dynamodb.sh — Criação das Tabelas DynamoDB (Trilha dos Juros)
# =============================================================================
# Pré-requisito: AWS CLI configurado com 'aws configure'
# Region: us-east-1 (Account ID resolvido dinamicamente via AWS CLI / AWS_ACCOUNT_ID)
#
# Uso: bash infrastructure/setup_dynamodb.sh
# =============================================================================

set -e  # Para imediatamente se qualquer comando falhar

REGION="${AWS_REGION:-us-east-1}"
ACCOUNT_ID="${AWS_ACCOUNT_ID:-$(aws sts get-caller-identity --query Account --output text)}"

echo "=============================================="
echo " Trilha dos Juros — Setup DynamoDB"
echo " Account: $ACCOUNT_ID | Region: $REGION"
echo "=============================================="

# --- TABELA 1: trilha-market-data ---
echo ""
echo "[1/3] Criando tabela: trilha-market-data..."
aws dynamodb create-table \
  --table-name "trilha-market-data" \
  --billing-mode PAY_PER_REQUEST \
  --attribute-definitions \
    AttributeName=record_type,AttributeType=S \
    AttributeName=date_key,AttributeType=S \
  --key-schema \
    AttributeName=record_type,KeyType=HASH \
    AttributeName=date_key,KeyType=RANGE \
  --region "$REGION" \
  --tags Key=Project,Value=TrilhaDosjuros Key=Environment,Value=Production \
  2>/dev/null && echo "  ✓ Tabela 'trilha-market-data' criada com sucesso." \
             || echo "  ⚠  Tabela 'trilha-market-data' já existe. Pulando."

# Habilita TTL
aws dynamodb update-time-to-live \
  --table-name "trilha-market-data" \
  --time-to-live-specification "Enabled=true,AttributeName=ttl" \
  --region "$REGION" \
  --output text >/dev/null 2>&1 && echo "  ✓ TTL habilitado." || true

# --- TABELA 2: trilha-editorial-feed ---
echo ""
echo "[2/3] Criando tabela: trilha-editorial-feed..."
aws dynamodb create-table \
  --table-name "trilha-editorial-feed" \
  --billing-mode PAY_PER_REQUEST \
  --attribute-definitions \
    AttributeName=edition_type,AttributeType=S \
    AttributeName=date_key,AttributeType=S \
  --key-schema \
    AttributeName=edition_type,KeyType=HASH \
    AttributeName=date_key,KeyType=RANGE \
  --region "$REGION" \
  --tags Key=Project,Value=TrilhaDosjuros Key=Environment,Value=Production \
  2>/dev/null && echo "  ✓ Tabela 'trilha-editorial-feed' criada com sucesso." \
             || echo "  ⚠  Tabela 'trilha-editorial-feed' já existe. Pulando."

aws dynamodb update-time-to-live \
  --table-name "trilha-editorial-feed" \
  --time-to-live-specification "Enabled=true,AttributeName=ttl" \
  --region "$REGION" \
  --output text >/dev/null 2>&1 && echo "  ✓ TTL habilitado." || true

# --- TABELA 3: trilha-radar-data ---
echo ""
echo "[3/3] Criando tabela: trilha-radar-data..."
aws dynamodb create-table \
  --table-name "trilha-radar-data" \
  --billing-mode PAY_PER_REQUEST \
  --attribute-definitions \
    AttributeName=record_type,AttributeType=S \
    AttributeName=date_key,AttributeType=S \
  --key-schema \
    AttributeName=record_type,KeyType=HASH \
    AttributeName=date_key,KeyType=RANGE \
  --region "$REGION" \
  --tags Key=Project,Value=TrilhaDosjuros Key=Environment,Value=Production \
  2>/dev/null && echo "  ✓ Tabela 'trilha-radar-data' criada com sucesso." \
             || echo "  ⚠  Tabela 'trilha-radar-data' já existe. Pulando."

aws dynamodb update-time-to-live \
  --table-name "trilha-radar-data" \
  --time-to-live-specification "Enabled=true,AttributeName=ttl" \
  --region "$REGION" \
  --output text >/dev/null 2>&1 && echo "  ✓ TTL habilitado." || true

# --- PARÂMETROS SSM (substituem macro_context.json) ---
echo ""
echo "[SSM] Criando parâmetros de override no SSM Parameter Store..."
aws ssm put-parameter \
  --name "/trilha-dos-juros/selic_override" \
  --value "14.25" \
  --type "String" \
  --description "Selic override — Decisão COPOM 17/06/2026" \
  --region "$REGION" \
  --overwrite \
  --output text >/dev/null 2>&1 && echo "  ✓ /trilha-dos-juros/selic_override = 14.25" || true

aws ssm put-parameter \
  --name "/trilha-dos-juros/cdi_override" \
  --value "14.25" \
  --type "String" \
  --description "CDI override — sincronizado com Selic" \
  --region "$REGION" \
  --overwrite \
  --output text >/dev/null 2>&1 && echo "  ✓ /trilha-dos-juros/cdi_override = 14.25" || true

echo ""
echo "=============================================="
echo " Setup DynamoDB CONCLUÍDO!"
echo " Próximo passo: bash infrastructure/deploy_lambdas.sh"
echo "=============================================="
