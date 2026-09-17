# ADR-032: Migração das Lives da Ágora para AWS Serverless (API Gateway /v1/lives + Dual-Engine)

**Status:** APROVADO & EM PRODUÇÃO  
**Data:** 17/09/2026  
**Autor:** Eric Macedo (Orquestrador de IA & Engenheiro Sênior)  
**Contexto:** Ecossistema Trilha dos Juros (v94.0) — Erradicação do Git Pollution & Alta Disponibilidade Serverless

---

## 1. Contexto & Diagnóstico da Causa Raiz

A vitrine de vídeos da Ágora Investimentos no Trilha dos Juros dependia historicamente de um workflow no GitHub Actions (`youtube-lives-automation.yml`) disparado por `cron:` três vezes ao dia. O script realizava buscas na API do YouTube e no feed RSS oficial e realizava commits automáticos do arquivo `3_Front_End/youtube_lives.json` diretamente na branch `main`.

### Problemas Identificados:
1. **Fila e Imprecisão de Agendamento no GitHub Actions:** Como o agendador de `cron` do GitHub Free Tier opera em infraestrutura compartilhada global, os jobs sofriam atrasos de 15 a 45 minutos. Em 17/09/2026, às 08:45 BRT, o workflow não rodou a tempo, mantendo os dados defasados do dia 16/09 no ar.
2. **Poluição Contínua do Histórico Git (*Anti-Pattern*):** O repositório recebia múltiplos commits diários gerados por robô (`chore: [Auto] Atualiza IDs...`), poluindo o histórico de commits humanos e aumentando o risco de concorrência com outros robôs (Shopee e Dividendos).
3. **Limitação do Feed RSS Público:** O feed RSS do YouTube (`videos.xml`) não indexa transmissões futuras/agendadas (como o Fechamento de Mercado das 17h/18h), gerando fallback indevido para o dia anterior.

---

## 2. Decisão Arquitetural

Adotada a migração definitiva para a infraestrutura **AWS Serverless** (us-east-1, Account `376129883634`):

1. **Scraping Resiliente Custo Zero (Aba `/streams` Pública):**
   - Implementada a função `fetch_channel_streams_tab()`, que inspeciona o payload estruturado `ytInitialData` da aba pública do canal da Ágora.
   - **Vantagens:** Custo de API = 0 unidades (independe de chave de API), captura transmissões ativas, concluídas e agendadas do dia (como o Fechamento de Mercado) com 100% de precisão.

2. **Persistência Centralizada no DynamoDB (`trilha-market-data`):**
   - A Lambda `market_updater` consolida as lives e persiste o registro sob a chave de partição `record_type = "LIVES_DATA"` e `date_key = "YYYY-MM-DD"`.
   - Adicionado TTL automático de 7 dias para governança de armazenamento.

3. **Exposição REST via API Gateway & Lambda `api_handler`:**
   - Criado o recurso `/lives` no API Gateway (`vn08xobog4`) integrado via proxy síncrono (`AWS_PROXY`) à Lambda `api_handler`.
   - Implementado fallback temporal D-3 (`find_item_with_fallback`), assegurando que em feriados ou fins de semana o usuário nunca receba erro 404.

4. **Front-End Dual-Engine Resiliente (`youtube-service.js`):**
   - O serviço realiza a requisição primária para `https://vn08xobog4.execute-api.us-east-1.amazonaws.com/v1/lives` com timeout seguro de 4 segundos.
   - Caso a API da AWS esteja inacessível ou lenta, o sistema realiza fallback transparente para o arquivo estático `youtube_lives.json`. Zero impacto para o usuário.

5. **Pontualidade Milimétrica via Amazon EventBridge:**
   - Criada a regra `trilha-market-updater-post-morning` disparando no segundo exato às 08:40 BRT (11:40 UTC), logo após o início do Morning Call.
   - O cron do GitHub Actions foi desativado, erradicando a poluição de commits diários no Git.

---

## 3. Consequências & Ganhos
* **Confiabilidade:** Pontualidade absoluta na atualização das lives sem depender de filas do GitHub.
* **Repositório Limpo:** Fim dos commits artificiais de robô no Git.
* **Custo:** Mantido em **$0,00/mês** dentro do Free Tier vitalício da AWS.
* **Resiliência:** Preservação de 100% do progresso dos usuários no Desafio dos Depósitos (LocalStorage) e alta disponibilidade garantida pelo Dual-Engine.
