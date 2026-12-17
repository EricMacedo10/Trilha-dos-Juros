# ☁️ Trilha dos Juros - AWS Cloud Architecture

Este diretório contém toda a infraestrutura em nuvem (Serverless) do ecossistema Trilha dos Juros.
A arquitetura foi desenhada para ter **alta disponibilidade, zero manutenção de servidores (NoOps) e custo praticamente nulo** através do AWS Free Tier e níveis Always Free.

## 🏗️ Filosofia da Arquitetura (Side-by-Side)

A infraestrutura AWS atua como o **Back-end e Banco de Dados** oficial do sistema.
*   **Front-end (Vercel):** Continua intacto. O site estático e as Serverless Functions da Vercel farão `fetch` dos dados expostos pela AWS.
*   **Versionamento (Git):** O Git deixa de armazenar arquivos `.json` mutáveis com cotações (evitando rebase conflicts) e volta a armazenar apenas código-fonte.

## 📂 Estrutura do Diretório

A organização segue os padrões Enterprise para projetos Python na AWS:

*   `/lambdas`: Contém as funções Serverless (os antigos robôs Python locais) empacotadas.
*   `/dynamodb`: Definições de schema (IaC) das tabelas NoSQL.
*   `/api_gateway`: Definições OpenAPI das rotas públicas que a Vercel vai consumir.
*   `/eventbridge`: Agendamentos de tempo (Cron jobs) que disparam os Lambdas.
*   `/infrastructure`: Scripts automatizados bash (`.sh`) para fazer o deploy com 1 comando.
*   `/docs`: Documentação de arquitetura (ADRs) e guias de deploy.

## 🚀 Deploy e CI/CD Blindado

Para evitar problemas de *ImportModuleError* devido a binários compilados para Windows (como extensões em C/Rust do pacote `pydantic-core` usado em LLMs), a arquitetura adotou um **deploy script customizado**.

### Como fazer Deploy Seguro
Sempre que atualizar código ou bibliotecas (`requirements.txt`), execute na raiz do projeto:

```powershell
.\build_and_deploy.ps1
```

O que o script faz:
1. Faz o build de cada Lambda localmente na pasta `5_AWS_Cloud\.build`.
2. Força o `pip` a usar a flag `--platform manylinux2014_x86_64`, que baixa as dependências pré-compiladas especificamente para Amazon Linux 2 (o sistema operacional da AWS Lambda).
3. Compacta o código em `.zip` e faz o *Hot-Swap* (update) na AWS instantaneamente via AWS CLI.

## 📡 Observabilidade e Monitoramento (Zero Cost)

O ecossistema é blindado por uma malha de **CloudWatch Alarms** integrados ao **Amazon SNS**, garantindo que qualquer falha nos motores lógicos seja notificada instantaneamente.

### Como funciona
- Uma métrica nativa da AWS (`Errors`) vigia as 5 Lambdas do projeto.
- Se qualquer uma delas disparar um erro de execução (timeout, falha de API, syntax error), o alarme entra em estado `ALARM`.
- Um e-mail push é disparado para `ericmacedo10@gmail.com` apontando exatamente qual robô falhou.

### Setup Automatizado
Caso as Lambdas sejam recriadas ou apagadas, você pode reativar a malha de segurança com 1 comando:
```bash
bash infrastructure/setup_alerts.sh
```
*(Certifique-se de usar o Git Bash e aprovar a subscrição no seu Gmail).*

## 🌐 Endpoints REST Públicos (API Gateway — `vn08xobog4`)

Todas as rotas são servidas pela Lambda `api_handler` com suporte a CORS (`*`), cache HTTP e fallback temporal D-3 (alta disponibilidade contra fins de semana e feriados):

*   `GET /v1/market`: Consolidação multi-fonte (AwesomeAPI + Yahoo Finance + BCB SGS) com taxas Selic, CDI, Moedas, Ibovespa e FIIs.
*   `GET /v1/commodities`: Cotações de Ouro, Prata, Petróleo Brent e Café (Yahoo Finance).
*   `GET /v1/radar`: Eventos econômicos de alto impacto do dia.
*   `GET /v1/editorial/{edition}`: Feed editorial gerado por IA (`morning`, `coffee`, `evening`).
*   `GET /v1/lives`: **[v94.0]** Grade em tempo real das Lives da Ágora Investimentos (Morning Call, Sala do Trade, Fechamento de Mercado) extraída via scraping resiliente da aba `/streams` com custo zero de API. Consumido via arquitetura **Dual-Engine** no front-end (`youtube-service.js`).

## 🚀 Account Info

*   **Account ID:** `<YOUR_AWS_ACCOUNT_ID>`
*   **Region:** us-east-1 (N. Virginia)
*   **Deploy User:** ericmacedo10aws (IAM Admin)
*   **API Gateway Base URL:** `https://vn08xobog4.execute-api.us-east-1.amazonaws.com/v1`

