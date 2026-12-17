# Updates & Backlog: Trilha dos Juros

## [17/12/2026] v95.4: Reconstrução do Radar de Eventos (Dual-Engine JSON), Hardening de APIs Edge & Higienização de Segurança

**Contexto:** Auditoria técnica sênior identificou queda do Radar de Eventos em produção desde 14/12/2026 devido ao bloqueio simultâneo dos 3 motores legados de scraping HTML do Investing.com (HTTP 403/410) somado ao TTL curto de 24h no DynamoDB. Foram corrigidas ainda vulnerabilidades de segurança em endpoints Edge da Vercel, defasagem de dados macroeconômicos e resquícios do AWS Account ID em arquivos públicos.

**Implementações:**
- **Radar de Eventos v2.0 (`5_AWS_Cloud/lambdas/radar_runner/lambda_function.py`):**
  - Substituição definitiva do scraping HTML por arquitetura **Dual-Engine 100% JSON estruturado**: **Motor 1 (TradingView Economic Calendar API — inclui BR, US, EU, GB, JP, CN)** e **Motor 2 Fallback (Faireconomy / ForexFactory JSON)**.
  - Tradução financeira concisa para PT-BR via DeepSeek (~200 tokens/dia) com fallback gracioso para título original.
  - Aumento do TTL no DynamoDB (`trilha-market-data` / `RADAR_DATA`) de 24h para **7 dias**, garantindo resiliência em fins de semana e feriados prolongados.
- **Hardening de Segurança & APIs Vercel (`3_Front_End/api/*`, `vercel.json`, `editorial-service.js`):**
  - `trigger-editorial.js`: convertido para **fail-closed** (`crypto.timingSafeEqual` + exige `CRON_SECRET`) retornando `410 Gone` para o fluxo legado migrado para AWS EventBridge.
  - `hg.js`: atualização da taxa Selic/CDI de fallback (`14,50%`/`14,00%` → `13,75%`/`13,65%`) com consulta dinâmica ao BCB SGS 432, validação estrita por regex e limite de 15 símbolos por lote.
  - `yahoo.js`: remoção do header CORS inválido `Access-Control-Allow-Credentials: true` junto a `*` e validação estrita de `symbol`.
  - `editorial-service.js`: sanitização XSS (`escapeHtml`) na renderização do calendário econômico e remoção de chamadas client-side ao endpoint descontinuado.
  - `vercel.json`: inclusão de `https://cdn.jsdelivr.net` em `connect-src` no CSP, eliminando erro de source-map no console.
- **Contexto Macro & Governança (`macro_context.json`, GitHub Actions & AWS Docs):**
  - Sincronização de `4_Automacao_IA/macro_context.json` com as decisões de 09/12/2026 (Selic mantida em 13,75% a.a.; Fed em 4,00%–4,25%) e remoção de data congelada de maio/2026.
  - Remoção de todas as ocorrências residuais do AWS Account ID nos cabeçalhos das Lambdas e documentações públicas.
  - Upgrade de Python para `3.12` nos workflows `shopee-automation.yml` e `dividend-automation.yml`, removendo o bump diário desnecessário de cache PWA no workflow de dividendos.
  - Bump global de assets para `v=787` e Service Worker para `trilha-juros-v788`.

## [05/12/2026] v95.3: Blindagem de Navegação do Service Worker (Fix `ERR_FAILED` / Clean URLs) & Hardening de Segurança PWA (ADR-035)

**Contexto:** Ao navegar para páginas internas do portal (`/loja`, `/artigos`, `/sobre`, `/termos`, `/privacidade`) e clicar em "Voltar ao Simulador", o Chrome abortava o carregamento com `ERR_FAILED` (*"a redirected response was used for a request whose redirect mode is not 'follow'"*). A causa raiz era a combinação de links apontando para `index.html`, redirecionamento HTTP 308 do `cleanUrls: true` na Vercel e o pré-cache de `'./index.html'` (resposta com `redirected: true`) dentro do `sw.js`.

**Implementações:**
- **Service Worker Blindado (`3_Front_End/sw.js` — `trilha-juros-v777`):**
  - Remoção de `'./index.html'` do `ASSETS_TO_CACHE`, mantendo apenas a rota canônica `'./'`.
  - Implementação de estratégia **Network-First** para requisições de navegação (`event.request.mode === 'navigate'`), preservando `redirect: 'manual'` para que redirects 308 da Vercel sejam resolvidos nativamente pelo navegador, com fallback offline seguro para `'./'`.
  - Guarda `isCacheableResponse()` bloqueando cache de respostas redirecionadas (`!response.redirected`), não-`200` ou não-`basic`.
  - **Cibersegurança:** validação estrita de mesma origem via `new URL(url).origin === self.location.origin` (prevenindo spoofing por prefixo de domínio) e bypass explícito para `/api/`, `/hq/`, `/cabeca` e feeds JSON dinâmicos com query string.
- **Padronização de URLs Limpas Canônicas (`3_Front_End/*.html`, `noticias/`, `4_Automacao_IA/editorial_engine.py`):**
  - Substituição de `href="index.html"` / `href="../index.html"` por `href="/"` e remoção de extensões `.html` em todos os links internos, inclusive no template gerador de notícias SSG.
  - Alinhamento de `start_url` em `3_Front_End/manifest.json` para `"/?source=pwa"` e registro do SW em `index.html` para `'/sw.js'` com `{ scope: '/' }`.
  - Adição de `rel="noopener noreferrer"` nos links `target="_blank"` atualizados em `loja.html` e `index.html` (proteção contra *reverse tabnabbing*).
- **Governança & Validação:**
  - Formalização na `ADR_035_BLINDAGEM_SERVICE_WORKER_NAVEGACAO_E_CLEAN_URLS.md`, testes unitários do Service Worker, validação Gitleaks (`no leaks found`) e deploy em produção via commit `f9eb9f1`.

## [29/10/2026] v95.2: Refinamento de UX/UI dos Simuladores (Desacoplamento de Saldo a Resgatar), Curva Comparativa a partir de 1 Mês, CSP Whitelist e Resiliência Câmbio/Cripto Multi-Fonte

**Contexto:** O investidor médio frequentemente se confundia com a métrica "Valor Total Líquido", que somava o capital inicial aportado com os rendimentos líquidos acumulados, gerando a impressão de retorno ilusório ou ambiguidade quanto ao lucro real do bolso. Além disso, ao selecionar prazos curtos (1 mês), o gráfico comparativo do Chart.js não desenhava as linhas de projeção por ausência de um segundo ponto no eixo X (iniciava em `i = 1`), e na ponta de cotações, os tickers de Euro e Bitcoin ficavam em estado permanente de "Aguardando..." em produção por bloqueio estrito de Content-Security-Policy (CSP) no navegador e ausência de headers de browser na AWS Lambda `market_updater`.

**Implementações:**
- **Desacoplamento dos KPIs de Resultado (Opção 2 - `3_Front_End/index.html` & `ui-controller.js`):**
  - O antigo card ambíguo foi desdobrado em quatro pilares de transparência executiva:
    1. **Saldo Total a Resgatar:** O montante financeiro bruto total disponível para saque após o desconto do Imposto de Renda.
    2. **Total Investido (Do seu bolso):** A soma do aporte inicial mais os aportes mensais realizados pelo investidor.
    3. **Rendimento Líquido:** O lucro real e limpo que os juros geraram no bolso do investidor (`Saldo Líquido - Total Investido`), acompanhado de tooltip detalhando o valor bruto e a alíquota retida pelo Leão.
    4. **Imposto de Renda Retido:** O valor exato retido na fonte pela Tabela Regressiva da Receita Federal (ou R$ 0,00 para LCI/LCA).
  - Réplica idêntica de arquitetura de cards aplicada ao Simulador do Tesouro Direto.
- **Renderização Gráfica a partir de 1 Mês (`3_Front_End/js/calculator.js`, `treasury-service.js` & `ui-controller.js`):**
  - Inserção do marco zero (`mes: 0`, label `"Início"`) no vetor de histórico antes do loop temporal.
  - Com no mínimo dois pontos no vetor (`[Início, Mês 1]`), o Chart.js passou a renderizar normalmente as curvas comparativas, linhas de projeção e áreas preenchidas com precisão milimétrica desde o primeiro mês de simulação.
  - Rotação dinâmica de labels desativada para prazos curtos (`ticks.minRotation: 0`), garantindo visualização horizontal límpida.
- **Desbloqueio de CSP & Resiliência Câmbio/Cripto (`vercel.json`, `.htaccess`, `ticker.js`, `radar-service.js`):**
  - Inclusão formal de `https://economia.awesomeapi.com.br`, `https://*.awesomeapi.com.br`, `https://api.bcb.gov.br`, `https://olinda.bcb.gov.br` e `https://query1.finance.yahoo.com` na diretiva `connect-src` do Content-Security-Policy no `vercel.json` e `.htaccess`.
  - Implementação de timeout seguro de 4s com failover transparente para os proxies locais `/api/hg` e `/api/yahoo` caso a CDN externa demore ou sofra instabilidade.
- **Nuvem AWS Serverless (`5_AWS_Cloud/lambdas/market_updater/lambda_function.py`):**
  - Injeção de headers `User-Agent` de navegador desktop nas chamadas HTTP para a AwesomeAPI, contornando o bloqueio automatizado anti-bot/Cloudflare que ocorria em chamadas brutas do `requests` em Python.
  - Implementação de dicionário triplo de fallback em tempo real para USD, EUR e BTC caso a API pública esteja indisponível.
  - Deploy em nuvem executado e validado via `build_and_deploy.ps1`.
- **Cache-Busting & PWA:**
  - Bump global unificado dos scripts do sistema para `v=740` no `index.html` e atualização do Service Worker para `trilha-juros-v740` no `sw.js`.

## [13/10/2026] v95.1: Rigor Matemático & Alinhamento Regulatório da Poupança — TR Dinâmica (BCB SGS 226), Regras da Lei 12.703/2012 e Armadilha do Aniversário

**Contexto:** Diagnóstico sênior identificou divergência matemática histórica comum no mercado: a suposição de Taxa Referencial (TR) zerada fixando o rendimento da Poupança em 6,17% a.a. Com a Selic Meta em 13,75% a.a., a TR oficial calculada pelo Banco Central acumulou ~1,71% a.a. nos últimos 12 meses, elevando o rendimento real da Poupança Nova para ~7,98% a.a. Todo o motor de cálculo, simuladores, comparativos do Blog e avisos legais de compliance foram alinhados com rigor absoluto.

**Implementações:**
- **Motor Matemático Dinâmico (`3_Front_End/js/calculator.js`):** Implementada a fórmula oficial da Lei nº 12.703/2012 (`0,5% a.m. + TR` quando Selic > 8,5% a.a., e `70% Selic + TR` quando Selic ≤ 8,5% a.a.). Consulta em tempo real à série SGS 226 do Banco Central do Brasil para apuração da TR acumulada (1,71% a.a.), integrando `tr` e `poupanca` ao `FinMath.getRates()` e evento `ratesLoaded`.
- **Controlador de UI & Simulação (`3_Front_End/js/ui-controller.js`):** Atualizada a explicação dinâmica da regra da poupança com taxa anualizada correta (~7,98% a.a.) e ênfase na regra da data de aniversário de 30 dias.
- **Blog & Duelo Visual Interativo (`3_Front_End/artigos.html`):** Atualização do slider e das barras 2D para valores reais irrefutáveis (Poupança R$ 798 vs CDB 100% CDI Líquido R$ 1.126 para R$ 10.000 em 1 ano, mantendo folga líquida de +R$ 328 no bolso). Desmistificação do Mito 3 com explicação aprofundada sobre a armadilha do aniversário de 30 dias (perda de 100% dos juros em saques no 29º dia) versus liquidez diária real do CDB.
- **Conexão e Vitrine de Artigos (`3_Front_End/artigos.html` & `index.html`):** Card 3 do grid de artigos conectado com precisão cirúrgica ao `artigo-cdi.html`. Rodapé do `index.html` enriquecido com link direto para o blog e declaração de conformidade estrita com a Lei 12.703/2012.
- **Atualização Didática (`3_Front_End/artigo-cdi.html`):** Alinhamento das taxas pós-Copom (Selic 13,75% / CDI 13,65%) e das regras oficiais da poupança e liquidez diária.
- **Pipeline de Auto-Versioning (`4_Automacao_IA/auto_versioning.py`):** Inclusão de todos os arquivos do Blog (`artigos.html` e artigos satélites) na varredura global de versionamento, garantindo bump sincronizado para `v=720` e Service Worker `trilha-juros-v721`.

## [13/10/2026] v95.0: Auditoria Integral Sênior — Governança de Segredos, Compliance LGPD, Resiliência Serverless Multi-Feriados e Hardening Front-End/SSRF

**Contexto:** Realização de auditoria técnica profunda e sênior em 360°, abrangendo políticas de segurança de credenciais, conformidade regulatória com a LGPD (Lei Geral de Proteção de Dados), observabilidade em tempo real de logs de execução (AWS CloudWatch e GitHub Actions), integridade da árvore Git e eliminação de potenciais vetores de SSRF e lentidão no front-end.

**Implementações:**
- **Sanitização de Git Remote & Governança de Segredos:** Remoção do Personal Access Token (PAT) com escopos `repo` e `workflow` que estava exposto em texto puro no `.git/config`. O Git local foi reconvertido para autenticação segura nativa via `Git Credential Manager` do Windows, eliminando qualquer risco de vazamento de credenciais administrativas.
- **Blindagem e Desindexação de Relatórios de Clientes (LGPD Compliance):** Os relatórios confidenciais de propostas patrimoniais de clientes (`investimento-paula-baroni.html` e `investimento-rayssa.html`), contendo nomes de clientes, saldos patrimoniais (R$ 50.000,00) e senhas hardcoded em JavaScript, foram completamente desvinculados do índice do Git (`git rm --cached`) e blindados no `.gitignore`, preservando as cópias físicas locais de trabalho.
- **Proteção contra SSRF na API Edge (`3_Front_End/api/news.js`):** Implementada barreira de segurança estrita exigindo protocolo HTTPS, bloqueando endereços IP privados/loopback e impondo uma *Allowlist* restrita de portais financeiros autorizados (`infomoney.com.br`, `globo.com`, `ebc.com.br`, `estadao.com.br`, `bcb.gov.br`), eliminando vulnerabilidade de Open Proxy / SSRF.
- **Otimização de Performance e Métricas no Front-End (`3_Front_End/index.html`):** Remoção de injeção redundante em duplicidade dos scripts do Google Analytics 4 (`G-PVNT5LSYC8`) e Google AdSense (`ca-pub-9241818899468539`) no `<head>`, acelerando o First Contentful Paint (FCP) e corrigindo contagens distorcidas no GA4.
- **Resiliência Serverless Multi-Feriados na AWS Lambda (`api_handler`):** Substituição do algoritmo de fallback por iteração estática de 3 dias (`MAX_FALLBACK_DAYS = 3`) por uma query decrescente (`ScanIndexForward=False, Limit=1`) no Amazon DynamoDB. A alteração garante que em feriados prolongados (ex: Carnaval, Semana Santa ou feriados na segunda/sexta-feira), os endpoints `/market`, `/commodities`, `/radar` e `/editorial` sempre retornem o último pregão disponível sem disparar warnings ou erros 404 falsos.
- **Higienização de Repositório:** Remoção do arquivo estático fantasma `hg.json` da raiz (datado de Março/2026), centralizando o consumo de dados exclusivamente no pipeline ativo.
- **Cache-Busting Global & PWA:** Execução do `auto_versioning.py` com bump de assets para `v=719` e Service Worker PWA para `trilha-juros-v720`.

## [05/10/2026] v94.2: Auditoria DAST & Hardening de Segurança (A+ / 100)

**Contexto:** Realização de Pentest Contínuo Automatizado (DAST) com o agente de IA e Project Balboa (Sentinel-XDR). O portal passou por uma blindagem de segurança sênior e em 360°, erradicando falhas residuais de cabeçalhos e configurações de proxy. O sistema agora atinge a pontuação máxima de segurança (A+ / 100).

**Implementações:**
- **Defesa em Profundidade no Vercel (`vercel.json`):** Injeção de cabeçalhos globais de segurança estritos (`Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options`, `Permissions-Policy`). Ativação do comportamento moderno `cleanUrls` e remoção da propriedade legada `routes` que bloqueava a injeção.
- **Sincronização de Infraestrutura (`.htaccess`):** As mesmas regras de segurança foram propagadas para os arquivos `.htaccess`, garantindo *defense-in-depth* em ambientes Apache.
- **Proteção contra MitM (`3_Front_End/cabeca-proxy.php`):** Habilitação da validação rigorosa de certificados SSL/TLS da Autoridade Certificadora (`CURLOPT_SSL_VERIFYPEER` = true), mitigando interceptações *Man-in-the-Middle*.
- **Guardião de API (`3_Front_End/api/trigger-editorial.js`):** Implementada barreira de segurança e autenticação baseada em `x-cron-secret` contra disparos indevidos de workflows e abusa da API.
- **Service Worker Cache Bump (`3_Front_End/sw.js`):** Resolução de pendências de conflito e aumento da versão do cache (`v711`) para propagação imediata das novas políticas de segurança.

## [18/09/2026] v94.1: Transparência & Segurança Mobile — Hardening PWA, Desmistificação Xiaomi/Android e Compliance de Permissões

**Contexto:** Diagnóstico e resolução de dúvida levantada por cliente ao instalar o aplicativo via navegador em smartphone Xiaomi (Redmi/Poco com MIUI/HyperOS). O aplicativo proprietário de segurança do fabricante exibiu um alerta de cautela com o cabeçalho genérico *"Podem Haver Riscos"*, gerando apreensão indevida. Uma análise técnica sênior constatou que o próprio antivírus do aparelho atestou `[✓] Verificação de vírus: Aprovado` e que a única "permissão sensível" assinalada era a de *Notificações* (padrão do Android 13+). A plataforma foi aprimorada para oferecer transparência ativa e conformidade exemplar.

**Implementações:**
- **Enriquecimento do Manifesto PWA (`3_Front_End/manifest.json`):** Inclusão de `id` canônico (`/?source=pwa`), `lang: "pt-BR"`, escopo explícito, orientação primária e categorias W3C oficiais (`["finance", "productivity"]`), assegurando que o motor gerador de WebAPK do Google Play Services registre metadados auditáveis.
- **Seção Formal na Política de Privacidade (`3_Front_End/privacidade.html`):** Criação da cláusula *5. Aplicativo Móvel (PWA), Permissões e Segurança de Dispositivos*, atestando a arquitetura em sandbox e a política estrita de *Zero Permissões Invasivas* (sem acesso a câmera, microfone, fotos, arquivos, contatos, localização GPS, SMS ou senhas/contas bancárias), além de explicar tecnicamente os scanners de fabricantes (Xiaomi/Samsung).
- **Selo e Modal Institucional de Segurança (`3_Front_End/index.html`):** Implementação de um botão/selo interativo no rodapé (*"App Seguro & PWA Verificado"*) e um modal em Dark Mode Glassmorphism detalhando o checklist de segurança, ausência de códigos maliciosos e a desmistificação do alerta de rotina dos aparelhos móveis.
- **Service Worker Cache Bump (`3_Front_End/sw.js`):** Atualização do `CACHE_NAME` para `trilha-juros-v693` para propagar instantaneamente o novo manifesto e a interface atualizada para todos os dispositivos.

**Contexto:** Erradicação do anti-pattern de poluição de commits diários no Git via GitHub Actions e superação de atrasos de cron compartilhado. Migração completa do ciclo de coleta, armazenamento e distribuição das Lives da Ágora Investimentos para a nuvem AWS Serverless (Free Tier permanente $0/mês).

**Implementações:**
- **Coleta Resiliente em Nuvem (`5_AWS_Cloud/lambdas/market_updater`):** Incorporada a inspeção pública da aba `/streams` da Ágora (`ytInitialData`) com custo zero de cota da API do Google, capturando com precisão cirúrgica eventos ao vivo, agendados e passados. Persistência centralizada no DynamoDB `trilha-market-data` com chave `LIVES_DATA` e TTL de 7 dias.
- **Exposição REST (`5_AWS_Cloud/lambdas/api_handler` & API Gateway):** Criado o recurso e método `GET /lives` no API Gateway (`vn08xobog4`), integrado à Lambda `api_handler` com fallback temporal D-3 (resiliência contra fins de semana e feriados).
- **Front-End Dual-Engine (`3_Front_End/js/youtube-service.js`):** Implementada estratégia de resiliência multi-camada: busca primária na API Serverless AWS (`/v1/lives`) com timeout seguro (4s) e fallback automático silencioso para o arquivo local estático (`youtube_lives.json`).
- **Pontualidade EventBridge:** Criada a regra `trilha-market-updater-post-morning` disparando no segundo exato às 08:40 BRT (11:40 UTC), logo após o início do Morning Call da Ágora.
- **Governança & Repositório Limpo:** Desativados os agendamentos automáticos de cron no workflow do GitHub Actions (`youtube-lives-automation.yml`), mantendo o repositório Git focado unicamente em código-fonte.
- **Formalização:** Documentada a decisão arquitetural na `ADR_032_MIGRACAO_LIVES_AGORA_AWS_SERVERLESS.md`.

## [16/09/2026] v93.0: Atualização Pós-Copom — Selic 13,75% a.a., CDI 13,65% e Autonomia Monetária 360°

**Contexto:** O Comitê de Política Monetária (Copom) do Banco Central do Brasil reduziu a taxa básica de juros (Selic Meta) para **13,75% a.a.** Diagnóstico de engenharia sênior identificou e removeu uma trava residual de piso (`SELIC_PISO_HISTORICO = 14.00`) no motor frontend (`calculator.js`), além de implementar autonomia contínua na AWS Cloud para sincronização automática com a API SGS série 432 do Banco Central.

**Implementações:**
- **Motor Matemático (`3_Front_End/js/calculator.js`):** Remoção definitiva da trava fixa de piso. Adoção de validação de plausibilidade numérica (`0 < selic < 50`) e sincronização dinâmica com o BCB SGS série 432. Atualização dos defaults pós-Copom para Selic Meta 13,75% e CDI 13,65% (`Math.round((selic - 0.10) * 100) / 100` evitando desvios de ponto flutuante IEEE-754).
- **Letreiro Dinâmico (`3_Front_End/js/ticker.js`):** Atualização dos valores de fallback imediato para Selic 13,75% e CDI 13,65% com tag de tendência `down` (indicando corte de juros). Listener `ratesLoaded` aprimorado para refletir o ciclo de alívio monetário.
- **Bússola Financeira (`3_Front_End/js/bussola.js`):** Substituição de string estática por interpolação dinâmica baseada em `FinMath.getRates().cdi`, garantindo perenidade para futuros ciclos monetários.
- **Ecossistema de Automação & IA (`4_Automacao_IA/macro_context.json` & `update_market_data.py`):** Configurados overrides de 13,75% / 13,65%, status do Copom atualizado e requisição direta ao BCB SGS série 432 implementada no pipeline de cotações locais (`hg.json`).
- **Nuvem AWS Serverless (`5_AWS_Cloud/lambdas/market_updater` & SSM):** Parâmetros SSM Parameter Store `/trilha-dos-juros/selic_override` e `/trilha-dos-juros/cdi_override` atualizados para 13.75 e 13.65. Lambda `market_updater` enriquecida com requisição resiliente ao BCB SGS, empacotada com dependências completas e re-invocada, sincronizando o DynamoDB `trilha-market-data` e o endpoint `/v1/market`.
- **Cache-Busting & PWA:** Execução do `auto_versioning.py` com bump global para `v=690` e Service Worker `trilha-juros-v690`.

## [27/08/2026] v92.0: Observabilidade Sênior (CloudWatch + SNS) & Alertas Autônomos ($0/mês)

**Contexto:** Evolução da maturidade de arquitetura em nuvem para garantir confiabilidade (*Reliability*) no ecossistema AWS Serverless. Implementado sistema de observabilidade e monitoramento contínuo sobre todos os motores lógicos (Lambdas) com notificação push imediata em caso de falha.

**Implementações:**
- **Infraestrutura como Código (IaC):** Criação do script corporativo `setup_alerts.sh` para gerir e provisionar recursos de observabilidade via AWS CLI de forma idempotente e autônoma.
- **Topologia de Alertas (CloudWatch):** Criação de 5 alarmes independentes (`trilha-{lambda}-errors`) monitorando a métrica nativa `Errors` com avaliação estrita (1 erro / 5 min) para os serviços de `commodity_scraper`, `radar_runner`, `market_updater`, `editorial_runner` e `api_handler`.
- **Camada de Mensageria (SNS):** Deploy do Tópico SNS `TrilhaDosJurosAlerts` com subscrição direta validada via e-mail pessoal, garantindo notificação push sem dependência de SMS e mantendo o faturamento congelado em $0.00 (Tier Gratuito AWS).

## [21/08/2026] v91.1: Blindagem de Formatação Cambial/Monetária IA, Sincronização AWS SSM e Erradicação de Hardcodes da Selic (14,00% a.a.)

**Contexto:** Correção de anomalia de exibição editorial na produção em que a IA DeepSeek truncava casas decimais do câmbio (gerando `"R$ 5,1"`) e citava taxas defasadas (`14,25% a.a.`). Diagnóstico sênior 360° identificou a causa raiz nos parâmetros defasados do AWS SSM Parameter Store (`/trilha-dos-juros/selic_override` e `/trilha-dos-juros/cdi_override` em `14.25` desde 29/06/2026), que alimentavam o DynamoDB via Lambda `market_updater`, além de resquícios de hardcodes no front-end.

**Implementações:**
- **Blindagem de Injeção no Prompt (`editorial_engine.py` e AWS Lambda `editorial_runner`):** Implementada máscara monetária inflexível (`f"{val:.2f}".replace('.', ',')`) para pre-formatação em padrão PT-BR antes da injeção no prompt, eliminando alucinações e truncamentos como `"R$ 5,1"`. Inclusão de regra mandatória anti-alucinação de taxa monetária (Truth Enforcement).
- **Governança AWS SSM Parameter Store:** Atualização dos parâmetros `/trilha-dos-juros/selic_override` e `/trilha-dos-juros/cdi_override` na conta AWS para `14.00`.
- **Deploy e Invocação das Lambdas Nuvem:** Atualização dos pacotes via `build_and_deploy.ps1` (`editorial_runner`, `market_updater`, `api_handler`) e regeneração dos feeds do dia no DynamoDB `trilha-editorial-feed` e `trilha-market-data`.
- **Limpeza de Hardcodes Front-End:** Correção de valores estáticos em `3_Front_End/js/bussola.js` e `3_Front_End/youtube_videos.json`.
- **Fix de Encoding de Terminal Windows:** Remoção de caracteres unicode (`✓`) em prints de log no `editorial_engine.py`, eliminando falhas de `charmap codec`.
- **Cache-Busting Global (PWA):** Execução do `auto_versioning.py` com bump para `v=663` e `sw.js` (`trilha-juros-v663`).

## [20/08/2026] v91.0: Arquitetura de Mercado Multi-Fonte Custo Zero ($0/mês — Substituição Definitiva da HG Brasil)

**Contexto:** Eliminação completa da assinatura mensal de R$ 25,00/mês (economia anual de R$ 300,00) da HG Brasil, migrando o ecossistema de cotações para uma arquitetura multi-fonte gratuita e resiliente (AwesomeAPI + Yahoo Finance REST + Banco Central SGS), preservando 100% dos dados, schemas e o progresso dos usuários na Jornada dos Depósitos.

**Implementações:**
- **`4_Automacao_IA/update_market_data.py` (Motor de Dados Custo Zero):** Reescrita total integrando AwesomeAPI (Moedas e Bitcoin em tempo real), Yahoo Finance (`^BVSP`, `^GSPC`, `^IXIC`, `^DJI`, `^N225`, `PETR4`, `VALE3`, `ITUB4`, `MXRF11`, `HGLG11`, `XPML11`, `BTLG11`, `KNCR11` em paralelo) e taxas oficiais do Banco Central com overrides do `macro_context.json`.
- **`3_Front_End/api/hg.js` (Serverless Edge Proxy Universal):** Adaptado para rotear buscas dinâmicas de qualquer ticker da B3 via Yahoo Finance/Brapi sem requisição de API keys pagas.
- **`5_AWS_Cloud/lambdas/market_updater` (Lambda Nuvem):** Sincronizada para persistência direta no DynamoDB `trilha-market-data` sob a mesma lógica gratuita.
- **Cache-Busting & PWA:** Bump global para `v=647` e `sw.js` (`trilha-juros-v647`) com preservação total de `@trilha_juros_jornada_v2` no `localStorage`.

## [07/08/2026] v90.0: Atualização de Taxas COPOM — Selic 14,00% a.a.

**Contexto:** O Comitê de Política Monetária (COPOM) do Banco Central do Brasil reduziu a taxa Selic de 14,25% para **14,00% a.a.** A atualização foi propagada em todas as camadas do sistema para garantir que nenhum usuário — incluindo aqueles com ciclos de Depósitos já iniciados — fosse impactado com dados incorretos.

**Arquivos Alterados:**
- **`js/calculator.js` (Motor Matemático):** Atualização das constantes `SELIC_PISO_HISTORICO` (14,25% → **14,00%**), `SELIC_ANUAL_DEFAULT` (14,25% → **14,00%**) e `CDI_ANUAL_DEFAULT` (14,15% → **13,90%**, seguindo convenção de mercado CDI = Selic - 0,10%). O `Math.max(SELIC_PISO_HISTORICO, selicBCB)` na linha 58 agora permite que a API do BCB reflita a taxa real corretamente.
- **`js/ticker.js` (Letreiro de Mercado):** Atualização dos valores de fallback visual de `"14.25%" / "14.15%"` para `"14,00%" / "13,90%"`, garantindo exibição correta mesmo nos milissegundos antes da API carregar.
- **`4_Automacao_IA/macro_context.json` (Protocolo ADR-028):** Overrides `selic_override` e `cdi_override` atualizados de 14,25 para **14,00**, sincronizando o pipeline de geração do `hg.json`.
- **`3_Front_End/hg.json` (Verdade Monetária):** Regenerado via `update_market_data.py` com Selic/CDI de 14,00%, 8 FIIs sincronizados e Dólar em R$ 5,09.

**Nota de Segurança — Aba de Depósitos:** A auditoria confirmou que a gamificação (`gamification.js`) consome as taxas via `FinMath.getRates()` em tempo real, sem valores hardcoded próprios. O estado das jornadas ativas dos usuários (salvo em `localStorage`) **não foi afetado**.

## [03/08/2026] v89.1: Branded Logo Integration, Contact CTA Standardization & Mobile Modal Responsiveness

- **Branded Logo Header:** Substituição do ícone genérico Phosphor no cabeçalho `<h1 class="logo">` pela imagem oficial da marca `assets/logo_trilha.png`.
- **Sincronização PWA & Favicon:** Atualização do manifesto PWA (`manifest.json`) e sobreposição de `assets/favicon.png` com a marca oficial `logo_trilha.png`, assegurando consistência em instaladores WebAPK (Android), Safari (iOS) e favicons de navegadores.
- **Padronização CTA Contato:** Simplificação do rótulo do botão de conversão no menu superior de `"Fale com Assessor"` para **`Contato`** em desktop e mobile.
- **Fix de Overflow Responsivo no Modal de E-mail (v642):** Ajuste fino no CSS do `.contact-email-box` e `.contact-email-box span` com tipografia responsiva `clamp(0.75rem, 3.4vw, 1.05rem)`, `word-break: break-all`, `overflow-wrap: anywhere` e `min-width: 0`, eliminando o transbordamento do e-mail em telas de smartphona (~400px).

## [03/08/2026] v89.0: Living Background Canvas, Mobile Navigation UX & Vercel CDN Hardening
- **Living Background Canvas Engine (v641):** Implementação de fundo dinâmico interativo em HTML5 Canvas (`#cinematic-bg-canvas`) consumindo sequência de 100 frames WebP otimizados (8.5 MB total).
- **Carregamento em 2 Fases (Performance & FCP):** Fase 1 carrega 12 frames essenciais de imediato (~1 MB) para FCP/LCP instantâneo. Fase 2 carrega os 88 frames secundários via `requestIdleCallback` para consumo zero de recursos durante a renderização inicial.
- **Otimização de GPU & Bateria:** Renderização seletiva (`lastRendered` frame check), interpolação LERP com threshold de repsouso (`0.15`), congelamento rAF via Page Visibility API quando em aba oculta e suporte completo a `prefers-reduced-motion`.
- **Navegação Mobile Otimizada:** Criação do indicador de progresso neon permanente (`#nav-scroll-indicator`) no menu de pílulas (`.pill-nav`), sincronizado via escuta de evento `scroll` em tempo real. Adicionada capacidade de drag-to-scroll para mouse em desktop e auto-centralização (`scrollIntoView`) da aba ativa no toque mobile.
- **Hardening Vercel CDN & Service Worker (v641):** Ajuste estrito nos padrões de `source` do `vercel.json` (`:path*`) para injeção de `Cache-Control: public, max-age=31536000, immutable` na CDN Vercel Edge para a pasta `/frames/`. Configuração de regra de bypass de frames e vídeos no Service Worker (`sw.js` v641) mantendo o PWA shell ultraleve (~50 KB).

## [10/07/2026] Fix Crítico: API do Tesouro & Service Worker
- **Fix Ordenação CSV Tesouro (`api/tesouro.js`):** Removido o algoritmo de *Smart Stream Abort* (limite de 1200 linhas). O Tesouro Nacional inverteu a ordenação interna do CSV (inserindo as datas de 2005 nas primeiras linhas). A API agora processa o arquivo de 14MB de ponta a ponta em memória para extrair garantidamente a data mais recente, tornando a arquitetura *Self-Healing* a qualquer reordenação futura.
- **Cache Invalidation (`sw.js`):** Bump na versão do Service Worker (`CACHE_NAME = 'trilha-juros-v578'`) para invalidar ativamente a estratégia agressiva de *Stale-While-Revalidate* nos navegadores dos usuários e forçar a injeção instantânea das taxas corrigidas.

## [09/07/2026] Infraestrutura Sênior & Correções de Deploy
- **Deploy Automático Sênior (`deploy.ps1`):** Criado script em PowerShell para realizar fetch, merge seguro (sem risco de sobrescrita local via rebase) e verificação de staging, garantindo deploys para a Vercel 100% seguros e sem corrupção de encoding UTF-8.
- **Vercel Config (`vercel.json`):** Adicionado arquivo de configuração nativo da Vercel para roteamento correto da pasta `/api` e assets estáticos.
- **API Yahoo (Correção ES Module):** O arquivo `api/yahoo.js` foi padronizado de `export default` para `module.exports` (CommonJS), alinhando com a sintaxe exigida pelo ambiente Node.js Serverless da Vercel para evitar SyntaxErrors.
- **Navbar Responsiva (Single Line):** Refatoração no CSS (`style.css` v616) para garantir que todos os 10 botões do cabeçalho cabem perfeitamente em uma única linha no desktop, sem barra de rolagem e sem quebrar elementos, ajustando dinamicamente `font-size` e `padding`.

## [08/07/2026] Planejamento: Reversão de Rejeição do AdSense (Thin Content)

**Contexto:**
O Google AdSense rejeitou a monetização do site com a flag "Conteúdo de baixo valor" (Thin Content). A próxima revisão pode ser solicitada a partir de 15 de julho de 2026.

**Diagnóstico:**
O AdSense penaliza single-page apps, ferramentas e calculadoras que não possuem texto contextual em volta. Como as páginas "Sobre Nós", "Política de Privacidade" e "FAQ" já existem no site, o problema está concentrado na ausência de texto explicativo denso (Thick Content) na própria ferramenta/aba do Tesouro.

**Ação Necessária (Engorda de Conteúdo para AdSense):**
Adicionar uma seção de "Texto Educacional Ancorado" abaixo do simulador na aba Tesouro, contendo entre 400 e 600 palavras ricas em keywords financeiras.

**Estrutura Proposta para Implementação:**

1. **Metodologia da Simulação:**
   - Explicar matematicamente como a conta é feita.
   - Citar a dedução da taxa B3 (0,20% a.a.) e a isenção para Selic até R$ 10.000.
   - Detalhar a tabela regressiva do Imposto de Renda (22,5% a 15%).

2. **Anatomia dos Títulos (Guia Rápido):**
   - *Tesouro Selic:* Liquidez, reserva de emergência e baixa volatilidade.
   - *Tesouro IPCA+:* Proteção contra a inflação, foco em longo prazo e aposentadoria.
   - *Tesouro Prefixado:* Fixação de rentabilidade antes da queda de juros (riscos e oportunidades).

3. **Aviso Legal e Fontes (Disclaimer):**
   - Texto afirmando que os dados são capturados diariamente da API oficial do Tesouro Transparente.
   - Reforçar o caráter educativo da ferramenta (não é recomendação direta de investimento).

*Meta: Implementar esta estrutura antes do dia 15/07 para submeter a uma nova avaliação do Google AdSense.*
