# 📈 Trilha dos Juros - Terminal de Inteligência Financeira Premium

[![Status](https://img.shields.io/badge/Status-Produção-success?style=for-the-badge)](https://trilhadosjuros.com.br)
[![Build](https://img.shields.io/badge/CI%2FCD-Vercel%20Edge-black?style=for-the-badge)](https://vercel.com)
[![AI](https://img.shields.io/badge/Powered%20By-DeepSeek%20IA-green?style=for-the-badge)]()
[![Backend](https://img.shields.io/badge/Engine-Python%203.11-gold?style=for-the-badge)]()
[![Security](https://img.shields.io/badge/Cyber--Defense-Gitleaks%20|%20Dependabot-red?style=for-the-badge)]()

**Trilha dos Juros** (v95.2) é um **terminal de inteligência financeira autônomo**. Evoluindo de uma calculadora tradicional, o sistema funde precisão matemática de Renda Fixa (CDI, IPCA+, Juros Compostos e Poupança via Lei 12.703/2012 com TR Dinâmica) com um motor editorial de Inteligência Artificial *zero-toque*, envelopado em uma UX Premium inspirada nos terminais da Faria Lima (Dark Mode, Living Background Canvas & Glassmorphism). O projeto conta com **Living Background Engine em 2 Fases**, **Navegação Mobile Otimizada com Barra Neon Fixa**, **Vercel Edge CDN Hardening**, **Arquitetura de Dados Multi-Fonte Custo Zero ($0/mês)**, **Autonomia Monetária 360° (Copom Selic 13,75% / CDI 13,65%)**, **Observabilidade Sênior (CloudWatch + SNS)**, **Migração de Lives da Ágora para AWS Serverless**, **Governança de Segredos & Compliance LGPD**, **Blindagem SSRF em Edge Functions**, **Resiliência Serverless Multi-Feriados via DynamoDB Query Decrescente**, **Desacoplamento de Saldo a Resgatar e Rendimento Líquido nos Simuladores**, **Renderização Gráfica Comparativa a partir de 1 Mês** e **Blindagem CSP de Cotações em Produção**.

---

## 💎 Diferenciais Estratégicos & Arquiteturais

### 1. Hub Editorial Autônomo e Triple Engine Fallback
O cérebro do portal é operado por motores Python orquestrados via GitHub Actions:
- **Extração In-House Sênior (Zero Custo):** Substituição de APIs pagas por extração direta via `PyMuPDF` (Sabedoria Premium) e roteamento seguro com `curl_cffi` para bypass de proteções anti-bot (TLS Impersonation).
- **Motor Triplo de Contingência (Triple Engine):** Arquitetura de fallback em cascata no `radar_engine.py` e `editorial_engine.py` (Nativo -> Jina Reader -> Firecrawl) garantindo uptime de conteúdo.
- **DeepSeek AI (Zero Alucinação):** A IA atua como Editor Chefe, gerando os turnos (Morning Call, Coffee Break às 12:47 BRT, Evening). O motor conta com "Blindagem Temporal" (fuso BRT forçado) e "Trava Macro" alimentada pelo `market_data` do DynamoDB para imposição da "Verdade Absoluta" (como a Selic oficial, independente das notícias).

### 2. Motor Comercial: Arsenal Shopee Elite & Governança FinOps (v94.1)
Arquitetura robusta para maximização de *Yield* de conversão:
- **Curadoria Shopee Diária Otimizada:** Robô (`shopee_engine.py`) com ciclo diário programado para as 03:00 BRT, reduzindo drasticamente a sobrecarga de *Deployment Storage* na Vercel (economia de 87,5% em builds/mês) sem perda de frescor de catálogo.
- **Blindagem Nuclear de Comissões:** O sistema `global_tag_guard` garante a injeção obrigatória das UTMs e IDs de afiliado antes de compilar o banco de dados `arsenal_products.json`.
- **Auditoria de Qualidade:** Motor Sentinela (`arsenal_guard.py`) detecta links *offline* (erro 404/500) e os remove instantaneamente da interface via *auto-hide*.

### 3. PWA Resiliente, Segurança & Transparência Mobile (v94.1)
- **Zero Permissões Invasivas:** Arquitetura sandbox oficial garantindo que o Web App não solicita nem acessa câmera, microfone, fotos, contatos, localização GPS ou contas bancárias.
- **Desmistificação de Scanners OEM (Xiaomi/Samsung):** Selo no rodapé e Modal em Glassmorphism Dark Mode esclarecendo a verificação de vírus e o papel estritamente informativo de notificações opcionais.
- **Manifesto W3C Enriquecido:** Adição de metadados padronizados (`id`, `lang`, `categories: ["finance", "productivity"]`) para montagem transparente de WebAPKs no ecossistema Android.
- **Experiência Fluída:** Navegação em Single Page Application (SPA) ultra-rápida com *smooth scroll* instantâneo para retorno ao topo.
- **Service Worker Stale-While-Revalidate:** Cache otimizado e versionamento de payload dinâmico (`auto_versioning.py`) que erradica problemas de *cache trap*.
- **Fallback Temporal (API Gateway):** Em cenários de pré-abertura (ex: 07h da manhã antes dos motores IA dispararem), a Lambda busca automaticamente os dados de D-1 a D-3 e injeta a tag `is_fallback`, permitindo ao frontend renderizar a badge "Último Pregão" sem retornar falsos 404.
- **Member Mode (Economia de API):** Proteção inteligente das cotas da HG Brasil. O site persiste os dados globais em `sessionStorage` a cada 10 minutos para blindar os limites e acelerar a renderização do Painel de Mercado e Ticker.
- **Redundância Multi-Fonte:** Se a fonte primária (HG Brasil) falhar na pré-abertura, o frontend aciona o Yahoo Finance e AwesomeAPI automaticamente (Failover Architecture).

### 4. Engenharia de Dados & Performance Frontend (v85.0)
- **Tesouro Direto via Smart Stream Abort:** A API consome o CSV bruto oficial do Governo Federal (14MB). Para otimizar latência e custos de Edge Computing, foi implementada uma técnica agressiva de "Abort Inteligente de Stream": a API analisa em tempo real os bytes que entram e destrói forçadamente o *socket TCP* assim que atinge a data D-1, processando apenas ~80KB (economia de banda de **99,5%**) e entregando o JSON para o frontend em ~250ms.
- **Normalização Estrita de Tipos:** Conversão nativa na API Edge de padrões regionais de data (DD/MM/YYYY) para ISO 8601 (YYYY-MM-DD) para viabilizar parseamento zero-falha no motor V8 do Chrome na plotagem do simulador (Chart.js), prevenindo regressões de "Invalid Date".
- **Cache Edge (Vercel):** Aplicação de `Cache-Control: s-maxage=3600, stale-while-revalidate=86400` nos handlers para garantir respostas em <10ms para 99% dos usuários.

### 5. Estratégia de Monetização e SEO (AdSense)
- **Thick Content Architecture:** Para combater penalidades de "Conteúdo de baixo valor" do robô do AdSense (típico em Single-Page Apps puramente matemáticas), a arquitetura incorpora textos educacionais ancorados (ex: Metodologia da Simulação, Tabela Regressiva IR, Anatomia dos Títulos). Isso expande a massa textual rica em *keywords financeiras*, elevando a autoridade da página de uma "mera calculadora" para um "Guia Financeiro Interativo" com aprovação orgânica e institucional.

### 6. Gestão Patrimonial e B2B (Bússola Trilha)
- **Diagnóstico Gamificado:** Avaliação interativa da saúde financeira do usuário gerando um *score* termométrico de criticidade e planos de ação.
- **Wealth Management:** Geração de relatórios executivos sob medida para clientes alta-renda (Private Banking), exportados com segurança.

### 7. Living Canvas Engine & UX Mobile Hardening (v89.0)
- **Fundo Cinemático em 2 Fases:** Motor HTML5 Canvas (`#cinematic-bg-canvas`) consumindo 100 frames WebP (8.5 MB total). Fase 1 carrega 12 frames essenciais imediatos (~1 MB) para FCP/LCP zero-impact; Fase 2 carrega 88 frames secundários via `requestIdleCallback`.
- **Otimização de GPU & Bateria:** Renderização exclusiva por variação de frame (`lastRendered`), LERP com threshold de repouso (`0.15`), congelamento via Page Visibility API quando em aba oculta e suporte completo a `prefers-reduced-motion`.
- **Barra Neon Permanente Mobile:** Micro-indicador de progresso (`#nav-scroll-indicator`) em cima do menu de pílulas (`.pill-nav`), sincronizado via scroll em tempo real, com suporte a drag-to-scroll em desktop e auto-centralização (`scrollIntoView`).
- **CDN Immutable Cache:** `Cache-Control: public, max-age=31536000, immutable` para a pasta `/frames/` na Vercel Edge CDN com bypass no Service Worker (v641).

### 8. Hub de Transmissões da Ágora & Dual-Engine Serverless (v94.0)
- **Scraping Resiliente Zero-Cota:** Extração contínua e autônoma da aba `/streams` do YouTube (`ytInitialData`) pela AWS Lambda `market_updater`, indexando Morning Call, Sala do Trade e Fechamento sem consumir cota da API do Google.
- **Persistência DynamoDB com TTL:** Armazenamento centralizado em `trilha-market-data` sob a chave `LIVES_DATA` com expiração de 7 dias e fallback temporal D-3 no API Gateway (`GET /v1/lives`).
- **Arquitetura Dual-Engine:** O front-end (`youtube-service.js`) consome prioritariamente o endpoint serverless da AWS com timeout seguro de 4 segundos e fallback automático transparente para o arquivo estático `youtube_lives.json`.
- **EventBridge no Segundo Exato:** Disparo programado às 08:40 BRT (11:40 UTC) via regra `trilha-market-updater-post-morning`, erradicando a poluição de commits periódicos no repositório Git.

---

## 🏗️ Arquitetura de Fluxo de Dados (v94.0)

```mermaid
graph TD
    A[Fontes Oficiais: Tesouro, B3, Ágora, BCB SGS] -->|Scraper / urllib / PyMuPDF| B(AWS Lambdas - Python 3.11)
    B -->|Persistência Serverless| C[(DynamoDB - trilha-market-data)]
    C -->|API Gateway REST /v1| E[Frontend Glassmorphism SPA]
    E -->|Dual-Engine Fallback| L[youtube_lives.json / hg.json]
    I[AwesomeAPI / Yahoo Finance] -->|Multi-Fonte Redundante| M(Market Global Service)
    M -->|Cotações em Tempo Real| E
    S[Shopee / Hotmart] -->|Auditoria / Tag Guard| G(Shopee / Hotmart Engines)
    G -->|Validado & Rastreado| H[arsenal_products.json]
    H -->|Ticker Dourado| E
    E -->|Bússola Trilha & Relatórios| F[Investidor High-Net-Worth]
```

---

## 🛠️ Stack Tecnológica & Cyber-Defense

- **Frontend:** Vanilla JS (ES6+), CSS3 Nativo, PWA Resiliente (Service Worker v740 / Cache v=740).
- **Backend (API):** AWS API Gateway (`vn08xobog4`) roteando para Lambda Functions (`api_handler`) com CORS e fallback dinâmico resiliente a feriados prolongados (DynamoDB Query Decrescente).
- **Automação (Data Pipelines):** AWS Lambdas (`radar_runner`, `editorial_runner`, `market_updater`, `commodity_scraper`) orquestradas no segundo exato via Amazon EventBridge (Cron).
- **Observabilidade & Alertas:** Amazon CloudWatch monitorando 5 alarmes estritos integrados ao Amazon SNS (`TrilhaDosJurosAlerts`) com push imediato por e-mail ($0/mês).
- **Engenharia de Deploy Nuvem (Serverless Fix):** Sistema de empacotamento em PowerShell forçando compilação `manylinux2014_x86_64` (via PIP). Essa estratégia sênior elimina 100% o risco de *ImportModuleError* ao empacotar dependências pesadas em C/Rust (ex: `pydantic-core`) a partir do Windows, garantindo estabilidade nativa no Amazon Linux da AWS. Além disso, as integrações LLM foram otimizadas de SDKs pesados (`openai`) para requisições nativas ultra-rápidas (`urllib.request`).
- **Cyber-Defense & Compliance:**
    1. **Local:** `Gitleaks v8.30` configurado no pre-commit bloqueando qualquer padrão de credenciais.
    2. **Remoto:** *GitHub Push Protection* + *Secret Scanning* contínuo.
    3. **Edge Functions (SSRF Guard):** Validação estrita de protocolo HTTPS e *Allowlist* de domínios confiáveis em `/api/news`.
    4. **LGPD & Data Privacy:** Desindexação de propostas patrimoniais e eliminação de credenciais estáticas client-side.
    5. **DevSecOps:** Atualização contínua pelo Dependabot com deploy blindado multi-arquitetura na AWS.

---

## 🚀 Ambiente de Produção
Para visualizar a plataforma, acesse: [trilhadosjuros.com.br](https://trilhadosjuros.com.br)

---
*Todos os endpoints sensíveis são roteados via proxy na Vercel e as chaves (API Keys) são injetadas estritamente a nível de servidor via GitHub Secrets / Vercel Environment Variables (Clean-Secret Architecture).*

© 2026 Trilha dos Juros. Desenvolvido e blindado por Eric Macedo.
