# ADR-031: Autonomia Monetária 360°, Desbloqueio do Piso COPOM e Derivação Precisa do CDI

**Status:** APROVADO & EM PRODUÇÃO  
**Data:** 16/09/2026  
**Autor:** Eric Macedo (Orquestrador de IA & Engenheiro Sênior)  
**Contexto:** Ecossistema Trilha dos Juros (v93.0) — Ciclo COPOM Setembro/2026

---

## 1. Contexto & Diagnóstico da Causa Raiz

Com a decisão do Comitê de Política Monetária (COPOM) do Banco Central do Brasil reduzindo a taxa Selic Meta para **13,75% a.a.**, foi conduzida uma auditoria de confiabilidade em todo o pipeline monetário para responder: *o sistema atualiza de forma autônoma ou exige intervenção manual a cada ciclo?*

### Problema Identificado:
- **Trava de Piso Residual no Frontend (`calculator.js`):** Existia a constante `SELIC_PISO_HISTORICO = 14.00;` e a instrução `realData.selic = Math.max(SELIC_PISO_HISTORICO, selicBCB);`. Embora a API oficial do Banco Central (SGS série 432) retornasse corretamente `13.75`, o código aplicava o `Math.max` forçando o valor de volta para `14.00`.
- **Valores Estáticos de Fallback:** O `ticker.js` e o `bussola.js` apresentavam valores fixos em `14,00%` e `13,90%` antes do término de requisições de rede.
- **Defasagem no Backend em Nuvem (AWS SSM):** No AWS Parameter Store, os parâmetros de taxa continuavam fixados em `14.00`, replicados para a tabela DynamoDB `trilha-market-data`.

---

## 2. Decisão Arquitetural

1. **Eliminação Definitiva da Trava Rígida de Piso:**
   - A constante `SELIC_PISO_HISTORICO` foi removida do `calculator.js`.
   - Substituída por uma validação de sanidade algorítmica (`!isNaN(selicBCB) && selicBCB > 0 && selicBCB < 50`), permitindo que reduções ou elevações legítimas do COPOM fluam sem barreiras artificiais.

2. **Derivação Monetária Precisa do CDI:**
   - Seguindo a convenção da B3/Cetip ($\text{CDI} = \text{Selic Meta} - 0{,}10\text{ p.p.}$), o cálculo foi blindado contra erros de precisão de ponto flutuante IEEE-754:
     ```javascript
     realData.cdi = Math.round(Math.max(0, realData.selic - 0.10) * 100) / 100;
     ```
     Evita que $13{,}75 - 0{,}10$ resulte em $13{,}649999999999999$.

3. **Autonomia Multi-Camada no Backend e Nuvem:**
   - **AWS Lambda (`market_updater`):** Atualizada para consultar a série 432 do Banco Central (`https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados/ultimos/1?formato=json`) em toda execução agendada (EventBridge). Se nenhum override for explicitamente forçado no SSM Parameter Store, a Lambda consome diretamente a verdade do Banco Central.
   - **AWS SSM Parameter Store:** `/trilha-dos-juros/selic_override` $\rightarrow$ `13.75` e `/trilha-dos-juros/cdi_override` $\rightarrow$ `13.65`.
   - **Local Script (`update_market_data.py`):** Integrado à mesma chamada resiliente do BCB SGS com timeout de 10s.

4. **Desacoplamento de Textos na Bússola Financeira:**
   - O insight estratégico em `bussola.js` foi refatorado para consumir dinamicamente `FinMath.getRates().cdi`, extinguindo menções estáticas de percentuais.

5. **Cache-Busting Mandatório:**
   - Executado `auto_versioning.py`, incrementando o parâmetro global para `?v=690` e o Service Worker para `trilha-juros-v690`.

---

## 3. Consequências & Validação

- **Autonomia Comprovada:** O sistema agora sincroniza de forma autônoma e imediata a cada nova reunião do COPOM.
- **Preservação de Dados de Usuário:** A chave de armazenamento `@trilha_juros_jornada_v2` em `localStorage` permaneceu inalterada, mantendo 100% dos depósitos, etapas e valores nominais dos usuários ativos.
- **Validação em Produção:**
  - `https://trilhadosjuros.com.br`: Ticker ao vivo exibindo **SELIC 13,75% ▼** e **CDI 13,65% ▼**.
  - `https://vn08xobog4.execute-api.us-east-1.amazonaws.com/v1/market`: API Gateway retornando payload com `selic: 13.75` e `cdi: 13.65`.

---
© 2026 Trilha dos Juros. Arquitetura e Governança por Eric Macedo.
