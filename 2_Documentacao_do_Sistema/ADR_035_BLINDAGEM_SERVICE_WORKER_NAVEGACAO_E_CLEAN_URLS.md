# ADR-035: Blindagem de Navegação do Service Worker (Fix `ERR_FAILED` com `cleanUrls`), Padronização de URLs Canônicas e Hardening de Segurança PWA

**Status:** APROVADO & EM PRODUÇÃO  
**Data:** 05/12/2026  
**Autor:** Eric Macedo (Orquestrador de IA & Engenheiro Sênior)  
**Commit de Referência:** `f9eb9f1` (`trilha-juros-v777`)  
**Contexto:** Ecossistema Trilha dos Juros (v95.3) — Correção definitiva de quebra de navegação ao retornar de páginas satélites para a Home e endurecimento de segurança do Service Worker.

---

## 1. Contexto & Diagnóstico da Causa Raiz

Ao acessar páginas internas do site (ex.: `/loja`, `/artigos`, `/sobre`, `/termos`, `/privacidade`) e clicar em "Voltar ao Simulador" (ou no logotipo), o Chrome interrompia a navegação com a tela de erro `ERR_FAILED` e registrava no Console:

```text
The FetchEvent for "https://www.trilhadosjuros.com.br/index.html" resulted in a network error response:
a redirected response was used for a request whose redirect mode is not "follow".
```

**Causa Raiz Técnica (3 fatores combinados):**
1. **Links internos com extensão `.html`:** Os links de retorno das páginas satélites apontavam para `href="index.html"` (ou `../index.html`), e o `manifest.json` apontava `start_url` para `/index.html?source=pwa`.
2. **Redirecionamento HTTP 308 da Vercel (`cleanUrls: true`):** Com `"cleanUrls": true` configurado em `3_Front_End/vercel.json`, qualquer requisição a `/index.html` recebe um redirect 308 para a rota canônica `/`.
3. **Cache "envenenado" no Service Worker (`3_Front_End/sw.js`):**
   - `ASSETS_TO_CACHE` incluía `'./index.html'`. Na instalação (`cache.addAll`), o `fetch('./index.html')` seguia o redirect 308 e salvava no Cache Storage uma `Response` marcada internamente pelo navegador como `redirected: true`.
   - Ao clicar em "Voltar", o navegador criava uma requisição de navegação (`mode: 'navigate'`), cujo modo obrigatório é `redirect: 'manual'` (não `'follow'`). O Service Worker devolvia a resposta em cache (`redirected: true`) diretamente ao `event.respondWith()`, levando o Chromium a abortar a navegação por segurança da Fetch Spec (`ERR_FAILED`).

---

## 2. Decisões Arquiteturais

### 2.1. Blindagem de Navegação & Segurança no Service Worker (`3_Front_End/sw.js`)
- **Remoção de `./index.html` do pré-cache:** Mantida exclusivamente a rota canônica `'./'` em `ASSETS_TO_CACHE`, evitando que um redirect 308 seja gravado no Cache Storage durante o evento `install`.
- **Guarda `isCacheableResponse(response)`:** Somente respostas `ok`, `status === 200`, `type === 'basic'` e `!response.redirected` podem ser gravadas no cache.
- **Estratégia Network-First para navegações (`event.request.mode === 'navigate'`):** Executa `fetch(event.request)` preservando o modo `redirect: 'manual'`, permitindo que respostas `opaqueredirect` (HTTP 308 da Vercel) sejam seguidas nativamente pelo navegador sem disparar `ERR_FAILED`. Em modo offline, utiliza fallback seguro para `caches.match('./')` (verificando `!fallback.redirected`) ou retorna resposta HTTP `503` limpa.
- **Hardening de Cibersegurança:**
  - Validação estrita de protocolo (`http:`/`https:`) e mesma origem via `new URL(event.request.url).origin === self.location.origin`, substituindo `startsWith(origin)` (que é vulnerável a *domain-prefix spoofing*, ex.: `trilhadosjuros.com.br.evil.com`).
  - Bypass obrigatório de cache para rotas dinâmicas/restritas (`/api/`, `/hq/`, `/cabeca`) além de `/frames/` e vídeos brutos.
  - Feeds JSON dinâmicos com query string (`?v=timestamp`) ignorados no cache do SW para evitar poluição do Cache Storage.
- **Invalidação Global de Cache:** Incremento sincronizado de `CACHE_NAME` para `trilha-juros-v777` (acima da versão `v776` gerada pelas automações em `origin/main`), forçando a remoção automática de caches antigos no evento `activate`.

### 2.2. Padronização de Rotas Limpas Canônicas & Proteção contra Tabnabbing
- **HTML & SSG:** Todos os links internos atualizados para URLs limpas canônicas (`/`, `/loja`, `/artigos`, `/sobre`, `/termos`, `/privacidade`, `/artigo-cdi`, `/artigo-juros-compostos`, `/artigo-orcamento`) em:
  - `3_Front_End/index.html`, `loja.html`, `artigos.html`, `artigo-cdi.html`, `artigo-juros-compostos.html`, `artigo-orcamento.html`, `sobre.html`, `termos.html`, `privacidade.html` e `noticias/morning-call-2026-06-29.html`.
  - Template gerador de notícias SSG em `4_Automacao_IA/editorial_engine.py` (garantindo que novas páginas geradas automaticamente já nasçam com `href="/"`).
- **Manifesto & Registro PWA:** `3_Front_End/manifest.json` atualizado para `"start_url": "/?source=pwa"` e registro do Service Worker em `3_Front_End/index.html` padronizado para `navigator.serviceWorker.register('/sw.js', { scope: '/' })`.
- **Proteção contra Reverse Tabnabbing:** Adicionado `rel="noopener noreferrer"` nos links `target="_blank"` alterados em `loja.html` e `index.html`.

---

## 3. Validação & Consequências

- **Testes Executados:** Validação de sintaxe JS/Python/JSON, verificação de ausência de links internos `.html`, simulação unitária do Service Worker (redirect 308 → `opaqueredirect`, cache de `/`, bloqueio de spoofing de origem e bypass de `/api/`, `/hq/`, `/cabeca`) e varredura de segredos aprovada pelo **Gitleaks** (`no leaks found`).
- **Verificação em Produção:** Fluxo de ida e volta entre a Home (`/`) e páginas satélites (`/loja`, `/artigos`, institucionais) validado sem `ERR_FAILED`.
- **Nota de Segurança Operacional:** Registrada recomendação de avaliação futura sobre a exposição pública das rotas internas `3_Front_End/hq/` e `3_Front_End/cabeca.html` (hoje excluídas do cache do SW, porém ainda presentes no diretório de deploy estático).
