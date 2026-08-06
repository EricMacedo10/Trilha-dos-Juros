/**
 * Service Worker — Trilha dos Juros
 * Estratégia Sênior de Cache em 3 camadas:
 *   1. Cache de Instalação (ASSETS_TO_CACHE): arquivos críticos do shell da app — ~50 KB
 *   2. Cache HTTP Nativo da CDN Vercel (Cache-Control: immutable): frames WebP — 8 MB
 *      → OS frames NÃO ficam aqui para proteger o armazenamento local do usuário.
 *   3. Stale-While-Revalidate: demais recursos em background.
 *
 * IMPORTANTE:
 *   - A pasta frames/ é servida com Cache-Control: immutable via vercel.json.
 *     O navegador cacheia localmente sem precisar do SW.
 *   - Respostas 206 (parciais) são ignoradas (compatibilidade com vídeos).
 *   - Requisições externas (CORS) não são interceptadas.
 */

'use strict';

const CACHE_NAME = 'trilha-juros-v645';

// Shell mínimo da aplicação (~50 KB). Frames WebP ficam no cache HTTP da CDN.
const ASSETS_TO_CACHE = [
  './',
  './index.html',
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
// (frames são pesados e já têm cache HTTP imutável pela CDN)
const BYPASS_PATTERNS = [
  /\/frames\//,          // WebP frames (8 MB total)
  /\/assets\/.*\.(mp4|mov|avi|webm)$/  // Vídeos brutos
];

function shouldBypass(url) {
  return BYPASS_PATTERNS.some(pattern => pattern.test(url));
}

// ── Install: pré-cache do shell ──────────────────────────────────────────────
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      console.log('[SW] Pré-cache do shell da aplicação');
      return cache.addAll(ASSETS_TO_CACHE);
    })
  );
  self.skipWaiting(); // Ativa imediatamente sem esperar abas antigas fecharem
});

// ── Activate: limpa caches antigos ──────────────────────────────────────────
self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((cacheNames) => {
      return Promise.all(
        cacheNames
          .filter(name => name !== CACHE_NAME)
          .map(name => {
            console.log('[SW] Removendo cache obsoleto:', name);
            return caches.delete(name);
          })
      );
    })
  );
  self.clients.claim();
});

// ── Fetch: Stale-While-Revalidate ────────────────────────────────────────────
self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;

  const url = event.request.url;

  // 1. Não intercepta requisições externas (CDNs, APIs, GA, AdSense)
  if (!url.startsWith(self.location.origin)) return;

  // 2. Frames WebP e vídeos: deixa o cache HTTP da CDN/navegador resolver
  if (shouldBypass(url)) return;

  // 3. Respostas 206 (parcial/range): incompatível com Cache API
  event.respondWith(
    caches.match(event.request).then((cachedResponse) => {
      const networkFetch = fetch(event.request)
        .then((networkResponse) => {
          if (
            networkResponse.ok &&
            networkResponse.status !== 206 &&
            url.startsWith('http')
          ) {
            const clone = networkResponse.clone();
            caches.open(CACHE_NAME).then(cache => cache.put(event.request, clone));
          }
          return networkResponse;
        })
        .catch(() => {
          console.warn('[SW] Offline — usando cache para:', url);
        });

      // Retorna cache imediatamente (se existir) + revalida em background
      return cachedResponse || networkFetch;
    })
  );
});
