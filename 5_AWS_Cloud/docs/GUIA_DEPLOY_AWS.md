# 🚀 Guia de Deploy AWS — Trilha dos Juros

**Versão:** 1.0 | **Data:** Junho 2026 | **Conta:** `<YOUR_AWS_ACCOUNT_ID>` | **Região:** `us-east-1`

Este guia te leva do zero ao 100% da infraestrutura AWS rodando em produção.
Siga as etapas **em ordem**. Cada etapa depende da anterior.

---

## ✅ Pré-Requisitos (Checklist)

Antes de começar, confirme que você tem:

- [ ] Conta AWS ativa com usuário IAM `ericmacedo10aws` (permissões Admin)
- [ ] AWS CLI instalado (`aws --version` deve retornar algo)
- [ ] AWS CLI configurado (`aws configure` executado com suas Access Keys)
- [ ] Python 3.11 instalado (`python --version` deve retornar `3.11.x`)
- [ ] pip instalado (`pip --version` deve retornar algo)
- [ ] Git Bash ou WSL2 no Windows (para executar os scripts `.sh`)

---

## Etapa 1 — Configurar o AWS CLI

Se ainda não fez, abra o Git Bash ou PowerShell e execute:

```bash
aws configure
```

Quando solicitado, informe:
- **AWS Access Key ID:** (sua chave do IAM)
- **AWS Secret Access Key:** (sua chave secreta do IAM)
- **Default region name:** `us-east-1`
- **Default output format:** `json`

**Verificação:** Execute o comando abaixo. Se retornar o ID da sua conta AWS, está correto:
```bash
aws sts get-caller-identity --query Account --output text
```

---

## Etapa 2 — Criar as Tabelas DynamoDB e Parâmetros SSM

Este script cria as **3 tabelas NoSQL** e os **parâmetros de override** (Selic/CDI):

```bash
# A partir da raiz do projeto Trilha dos Juros:
bash "5_AWS_Cloud/infrastructure/setup_dynamodb.sh"
```

**O que será criado:**
- Tabela `trilha-market-data` (cotações HG Brasil + Yahoo Finance)
- Tabela `trilha-editorial-feed` (editoriais gerados por IA)
- Tabela `trilha-radar-data` (calendário econômico)
- Parâmetros SSM: `/trilha-dos-juros/selic_override` e `/trilha-dos-juros/cdi_override`

**Verificação no Console AWS:**
> AWS Console → DynamoDB → Tables → você deve ver as 3 tabelas com status "Active"

---

## Etapa 3 — Configurar as Chaves de API nos Lambdas

Antes de fazer o deploy, abra o arquivo `infrastructure/deploy_lambdas.sh` e substitua os
placeholders pelas suas chaves reais. Use o `Bloco de Notas` ou `VS Code`:

```
# Linha do market_updater — substitua:
'{"HG_API_KEY":"<SUA_HG_API_KEY>"}'

# Linha do radar_runner e editorial_runner — substitua:
'{"DEEPSEEK_API_KEY":"<SUA_DEEPSEEK_KEY>","JINA_API_KEY":"<SUA_JINA_KEY>","FIRECRAWL_API_KEY":"<SUA_FIRECRAWL_KEY>"}'
```

> ⚠️ **SEGURANÇA:** Nunca commite o arquivo `deploy_lambdas.sh` com chaves reais no Git!
> Após o deploy, restaure os placeholders no arquivo.

As chaves que você precisa (já existem no seu `.env` da pasta `4_Automacao_IA`):
- `HG_API_KEY` → sua chave HG Brasil
- `DEEPSEEK_API_KEY` → sua chave DeepSeek
- `JINA_API_KEY` → sua chave Jina Reader (opcional)
- `FIRECRAWL_API_KEY` → sua chave Firecrawl (opcional)

---

## Etapa 4 — Fazer Deploy dos 4 Lambdas

```bash
bash "5_AWS_Cloud/infrastructure/deploy_lambdas.sh"
```

**O que acontece:**
1. Cria a IAM Role `trilha-lambda-execution-role` com permissões para DynamoDB e SSM
2. Empacota cada Lambda (`lambda_function.py` + dependências) em um `.zip`
3. Faz upload de cada `.zip` para a AWS e cria/atualiza a função Lambda

**Verificação no Console AWS:**
> AWS Console → Lambda → Functions → você deve ver 4 funções:
> `market_updater`, `commodity_scraper`, `radar_runner`, `editorial_runner`

---

## Etapa 5 — Agendar os Cron Jobs com EventBridge

```bash
bash "5_AWS_Cloud/infrastructure/setup_eventbridge.sh"
```

**O que será criado (8 regras, substituindo os GitHub Actions):**

| Horário BRT | Regra EventBridge          | Lambda Acionado    |
|-------------|----------------------------|--------------------|
| 07:45       | trilha-commodity-scraper   | commodity_scraper  |
| 07:50       | trilha-radar-runner        | radar_runner       |
| 08:00       | trilha-market-updater-morning | market_updater  |
| 08:05       | trilha-editorial-morning   | editorial_runner   |
| 12:00       | trilha-market-updater-midday | market_updater   |
| 14:05       | trilha-editorial-coffee    | editorial_runner   |
| 17:05       | trilha-editorial-evening   | editorial_runner   |
| 18:00       | trilha-market-updater-closing | market_updater  |

---

## Etapa 6 — Criar a API Pública (Opcional — Fase 2)

```bash
bash "5_AWS_Cloud/infrastructure/create_api_gateway.sh"
```

Após a execução, a saída do script mostrará a URL da sua API pública:

```
https://<API_ID>.execute-api.us-east-1.amazonaws.com/v1/market
https://<API_ID>.execute-api.us-east-1.amazonaws.com/v1/commodities
https://<API_ID>.execute-api.us-east-1.amazonaws.com/v1/radar
https://<API_ID>.execute-api.us-east-1.amazonaws.com/v1/editorial
```

> 📌 **Quando ativar:** Só execute esta etapa quando você quiser migrar o Front-End Vercel
> para consumir os dados da AWS. Enquanto isso, o site continua lendo os JSONs normalmente.

---

## 🔍 Monitoramento e Logs

**CloudWatch Logs** (onde os `logger.info()` dos Lambdas são gravados):
> AWS Console → CloudWatch → Log Groups → `/aws/lambda/<nome-do-lambda>`

**Verificar última execução de um Lambda:**
```bash
aws lambda invoke \
  --function-name "market_updater" \
  --payload '{}' \
  --cli-binary-format raw-in-base64-out \
  response.json

cat response.json
```

**Verificar dados no DynamoDB:**
```bash
aws dynamodb scan \
  --table-name "trilha-market-data" \
  --region "us-east-1" \
  --max-items 1
```

---

## 🆘 Troubleshooting Rápido

| Problema | Causa | Solução |
|---|---|---|
| `AccessDenied` no deploy | Role IAM não propagada | Aguarde 30s e repita |
| Lambda com `timeout` | Tempo limite de 300s atingido | Verifique rede ou aumente `--timeout` |
| `ResourceNotFoundException` no DynamoDB | Tabela não criada | Execute `setup_dynamodb.sh` primeiro |
| `ParameterNotFound` no SSM | Parâmetro não criado | Execute `setup_dynamodb.sh` novamente |
| EventBridge não dispara | Regra desabilitada | AWS Console → EventBridge → Regras → Enable |

---

## 💡 Custos Estimados (Pós Free Tier)

| Serviço | Limite Free/Always Free | Uso Estimado | Custo Mensal |
|---|---|---|---|
| AWS Lambda | 1M invocações/mês para sempre | ~300 invocações/mês | **$0,00** |
| DynamoDB | 25 GB + 200M req/mês para sempre | < 1 MB | **$0,00** |
| EventBridge | Gratuito para eventos internos | 300 eventos/mês | **$0,00** |
| API Gateway | $1/1M chamadas após Free Tier | < 10K chamadas/mês | **~$0,01** |
| CloudWatch Logs | 5 GB/mês gratuito por 12 meses | < 10 MB/mês | **$0,00** |
| **TOTAL** | | | **≈ $0,01/mês** |
