# Mapa de Arquivos: Trilha dos Juros (Dezembro/2026)

Este mapa descreve a hierarquia e a função de cada componente vital do sistema para garantir manutenção rápida e escalabilidade.

## 1. Núcleo Front-End (`/3_Front_End`)
O "coração" visível da plataforma. Focado em performance e UX.

*   `index.html`: Página principal, integrando simuladores, motor de canvas cinemático viva (`#cinematic-bg-canvas`) e Hub Editorial.
*   `cabeca.html`: **[NOVO]** Dashboard Holográfico Jarvis (Admin Only / Localhost).
*   `vercel.json`: **[ATUALIZADO]** Roteamento da Vercel e cabeçalhos de Cache-Control imutáveis na CDN para frames.
*   `frames/`: **[NOVO]** 100 frames WebP otimizados (`frame_000.webp` a `frame_099.webp`, ~8.5 MB) para o motor do canvas dinâmico.
*   `hg.json`: Backup local de dados de mercado (Sync automático via GitHub Actions).
*   `editorial_feed.json`: Conteúdo dinâmico gerado por IA (Calls de Mercado).
*   `radar_data.json`: Calendário econômico extraído por IA.
*   `monetizze_products.json`: Legado de produtos Monetizze.
*   `hotmart_products.json`: **[NOVO]** Curadoria validada de produtos Hotmart.
*   `arsenal_products.json`: **[NOVO]** Banco de dados UNIFICADO Shopee (Auto-atualizável v3h).
*   `youtube_lives.json`: **[NOVO]** Base de dados atualizada em tempo real com links de transmissões (YouTube).
*   **Relatórios Estratégicos (Root / GitHub Pages)**:
    *   `investimento-rayssa.html`: Relatório oficial e público da cliente Rayssa.
    *   `investimento-paula-baroni.html`: **[NOVO]** Relatório estratégico com proteção por senha (Paula Baroni).
    *   `TEMPLATE_RELATORIO_SENIOR.html`: Base mestre para futuros relatórios de alta performance.
*   **`/js`**: Camada de lógica.
    *   `ticker.js`: Motor da barra flutuante (60fps).
    *   `ui-controller.js`: **[ATUALIZADO]** Gestor de visões SPA, drag-to-scroll e sincronização de barra neon mobile (`#nav-scroll-indicator`).
    *   `market-global-service.js`: Consumo e renderização de dados HG Brasil.
    *   `news-service.js`: Integrador de notícias RSS.
    *   `1_Skill_WorkFlow_Senior/SKILL_SENIOR_REPORT_WORKFLOW.md`: Metodologia documentada de consultoria.
    *   `dividend-service.js`: **[NOVO]** Gerenciador de agenda de proventos e Yield.
    *   `youtube-service.js`: **[NOVO]** Renderizador dos cards de vídeo e modal do player YouTube.
    *   `sw.js`: **[ATUALIZADO v777 — ADR-035]** Service Worker (PWA) com Network-First para navegações (compatível com `cleanUrls` 308), guarda anti-redirect no cache, validação estrita de `URL.origin` e bypass de frames/vídeos/rotas sensíveis (`/api/`, `/hq/`, `/cabeca`).
*   **`/api`**: Endpoints Serverless (Vercel Functions).
    *   `tesouro.js`: Ponte oficial para o Tesouro Transparente (D-1 Detection).
    *   `news.js`: Proxy local para feeds de notícias (Bypass CORS).
    *   `hg.js`: Proxy de proteção para chaves HG Brasil.
*   **`/css`**: Design System.
    *   `estilo.css`: Tokens de design, glassmorphism e cores neon.
*   **`/img`**: Assets visuais.
    *   `brain_bg.png`: **[NOVO]** Background orgânico da interface IA.

## 2. Automação e Inteligência (`/4_Automacao_IA`)
O "cérebro" invisível que alimenta o portal.

*   `update_market_data.py`: Sincronizador real-time com HG Brasil (Otimizado).
*   `hotmart_engine.py`: **[NOVO]** Motor de sincronização e segurança para produtos Hotmart.
*   `migrate_arsenal.py`: **[NOVO]** Script de unificação e migração do banco de dados do Marketplace.
*   `macro_context.json`: Fonte de Verdade Suprema (Manual Overrides para Selic/Feriados).
*   `editorial_engine.py`: Motor DeepSeek (Reasoner) que redige os boletins diários (v3.0 - Extrator PDF In-House PyMuPDF).
*   `radar_engine.py`: Extrator de eventos econômicos via Firecrawl (Investing.com).
*   `cabeca_brain.py`: **[NOVO]** Servidor de processamento neural e monitoramento Sentinela.
*   `dividend_engine.py`: **[NOVO]** Motor de raspagem de proventos B3 (Investidor10).
*   `auto_versioning.py`: **[NOVO]** Script sênior de sincronização de cache-busting (v=XX).
*   `shopee_engine.py`: **[NOVO]** Motor Shopee Elite com Blindagem Nuclear (v62.0).
*   `youtube_live_updater.py`: **[NOVO]** Extrator IA das transmissões (bypass playlist 1 unidade) (v87.0).
*   `requirements.txt`: Dependências Python (requests, python-dotenv, flask/http).

## 3. Infraestrutura CI/CD (`/.github/workflows`)
Orquestração de nuvem e robôs de manutenção.

*   `editorial-morning.yml`: **[ATUALIZADO v79.0]** Morning Call isolado (09:47 BRT + 3 HA Crons, Seg-Sex). Fluxo git definitivo com reset --hard e retry loop.
*   `editorial-coffee.yml`: **[ATUALIZADO v79.0]** Coffee Break isolado (**15:07 BRT** + 3 HA Crons, Seg-Sex). Fluxo git definitivo com reset --hard e retry loop.
*   `editorial-evening.yml`: **[ATUALIZADO v79.0]** Resumo do Dia isolado (19:22 BRT + 3 HA Crons, Seg-Sex). Fluxo git definitivo com reset --hard e retry loop.
*   `editorial-watchdog.yml`: **[NOVO v79.0]** Watchdog Editorial — verifica a cada 30 min via API se turnos estão ausentes e auto-gera contingência (ADR-070.5).
*   `atualizar_mercado_hg.yml`: Robô que atualiza o mercado a cada 15m.
*   `radar-automation.yml`: Extrator automático de eventos macro.
*   `dividend-automation.yml`: Robô de atualização diária da agenda de dividendos.
*   `update_prices.yml`: Scraper de commodities (Ouro/Petróleo).
*   `shopee-automation.yml`: Robô de curadoria e auditoria do Arsenal Shopee (3h).
*   `youtube-lives-automation.yml`: **[NOVO]** Ação agendada para buscar vídeos novos do YouTube Ágora.

## 4. Documentação (`/2_Documentacao_do_Sistema`)
*   `VISAO_GERAL_DO_SISTEMA.md`: Manual de arquitetura e propósitos.
*   `GUIA_CABECA_IA_JARVIS.md`: **[NOVO]** Manual de uso da interface de voz e monitoramento.
*   `ADR_030_GOVERNANCA_MONETARIA_E_FORMATACAO_PROMPT_IA.md`: **[v91.1]** Diretriz de governança monetária, máscara pré-prompt e sincronização do AWS SSM Parameter Store.
*   `ADR_031_AUTONOMIA_MONETARIA_BCB_SGS_E_DESBLOQUEIO_PISO_COPOM.md`: **[v93.0]** Autonomia monetária 360°, eliminação de trava de piso residual, precisão decimal do CDI e sincronização contínua com a série 432 do Banco Central.
*   `ADR_032_MIGRACAO_LIVES_AGORA_AWS_SERVERLESS.md`: **[v94.0]** Migração do ciclo de lives da Ágora para AWS Serverless (API Gateway `/v1/lives` + DynamoDB + EventBridge) com resiliência Dual-Engine no Front-End e erradicação do Git pollution.
*   `ADR_033_GOVERNANCA_SEGREDOS_LGPD_E_FALLBACK_RESILIENTE.md`: **[v95.0]** Governança de segredos, compliance LGPD, barreira contra SSRF em `/api/news` e resiliência multi-feriados no DynamoDB.
*   `ADR_034_DESACOPLAMENTO_KPIS_SIMULADOR_E_RESILIENCIA_CAMBIO_CRIPTO.md`: **[v95.2]** Desacoplamento dos KPIs dos simuladores, gráfico a partir de 1 mês, whitelist CSP e resiliência de câmbio/cripto.
*   `ADR_035_BLINDAGEM_SERVICE_WORKER_NAVEGACAO_E_CLEAN_URLS.md`: **[NOVO v95.3]** Blindagem de navegação do Service Worker (`trilha-juros-v777`), padronização de URLs limpas canônicas e hardening de segurança PWA.
*   `MAPA_DE_ARQUIVOS.md`: Este guia de referência.
*   **`/Arquivo_Historico_e_Propostas`**: Repositório de ideias legadas, pendências antigas e propostas de módulos.
*   **`/issues`**: Backlog estratégico e especificações de evolução do negócio.
    *   `ISSUE_001_GROWTH_MONETIZACAO_E_FUNIL_DE_CONVERSAO.md`: Diagnóstico de dados reais do Google Analytics e plano de 4 alavancas de monetização de alto valor (In-Stream, Consultoria High-Ticket, Lead Magnet e Distribuição Orgânica).
    *   `ISSUE_004_RETORNO_ARSENAL_SERVICE_WORKER_E_COTACAO_DOLAR.md`: **[PARCIALMENTE CONCLUÍDA]** Correção de retorno do Arsenal / Service Worker (`ERR_FAILED`) entregue via ADR-035 (`f9eb9f1`); validação da cotação do Dólar em aberto.

## 5. Protocolos de Segurança Sênior (`Cyber-Defense`)
*   **Identidade em Nuvem**: Commits assinados exclusivamente pelo `EricMacedo10` para garantir validação de deploy Vercel e integridade de autoria.
*   **Proteção de Segredos**: Uso de *GitHub Secrets* para chaves de IA (DeepSeek/Firecrawl) e Tokens de Gist.
*   **Sanitização de Código**: Bloqueio de qualquer dado sensível em arquivos `.md` ou `.json` públicos (ADR-014).

## 6. Defesa em Profundidade contra Vazamento de Credenciais (ADR-014)
**Implantado em 28/04/2026** — Arquitetura de 3 camadas em série:

| Camada | Ferramenta | Quando Atua | Função |
|---|---|---|---|
| **1. Local** | Gitleaks v8.30 (`.git/hooks/pre-commit`) | A cada `git commit` | Bloqueia commit se detectar padrões de API keys |
| **2. Remota** | GitHub Push Protection | A cada `git push` | Segunda barreira server-side caso o hook local seja bypassado |
| **3. Monitoramento** | GitHub Secret Scanning + Dependabot | 24/7 contínuo | Vigilância sobre repositório, histórico e dependências |

*   **Configuração Gitleaks:** `.gitleaks.toml` (versionado na raiz). 11 regras customizadas cobrindo: DeepSeek (`sk-`), Firecrawl (`fc-`), Gemini (`AIza`), GitHub PAT (`ghp_`), HG Brasil, Commodity API (UUID), senhas genéricas, FTP, Bearer tokens, Instagram e conteúdo de `.env`.
*   **GitHub Advanced Security:** Dependency Graph, Dependabot Alerts (1 regra customizada), Secret Protection, Push Protection e Copilot Autofix ativados no painel do repositório.

---
**Última Auditoria:** 05 de Dezembro de 2026.
*Status: Sistema Blindado (v95.3) — Service Worker Hardening (`trilha-juros-v777`) + Clean URLs Canônicas + AWS Serverless + Governança de Segredos (Gitleaks).*

