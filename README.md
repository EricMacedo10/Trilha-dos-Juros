# 📈 Trilha dos Juros - Terminal de Inteligência Financeira Premium

[![Status](https://img.shields.io/badge/Status-Produção-success?style=for-the-badge)](https://trilhadosjuros.com.br)
[![Build](https://img.shields.io/badge/CI%2FCD-Vercel%20Edge-black?style=for-the-badge)](https://vercel.com)
[![AI](https://img.shields.io/badge/Powered%20By-DeepSeek%20IA-green?style=for-the-badge)]()
[![Backend](https://img.shields.io/badge/Engine-Python%203.11-gold?style=for-the-badge)]()
[![Security](https://img.shields.io/badge/Cyber--Defense-Gitleaks%20|%20Dependabot-red?style=for-the-badge)]()

**Trilha dos Juros** (v82.4) é um **terminal de inteligência financeira autônomo**. Evoluindo de uma calculadora tradicional, o sistema funde precisão matemática de Renda Fixa (CDI, IPCA+, Juros Compostos) com um motor editorial de Inteligência Artificial *zero-toque*, envelopado em uma UX Premium inspirada nos terminais da Faria Lima (Dark Mode & Glassmorphism). E agora, 100% integrado ao **Google AdSense** para monetização contínua.

---

## 💎 Diferenciais Estratégicos & Arquiteturais

### 1. Hub Editorial Autônomo e Triple Engine Fallback
O cérebro do portal é operado por motores Python orquestrados via GitHub Actions:
- **Extração In-House Sênior (Zero Custo):** Substituição de APIs pagas por extração direta via `PyMuPDF` (Sabedoria Premium) e roteamento seguro com `curl_cffi` para bypass de proteções anti-bot (TLS Impersonation).
- **Motor Triplo de Contingência (Triple Engine):** Arquitetura de fallback em cascata no `radar_engine.py` e `editorial_engine.py` (Nativo -> Jina Reader -> Firecrawl) garantindo uptime de conteúdo.
- **DeepSeek AI (Zero Alucinação):** A IA atua como Editor Chefe, gerando os turnos (Morning Call, Evening). O motor conta com "Blindagem Temporal" (fuso BRT forçado) e "Trava Macro" alimentada pelo `macro_context.json` para imposição da "Verdade Absoluta" (como a Selic oficial, independente das notícias).

### 2. Motor Comercial: Arsenal Shopee Elite & Hotmart
Arquitetura robusta para maximização de *Yield* de conversão:
- **Curadoria Shopee Elite (v62.0):** Robô (`shopee_engine.py`) varre ofertas e produtos premium a cada 3h.
- **Blindagem Nuclear de Comissões:** O sistema `global_tag_guard` garante a injeção obrigatória das UTMs e IDs de afiliado antes de compilar o banco de dados `arsenal_products.json`.
- **Auditoria de Qualidade:** Motor Sentinela (`arsenal_guard.py`) detecta links *offline* (erro 404/500) e os remove instantaneamente da interface via *auto-hide*.

### 3. PWA Resiliente & UX Fintech
- **Service Worker Stale-While-Revalidate:** Cache otimizado e versionamento de payload dinâmico (`auto_versioning.py`) que erradica problemas de *cache trap*.
- **Member Mode (Economia de API):** Proteção inteligente das cotas da HG Brasil. O site persiste os dados globais em `sessionStorage` a cada 10 minutos para blindar os limites e acelerar a renderização do Painel de Mercado e Ticker.
- **Redundância Multi-Fonte:** Se a fonte primária (HG Brasil) falhar na pré-abertura, o frontend aciona o Yahoo Finance e AwesomeAPI automaticamente (Failover Architecture).

### 4. Gestão Patrimonial e B2B (Bússola Trilha)
- **Diagnóstico Gamificado:** Avaliação interativa da saúde financeira do usuário gerando um *score* termométrico de criticidade e planos de ação.
- **Wealth Management:** Geração de relatórios executivos sob medida para clientes alta-renda (Private Banking), exportados com segurança.

---

## 🏗️ Arquitetura de Fluxo de Dados (v82.4)

```mermaid
graph TD
    A[Fontes Oficiais: Tesouro, B3, Ágora] -->|PyMuPDF / Scraper| B(Python DeepSeek Engine)
    I[HG Brasil / AwesomeAPI] -->|Market & FII Fallback| M(Market Global Service)
    B -->|Watchdog & CI/CD| C[editorial_feed.json & radar_data.json]
    S[Shopee / Hotmart] -->|Auditoria / Tag Guard| G(Shopee / Hotmart Engines)
    G -->|Validado & Rastreado| H[arsenal_products.json]
    C -->|Fetch dinâmico + Cache v=XX| E[Frontend Glassmorphism SPA]
    M -->|Redundância Multi-Fonte| E
    H -->|Ticker Dourado| E
    E -->|Bússola Trilha & Relatórios| F[Investidor High-Net-Worth]
```

---

## 🛠️ Stack Tecnológica & Cyber-Defense

- **Frontend:** Vanilla JS (ES6+), CSS3 Nativo (Sem frameworks inflados), PWA nativo.
  - *Mobile Layout Hardening:* Regras globais avançadas de CSS aplicadas diretamente às raízes de UI (Grid e Flexbox bounded constraints) para assegurar que `<canvas>` do Chart.js e componentes `.glass-card` jamais extrapolem 100vw no mobile.
- **Backend (Edge):** Node.js via Vercel Serverless Functions (`/api/news`, `/api/tesouro`, `/api/hg`).
- **Automação (Actions):** Python 3.11, PyMuPDF, curl_cffi.
- **Cyber-Defense (ADR-014 / v82.4):**
    1. **Local:** `Gitleaks v8.30` configurado no pre-commit bloqueando qualquer padrão `sk-`, `ghp_`, senhas e `.env`.
    2. **Remoto:** *GitHub Push Protection* + *Secret Scanning* contínuo.
    3. **Resolução Contínua de Vulnerabilidades:** Atualização dinâmica de dependências Python (ex: Bump do pacote *requests* nas Lambdas) garantindo Zero Alertas no Dependabot do GitHub.
    4. **Integridade Git:** Watchdog Editorial que elimina colisões silenciosas de *rebase* e resolve loops infinitos na fila do GitHub Actions.

---

## 🚀 Ambiente de Produção
Para visualizar a plataforma, acesse: [trilhadosjuros.com.br](https://trilhadosjuros.com.br)

---
*Todos os endpoints sensíveis são roteados via proxy na Vercel e as chaves (API Keys) são injetadas estritamente a nível de servidor via GitHub Secrets / Vercel Environment Variables (Clean-Secret Architecture).*

© 2026 Trilha dos Juros. Desenvolvido e blindado por Eric Macedo.
