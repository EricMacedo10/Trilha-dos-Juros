/**
 * Service Worker — Trilha dos Juros
 * Estratégia Sênior de Cache em 3 camadas:
 *   1. Cache de Instalação (ASSETS_TO_CACHE): arquivos críticos do shell da app — ~50 KB
 *   2. Cache HTTP Nativo da CDN Vercel (Cache-Control: immutable): frames WebP — 8 MB
 *      → Os frames NÃO ficam aqui para proteger o armazenamento local do usuário.
 *   3. Network-First para navegações (compatível com cleanUrls / HTTP 308 da Vercel)
 *      e Stale-While-Revalidate seguro para ativos estáticos da mesma origem.
 *
 * SEGURANÇA & CONFIABILIDADE:
 *   - Validação estrita de origem via URL.origin (evita spoofing por prefixo de domínio).
 *   - Rotas dinâmicas/sensíveis (/api/, /hq/, /cabeca) nunca entram no Cache Storage.
 *   - Respostas redirecionadas (response.redirected), parciais (206) ou não-'basic'
 *     nunca são cacheadas, evitando o erro fatal ERR_FAILED em navegações no Chrome.
 *   - Requisições externas (CORS) não são interceptadas.
 */

'use strict';

const CACHE_NAME = 'trilha-juros-v780';

// Shell mínimo da aplicação (~50 KB). Rota canônica '/' sem './index.html' (cleanUrls: true).
const ASSETS_TO_CACHE = [
  './',
  './css/style.css',
  './css/components.css',
  './js/news-service.js',
  './js/ticker.js',
  './js/calculator.js',
  './js/ui-controller.js',
  './js/gamification.js',
  './js/buying-power.js',
  './js/editorial-service.js',
  './js/radar-service.js',
  './js/compliance-service.js',
  './js/dictionary-service.js',
  './js/bussola.js',
  './js/budget-controller.js',
  './js/dividend-service.js',
  './js/treasury-service.js',
  './assets/logo_trilha.png',
  './manifest.json'
];

// Padrões que NUNCA devem entrar no Cache Storage do SW
const BYPASS_PATTERNS = [
  /^\/frames\//,                         // WebP frames (8 MB total — cache HTTP imutável na CDN)
  /^\/assets\/.*\.(mp4|mov|avi|webm)$/i, // Vídeos brutos
  /^\/api\//,                            // Endpoints serverless/dinâmicos
  /^\/hq(\/|$)/,                         // Painel administrativo (nunca cachear)
  /^\/cabeca(\.html)?$/                  // Interface local/restrita (nunca cachear)
];

function shouldBypass(pathname) {
  return BYPASS_PATTERNS.some((pattern) => pattern.test(pathname));
}

function isCacheableResponse(response) {
  return Boolean(
    response &&
    response.ok &&
    response.type === 'basic' &&
    response.status === 200 &&
    !response.redirected
  );
}

// ── Install: pré-cache seguro do shell (sem respostas redirecionadas) ────────
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      console.log('[SW] Pré-cache do shell da aplicação:', CACHE_NAME);
      return Promise.all(
        ASSETS_TO_CACHE.map((assetUrl) =>
          fetch(assetUrl, { cache: 'no-cache' })
            .then((response) => {
              if (isCacheableResponse(response)) {
                return cache.put(assetUrl, response);
              }
            })
            .catch(() => {
              // Não bloqueia a instalação se um ativo secundário falhar temporariamente
            })
        )
      );
    })
  );
  self.skipWaiting(); // Ativa imediatamente sem esperar abas antigas fecharem
});

// ── Activate: limpa caches antigos (incluindo caches com redirects) ──────────
self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((cacheNames) =>
      Promise.all(
        cacheNames
          .filter((name) => name !== CACHE_NAME)
          .map((name) => {
            console.log('[SW] Removendo cache obsoleto:', name);
            return caches.delete(name);
          })
      )
    )
  );
  self.clients.claim();
});

// ── Fetch: Network-First para navegação + SWR seguro para ativos estáticos ───
self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;

  let requestUrl;
  try {
    requestUrl = new URL(event.request.url);
  } catch {
    return;
  }

  // 1. Validação estrita de protocolo e mesma origem (impede spoofing por prefixo)
  if (
    (requestUrl.protocol !== 'https:' && requestUrl.protocol !== 'http:') ||
    requestUrl.origin !== self.location.origin
  ) {
    return;
  }

  // 2. Rotas ignoradas (frames, vídeos, /api/, /hq/, /cabeca)
  if (shouldBypass(requestUrl.pathname)) return;

  // 3. Requisições de navegação (troca de páginas/abas):
  //    Usa Network-First com event.request preservado (redirect: 'manual'),
  //    permitindo que o navegador processe redirects 308 (cleanUrls) sem ERR_FAILED.
  if (event.request.mode === 'navigate') {
    event.respondWith(
      fetch(event.request)
        .then((networkResponse) => {
          if (requestUrl.pathname === '/' && isCacheableResponse(networkResponse)) {
            const clone = networkResponse.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put('./', clone));
          }
          return networkResponse;
        })
        .catch(() =>
          caches.match('./').then((fallback) => {
            if (fallback && !fallback.redirected) return fallback;
            return new Response('Sem conexão no momento. Recarregue quando estiver online.', {
              status: 503,
              statusText: 'Service Unavailable',
              headers: { 'Content-Type': 'text/plain; charset=utf-8' }
            });
          })
        )
    );
    return;
  }

  // 4. Feeds JSON dinâmicos com cache-busting (?v=timestamp): não poluem o Cache Storage
  if (requestUrl.pathname.endsWith('.json') && requestUrl.search) {
    return;
  }

  // 5. Demais ativos estáticos da mesma origem: Stale-While-Revalidate seguro
  event.respondWith(
    caches.match(event.request).then((cachedResponse) => {
      const safeCached =
        cachedResponse && !cachedResponse.redirected ? cachedResponse : undefined;

      const networkFetch = fetch(event.request)
        .then((networkResponse) => {
          if (isCacheableResponse(networkResponse)) {
            const clone = networkResponse.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(event.request, clone));
          }
          return networkResponse;
        })
        .catch(() => {
          if (safeCached) return safeCached;
          return Response.error();
        });

      return safeCached || networkFetch;
    })
  );
});
