#!/bin/bash
# =============================================================================
# setup_eventbridge.sh — Criação dos Agendamentos EventBridge (Trilha dos Juros)
# =============================================================================
# Substitui todos os cron: jobs dos GitHub Actions workflows
# Pré-requisito: deploy_lambdas.sh executado com sucesso
# Region: us-east-1 (Account ID resolvido dinamicamente via AWS CLI / AWS_ACCOUNT_ID)
#
# Uso: bash infrastructure/setup_eventbridge.sh
# =============================================================================

set -e

REGION="${AWS_REGION:-us-east-1}"
ACCOUNT_ID="${AWS_ACCOUNT_ID:-$(aws sts get-caller-identity --query Account --output text)}"

echo "=============================================="
echo " Trilha dos Juros — Setup EventBridge"
echo " Substituindo cron: dos GitHub Actions"
echo "=============================================="

# --- Função auxiliar para criar regra EventBridge + permissão Lambda ---
create_schedule() {
  local RULE_NAME="$1"
  local CRON_UTC="$2"
  local LAMBDA_NAME="$3"
  local PAYLOAD="$4"
  local DESCRIPTION="$5"

  LAMBDA_ARN="arn:aws:lambda:${REGION}:${ACCOUNT_ID}:function:${LAMBDA_NAME}"

  echo ""
  echo "  Criando schedule: $RULE_NAME ($CRON_UTC UTC)..."

  # Cria ou atualiza a regra EventBridge
  aws events put-rule \
    --name "$RULE_NAME" \
    --schedule-expression "$CRON_UTC" \
    --state "ENABLED" \
    --description "$DESCRIPTION" \
    --region "$REGION" \
    --output text >/dev/null

  # Adiciona permissão para o EventBridge invocar o Lambda (idempotente com --statement-id único)
  aws lambda add-permission \
    --function-name "$LAMBDA_NAME" \
    --statement-id "allow-eventbridge-${RULE_NAME}" \
    --action "lambda:InvokeFunction" \
    --principal "events.amazonaws.com" \
    --source-arn "arn:aws:events:${REGION}:${ACCOUNT_ID}:rule/${RULE_NAME}" \
    --region "$REGION" \
    --output text >/dev/null 2>&1 || true  # Ignora erro se permissão já existir

  # Adiciona o Lambda como target da regra
  aws events put-targets \
    --rule "$RULE_NAME" \
    --targets "Id=1,Arn=${LAMBDA_ARN},Input='${PAYLOAD}'" \
    --region "$REGION" \
    --output text >/dev/null

  echo "  ✓ $RULE_NAME agendado."
}

# --- CRIAÇÃO DAS 8 REGRAS (espelha schedules.json) ---

echo ""
echo "[1/8] 07:45 BRT — Commodity Scraper..."
create_schedule \
  "trilha-commodity-scraper" \
  "cron(45 10 ? * MON-FRI *)" \
  "commodity_scraper" \
  "{}" \
  "07:45 BRT — Coleta cotações de commodities (Yahoo Finance)"

echo "[2/8] 07:50 BRT — Radar Runner..."
create_schedule \
  "trilha-radar-runner" \
  "cron(50 10 ? * MON-FRI *)" \
  "radar_runner" \
  "{}" \
  "07:50 BRT — Extrai calendário econômico (Investing.com + DeepSeek)"

echo "[3/8] 08:00 BRT — Market Updater (Abertura)..."
create_schedule \
  "trilha-market-updater-morning" \
  "cron(0 11 ? * MON-FRI *)" \
  "market_updater" \
  "{}" \
  "08:00 BRT — Atualiza cotações HG Brasil (abertura)"

echo "[4/8] 08:05 BRT — Editorial Morning Call..."
create_schedule \
  "trilha-editorial-morning" \
  "cron(5 11 ? * MON-FRI *)" \
  "editorial_runner" \
  "{\"edition\":\"morning\"}" \
  "08:05 BRT — Gera Morning Call via IA (DeepSeek)"

echo "[5/8] 12:00 BRT — Market Updater (Meio do Pregão)..."
create_schedule \
  "trilha-market-updater-midday" \
  "cron(0 15 ? * MON-FRI *)" \
  "market_updater" \
  "{}" \
  "12:00 BRT — Atualiza cotações HG Brasil (meio do pregão)"

echo "[6/8] 14:05 BRT — Editorial Coffee Break..."
create_schedule \
  "trilha-editorial-coffee" \
  "cron(5 17 ? * MON-FRI *)" \
  "editorial_runner" \
  "{\"edition\":\"coffee\"}" \
  "14:05 BRT — Gera Coffee Break via IA (DeepSeek)"

echo "[7/8] 17:05 BRT — Editorial Evening..."
create_schedule \
  "trilha-editorial-evening" \
  "cron(5 20 ? * MON-FRI *)" \
  "editorial_runner" \
  "{\"edition\":\"evening\"}" \
  "17:05 BRT — Gera Resumo do Dia via IA (DeepSeek)"

echo "[8/8] 18:00 BRT — Market Updater (Fechamento)..."
create_schedule \
  "trilha-market-updater-closing" \
  "cron(0 21 ? * MON-FRI *)" \
  "market_updater" \
  "{}" \
  "18:00 BRT — Atualiza cotações HG Brasil (fechamento)"

echo ""
echo "=============================================="
echo " EventBridge CONCLUÍDO! 8 regras criadas."
echo ""
echo " RESUMO DO DIA AUTOMATIZADO NA AWS:"
echo "   07:45 → Commodities (Yahoo Finance)"
echo "   07:50 → Radar Econômico (Investing.com)"
echo "   08:00 → Mercado (HG Brasil)"
echo "   08:05 → Morning Call ☀️ (IA)"
echo "   12:00 → Mercado atualizado"
echo "   14:05 → Coffee Break ☕ (IA)"
echo "   17:05 → Resumo do Dia 🌙 (IA)"
echo "   18:00 → Mercado (fechamento)"
echo ""
echo " Próximo passo: bash infrastructure/create_api_gateway.sh"
echo "=============================================="
