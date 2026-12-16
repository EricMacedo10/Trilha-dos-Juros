#!/bin/bash
# =============================================================================
# setup_alerts.sh — Criação do Tópico SNS e Alarmes CloudWatch (Trilha dos Juros)
# =============================================================================
# Cria um sistema de alertas de erros em produção para todas as Lambdas.
# Para cada Lambda, um alarme CloudWatch monitora a métrica 'Errors'.
# Se ocorrer >= 1 erro em 5 minutos, um e-mail é disparado automaticamente.
#
# Pré-requisito: AWS CLI configurado e variável ALERT_EMAIL definida
# Region: us-east-1 (Account ID resolvido dinamicamente via AWS CLI / AWS_ACCOUNT_ID)
#
# Uso: ALERT_EMAIL="seu@email.com" bash infrastructure/setup_alerts.sh
# =============================================================================

set -e

REGION="${AWS_REGION:-us-east-1}"
ACCOUNT_ID="${AWS_ACCOUNT_ID:-$(aws sts get-caller-identity --query Account --output text)}"
ALERT_EMAIL="${ALERT_EMAIL:?Defina a variável de ambiente ALERT_EMAIL antes de executar}"
SNS_TOPIC_NAME="TrilhaDosJurosAlerts"

echo "=============================================="
echo " Trilha dos Juros — Setup Alertas (SNS + CloudWatch)"
echo " Destinatário: $ALERT_EMAIL"
echo "=============================================="

# --- PASSO 1: Criar o Tópico SNS ---
echo ""
echo "[1/3] Criando Tópico SNS '$SNS_TOPIC_NAME'..."

SNS_TOPIC_ARN=$(aws sns create-topic \
  --name "$SNS_TOPIC_NAME" \
  --region "$REGION" \
  --query 'TopicArn' \
  --output text)

echo "  ✓ Tópico criado: $SNS_TOPIC_ARN"

# --- PASSO 2: Inscrever o e-mail no Tópico ---
echo ""
echo "[2/3] Inscrevendo '$ALERT_EMAIL' no tópico..."

SUBSCRIPTION_ARN=$(aws sns subscribe \
  --topic-arn "$SNS_TOPIC_ARN" \
  --protocol "email" \
  --notification-endpoint "$ALERT_EMAIL" \
  --region "$REGION" \
  --query 'SubscriptionArn' \
  --output text)

echo "  ✓ Inscrição criada: $SUBSCRIPTION_ARN"
echo "  ⚠ AÇÃO NECESSÁRIA: Verifique seu e-mail ($ALERT_EMAIL) e clique em"
echo "    'Confirm subscription' para ativar o recebimento dos alertas."

# --- Função auxiliar para criar alarme CloudWatch por Lambda ---
create_alarm() {
  local LAMBDA_NAME="$1"
  local ALARM_NAME="trilha-${LAMBDA_NAME}-errors"
  local DESCRIPTION="$2"

  echo ""
  echo "  Criando alarme para: $LAMBDA_NAME..."

  aws cloudwatch put-metric-alarm \
    --alarm-name "$ALARM_NAME" \
    --alarm-description "$DESCRIPTION" \
    --metric-name "Errors" \
    --namespace "AWS/Lambda" \
    --dimensions "Name=FunctionName,Value=${LAMBDA_NAME}" \
    --statistic "Sum" \
    --period 300 \
    --evaluation-periods 1 \
    --threshold 1 \
    --comparison-operator "GreaterThanOrEqualToThreshold" \
    --treat-missing-data "notBreaching" \
    --alarm-actions "$SNS_TOPIC_ARN" \
    --ok-actions "$SNS_TOPIC_ARN" \
    --region "$REGION"

  echo "  ✓ Alarme '$ALARM_NAME' criado."
}

# --- PASSO 3: Criar alarmes para cada Lambda ---
echo ""
echo "[3/3] Criando alarmes para as 5 Lambdas de produção..."

create_alarm \
  "commodity_scraper" \
  "ERRO em produção: commodity_scraper falhou (cotações Yahoo Finance)"

create_alarm \
  "radar_runner" \
  "ERRO em produção: radar_runner falhou (calendário econômico)"

create_alarm \
  "market_updater" \
  "ERRO em produção: market_updater falhou (cotações HG Brasil)"

create_alarm \
  "editorial_runner" \
  "ERRO em produção: editorial_runner falhou (geração de editorial via IA)"

create_alarm \
  "api_handler" \
  "ERRO em produção: api_handler falhou (API Gateway retornou erro)"

# --- Resumo Final ---
echo ""
echo "=============================================="
echo " Alertas CONCLUÍDOS! 5 alarmes ativos."
echo ""
echo " COBERTURA DE MONITORAMENTO:"
echo "   commodity_scraper  → cotações Yahoo Finance"
echo "   radar_runner       → calendário econômico"
echo "   market_updater     → cotações HG Brasil"
echo "   editorial_runner   → editoriais gerados por IA"
echo "   api_handler        → API pública (Vercel → AWS)"
echo ""
echo " AÇÃO OBRIGATÓRIA:"
echo "   Acesse '$ALERT_EMAIL' e confirme a inscrição SNS."
echo "   Sem a confirmação, nenhum alerta será entregue."
echo ""
echo " Próximo passo: bash infrastructure/setup_eventbridge.sh"
echo "=============================================="
