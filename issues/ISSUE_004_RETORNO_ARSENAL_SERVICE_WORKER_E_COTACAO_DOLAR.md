# Issue 004: Correção do Retorno do Arsenal (Service Worker Redirect ERR_FAILED) & Alinhamento em Tempo Real do Dólar 🛡️💵

**Status:** Parcialmente Concluído — Problema 1 (Service Worker & Clean URLs) **CONCLUÍDO em 05/12/2026 (commit `f9eb9f1` / `ADR-035`)** | Problema 2 (Dólar) Pendente de Validação  
**Módulos:** `3_Front_End/loja.html`, `3_Front_End/sw.js`, `3_Front_End/js/ticker.js`, `3_Front_End/js/market-global-service.js`, `5_AWS_Cloud/lambdas/market_updater`  
**Prioridade:** Alta (Navegabilidade / Quebra visual de página em produção + Precisão de dados de mercado)  
**Autor:** Eric Macedo  
**Data de Criação:** 29 de Outubro de 2026  

---

## 1. Diagnóstico Técnico & Evidências

### 1.1. Problema 1: Impossibilidade de Voltar do Arsenal (`ERR_FAILED` no Chrome)
* **Sintoma:** Ao navegar até a página do *Arsenal do Conhecimento* (`/loja.html`) e clicar em "Voltar ao Simulador" (ou no logotipo), a página quebra com a mensagem:
  > *"Não é possível acessar esse site — A página https://www.trilhadosjuros.com.br/index.html pode estar temporariamente indisponível... ERR_FAILED"*
* **Evidência no Console (Chrome DevTools):**
  ```text
  The FetchEvent for "https://www.trilhadosjuros.com.br/index.html" resulted in a network error response: 
  a redirected response was used for a request whose redirect mode is not "follow".
  ```
* **Causa Raiz Arquitetural:**
  1. O link de retorno em `loja.html` (linha 154) aponta para `href="index.html"`.
  2. A Vercel possui a diretiva `cleanUrls: true` configurada no `vercel.json`. Quando o navegador solicita `/index.html`, o servidor da Vercel responde com um redirecionamento HTTP **308 Permanent Redirect** para a rota canônica `/`. Adicionalmente, há canonicalização do subdomínio `www` para o domínio ápice `trilhadosjuros.com.br`.
  3. O Service Worker (`sw.js`) intercepta todos os eventos de `fetch`. Na especificação da Fetch API do Chromium para Service Workers, se uma requisição de navegação (`event.request.mode === 'navigate'`) é interceptada e a resposta da rede é um redirecionamento HTTP que não possui modo `'follow'` configurado ou é manipulada de forma genérica, o navegador aborta a navegação por segurança e dispara o erro fatal `ERR_FAILED`.
  4. Como o bloco `.catch()` em `sw.js` captura a exceção e retorna `undefined`, o `event.respondWith()` falha e a tela preta com dinossauro/ERR_FAILED é renderizada.

---

### 1.2. Problema 2: Cotação do Dólar Defasada / Incorreta
* **Sintoma:** O painel de mercado e/ou letreiro exibem o Dólar cotado a **R$ 5,10**, enquanto a cotação real oficial do fechamento em 29/10/2026 é de **R$ 5,38** (alta de +0,72%).
* **Causa Raiz Arquitetural:**
  1. A API Serverless da AWS (`GET /v1/market`) retornou o snapshot gravado no DynamoDB às 18:00 BRT:
     ```json
     {"currencies": {"USD": {"name": "Dollar", "buy": 5.1, "variation": 0.0}}}
     ```
  2. Esse valor de `5.1` é exatamente o valor estático que estava no fallback de segurança legado da Lambda `market_updater`, acionado quando a consulta da Lambda à AwesomeAPI falhou sem headers de browser.
  3. No front-end, o `market-global-service.js` salva a resposta em `sessionStorage` por 10 minutos (`hg_market_cache`). Se o cache foi populado com a resposta da AWS de `5.10`, o usuário continua vendo `R$ 5,10` mesmo com o mercado operando em patamares superiores.
  4. Além disso, há dependência de ordem de carregamento entre o fallback rápido da AWS e a requisição em tempo real da AwesomeAPI no `ticker.js`.

---

## 2. Soluções de Engenharia Planejadas

### 2.1. Correção Definitiva do Retorno do Arsenal & Páginas Satélites
1. **Padronização de Links Canônicos (`loja.html` e demais páginas):**
   - Alterar todos os links de retorno que apontam para `index.html` para a rota limpa canônica:
     ```html
     <!-- Antes -->
     <a href="index.html" class="back-btn">Voltar ao Simulador</a>

     <!-- Depois -->
     <a href="/" class="back-btn">Voltar ao Simulador</a>
     ```
   - Aplicar a mesma padronização em `artigos.html`, `termos.html`, `sobre.html` e `privacidade.html`.
2. **Blindagem de Navegação no Service Worker (`sw.js`):**
   - No evento `fetch`, identificar requisições de navegação (`event.request.mode === 'navigate'`).
   - Se for uma navegação para a home ou página limpa, responder diretamente com o shell em cache ou delegar a navegação para o navegador resolver os redirects da Vercel sem conflito de FetchEvent:
     ```javascript
     if (event.request.mode === 'navigate') {
       event.respondWith(
         fetch(event.request).catch(() => caches.match('/index.html') || caches.match('/'))
       );
       return;
     }
     ```

### 2.2. Correção e Sincronização em Tempo Real do Câmbio (Dólar / Euro / BTC)
1. **Atualização Imediata do DynamoDB via Lambda AWS:**
   - Executar a Lambda `market_updater` atualizada (que agora conta com o User-Agent correto) para sobrescrever a chave `2026-10-29` no DynamoDB `trilha-market-data` com os valores reais da AwesomeAPI (`USD = R$ 5,38`, `EUR = R$ 6,02`, `BTC = R$ 415.243`).
2. **Priorização em Tempo Real no Front-End:**
   - No `market-global-service.js`, sincronizar a exibição das moedas principais diretamente com o feed em tempo real da AwesomeAPI (já liberado no CSP), utilizando o DynamoDB apenas como contingência de segundo nível.
   - Ajustar o `ticker.js` para atualizar o card `DÓLAR` de forma atômica e idempotente assim que o dado do mercado é carregado.

---

## 3. Checklist de Execução

- [x] **Passo 1:** Substituir `href="index.html"` por `href="/"` em `loja.html`, `artigos.html`, `termos.html`, `sobre.html` e `privacidade.html` *(estendido também para `index.html`, artigos satélites, `noticias/`, `manifest.json` e `4_Automacao_IA/editorial_engine.py`)*.
- [x] **Passo 2:** Atualizar o manipulador de navegação no `sw.js` para tolerar redirects 308 de `cleanUrls` sem disparar `TypeError` no Chrome *(removido `./index.html` do pré-cache, adicionado Network-First para `navigate`, guarda `!response.redirected`, validação estrita de `URL.origin` e bypass de `/api/`, `/hq/`, `/cabeca`)*.
- [ ] **Passo 3:** Disparar a Lambda AWS `market_updater` para atualizar os valores de câmbio no DynamoDB.
- [x] **Passo 4:** Validar no DevTools (Network e Console) o fluxo: Home -> Arsenal -> Voltar para Home *(validado em produção em 05/12/2026)*.
- [ ] **Passo 5:** Validar a exibição da cotação do Dólar (`R$ 5,38` em vez de `5,10`) no Ticker e no Painel Global.
- [x] **Passo 6:** Bump de versão do Service Worker (`trilha-juros-v777`, sincronizado acima da `v776` de `origin/main`), commit (`f9eb9f1`), deploy e push com auditoria Gitleaks.
