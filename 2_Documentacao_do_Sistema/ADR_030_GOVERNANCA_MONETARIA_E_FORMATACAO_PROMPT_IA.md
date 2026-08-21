# ADR-030: Governança Monetária, Pré-Formatação de Prompts IA e Sincronização AWS SSM

**Status:** APROVADO & EM PRODUÇÃO  
**Data:** 21/08/2026  
**Autor:** Eric Macedo (Orquestrador de IA & Engenheiro Sênior)  
**Contexto:** Terminal de Inteligência Financeira — Trilha dos Juros (v91.1)

---

## 1. Contexto & Problema Identificado

Durante a execução dos ciclos editoriais matutinos e intermediários (Morning Call e Coffee Break), foi observada uma inconsistência dupla na geração do texto pela IA (DeepSeek):
1. **Truncamento de Casas Decimais Cambiais:** O Dólar aparecia truncado como `"R$ 5,1"` em vez de `"R$ 5,10"` ou `"R$ 5,19"`.
2. **Taxa Selic Defasada:** O texto continuava citando a Selic em `14,25% a.a.` mesmo após o corte oficial do COPOM para `14,00% a.a.`

### Análise de Causa Raiz (Root Cause Analysis - 360°):
- **Camada de Injeção de Prompt:** O código Python (local e na AWS Lambda) injetava valores numéricos de ponto flutuante (`float`) brutos no texto do prompt (ex: `5.1857` ou `5.1`). O modelo de linguagem, ao tentar inferir a conversão decimal para o padrão brasileiro (`. -> ,`), truncava o número de forma incorreta.
- **Camada de Nuvem (AWS SSM Parameter Store):** O backend de produção é alimentado via AWS API Gateway conectada a tabelas DynamoDB (`trilha-market-data` e `trilha-editorial-feed`). No **AWS SSM Parameter Store**, os parâmetros `/trilha-dos-juros/selic_override` e `/trilha-dos-juros/cdi_override` estavam configurados como `14.25` desde 29/06/2026. A Lambda `market_updater` lia o SSM e gravava no DynamoDB, perpetuando o valor defasado para o gerador editorial e para o endpoint `/market`.
- **Camada de Front-End:** Resquícios estáticos de `14,25%` persistiam em arquivos como `bussola.js` e `youtube_videos.json`.

---

## 2. Decisão Arquitetural

1. **Máscara Monetária Obrigatória na Entrada do Prompt:**
   - Nenhum valor de moeda ou taxa percentual pode ser passado como `float` puro para a LLM.
   - O código deve aplicar pré-formatação rígida com 2 casas decimais e separador de vírgula:
     ```python
     usd_fmt = f"{usd_buy:.2f}".replace('.', ',')
     selic_fmt = f"{float(selic_val):.2f}".replace('.', ',')
     ```
2. **Regras Anti-Alucinação Estritas no System/User Prompt:**
   - Adicionada cláusula mandatória de **Verdade Monetária**: caso notícias antigas (RSS) mencionem taxas defasadas, a IA é expressamente proibida de adotá-las, devendo usar exclusivamente o valor pré-formatado injetado.
   - Cláusula de formatação cambial proibindo explicitamente truncamentos de decimais.
3. **Protocolo de Governança COPOM (AWS SSM + macro_context.json):**
   - A fonte de verdade das taxas para a nuvem passa a ser centralizada e sincronizada entre o `macro_context.json` local e o AWS SSM Parameter Store (`/trilha-dos-juros/selic_override` e `cdi_override`).

---

## 3. Consequências & Validação

- **Prevenção Definitiva de Regressões:** A IA perdeu a capacidade de truncar centavos ou adotar taxas obsoletas.
- **Resiliência Multi-Camada:** Produção validada em tempo real via AWS CLI (`market_updater` e `editorial_runner` executados com sucesso gerando Selic 14,00% e Dólar formatado nos endpoints públicos da API).
- **Cache-Busting:** PWA atualizado globalmente para `v663` (`sw.js` com `trilha-juros-v663`), garantindo propagação instantânea nos navegadores.

---
© 2026 Trilha dos Juros. Arquitetura e Engenharia por Eric Macedo.
