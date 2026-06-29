# ADR 030: Migração para Infraestrutura Serverless AWS (Side-by-Side)

**Data:** 29 de Junho de 2026
**Status:** Aceito
**Contexto e Problema:**
O sistema Trilha dos Juros (v83) usa o repositório GitHub e os GitHub Actions tanto para CI/CD quanto para processamento de rotinas pesadas (Cron). Os dados coletados (Market Data, Radar, Editorial) são persistidos em arquivos `.json` diretamente no repositório.
Isso tem gerado:
1. Conflitos de Git Rebase (race conditions) quando múltiplos bots tentam gravar `.json` ao mesmo tempo.
2. Atrasos severos nas filas do GitHub Actions (até 45 min) para disparar os *morning calls*.
3. Um histórico de commits poluído (arquitetura não escalável).

**Decisão:**
Migrar a persistência de dados e as rotinas de automação em Python para a **AWS** utilizando uma arquitetura **100% Serverless** (Lambda, DynamoDB, API Gateway, EventBridge). A hospedagem do Front-end permanecerá na **Vercel**.

**Consequências e Ganhos:**
1. **Fim dos Conflitos Git:** O repositório volta a guardar apenas código. Dados ficam em tabelas NoSQL no DynamoDB.
2. **Cron Perfeito (EventBridge):** Execuções garantidas no milissegundo, sem filas de espera.
3. **Zero Downtime:** A migração será *Side-by-Side*. Os arquivos atuais não serão deletados até a AWS estar 100% funcional.
4. **Custo:** Nulo ou quase nulo (Free Tier vitalício para Lambda e DynamoDB até os limites da conta).
5. **Portfólio:** Estabelece o Eric Macedo como um Arquiteto Cloud / DevSecOps maduro e com projetos de calibre internacional.
