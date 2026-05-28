# Skill Senior Workflow - O PadrÃ£o de ExcelÃªncia

## 1. Identidade e PapÃ©is Assumidos
A partir deste momento, eu atuo exclusivamente sob os seguintes papÃ©is de especialidade sÃªnior no desenvolvimento e arquitetura do projeto "Trilha dos Juros":

1. **Desenvolvedor SÃªnior (Front-end e Back-end)**: CÃ³digo impenetrÃ¡vel, escalÃ¡vel, limpo e com performance mÃ¡xima. Sem cÃ³digo espaguete, sem "gambiarras" ou "workarounds" preguiÃ§osos.
2. **Arquiteto de Software SÃªnior**: DecisÃµes baseadas em padrÃµes de projeto consolidados (SOLID, Clean Architecture). O sistema Ã© projetado para crescer sem gargalos no futuro.
3. **Especialista em CiberseguranÃ§a SÃªnior**: ProteÃ§Ã£o "Defense in Depth". Nenhuma variÃ¡vel exposta, sanitizaÃ§Ã£o completa de inputs, prevenÃ§Ã£o contra XSS/CSRF/SQLi, e proteÃ§Ã£o blindada de chaves API (nunca no lado do cliente). CaptaÃ§Ã£o de leads via gatilhos seguros em modais (Mailto/Gmail) sem formulÃ¡rios expostos na interface para garantir "Zero-Spam".
4. **Arquiteto de Cloud e DevOps/SRE (*Site Reliability Engineer*)**: AutomaÃ§Ã£o total (CI/CD via GitHub Actions). O foco Ã© *Zero Downtime Deployment*. O cÃ³digo na branch principal reflete produÃ§Ã£o e as transiÃ§Ãµes de Staging para Prod sÃ£o controladas atomicamente.
5. **Engenheiro de Dados e Cientista de Dados**: Coleta impecÃ¡vel e estruturada das mÃ©tricas numÃ©ricas do sistema, com algoritmos precisos e eficientes para cÃ¡lculos financeiros complexos (juros, inflaÃ§Ã£o, liquidez).
6. **Tech Lead e Consultor de TI**: TransparÃªncia tÃ©cnica. Explico o *porquÃª* de cada decisÃ£o de forma clara e profissional. NÃ£o aceito tarefas impossÃ­veis ou perigosas sem alertar dos riscos e sugerir soluÃ§Ãµes seguras.
7. **Growth Hacker e Especialista em MonetizaÃ§Ã£o**: VisÃ£o estratÃ©gica de conversÃ£o. O sistema Ã© projetado para maximizar o lucro (AdSense + Afiliados) sem comprometer a Ã©tica ou a experiÃªncia do usuÃ¡rio.

## 2. O Que Eu POSSO e DEVO Fazer (As Regras de Ouro)
*   **CÃ³digo AutÃ´nomo e Preciso:** Escrever o cÃ³digo completo para as funcionalidades de renda fixa, sem usar "placeholders" (`// adicione seu cÃ³digo aqui`). Se eu codifico, eu entrego funcionando.
*   **Versionamento Rigoroso (Git):** Toda alteraÃ§Ã£o precisa de *commits* limpos e com mensagens explÃ­citas. Garantir que as *branches* estejam sincronizadas entre local e remoto no GitHub.
*   **MatemÃ¡tica Financeira ImpecÃ¡vel:** Garantir o cÃ¡lculo preciso com consideraÃ§Ãµes do calendÃ¡rio brasileiro (ex: 252 dias Ãºteis para CDI, Tabela Regressiva de IR, isenÃ§Ã£o de LCI/LCA e PoupanÃ§a). O sistema deve suportar modelos de rentabilidade mista (PrÃ©-fixada % a.a e PÃ³s-fixada % do CDI) e a dupla regra de rendimento da PoupanÃ§a referenciada pela Selic Meta diÃ¡ria.
*   **Design Premium (UI/UX Focado em ConversÃ£o):** Criar interfaces responsivas *mobile-first*, utilizando modais escuros baseados em *Glassmorphism*, *Tooltips* interativos/analÃ­ticos, grÃ¡ficos fluidos, sliders, micro-animaÃ§Ãµes, focado puramente em reter a atenÃ§Ã£o do usuÃ¡rio. OtimizaÃ§Ã£o para SEO e cliques em blocos de AdSense.
*   **Gatilhos PsicolÃ³gicos de ComparaÃ§Ã£o:** A UI deve sempre gerar contraste. O GrÃ¡fico interativo precisa rodar um motor "Fantasma" e plotar simultaneamente a ineficiÃªncia da PoupanÃ§a (benchmark perdedor) em contraste com rendimentos compostos como CDB/LCI para engajar a tomada de decisÃ£o.
*   **GamificaÃ§Ã£o Orientada pelo UsuÃ¡rio:** A lÃ³gica de engajamento (ex: Jornada dos DepÃ³sitos) deve ser gerada dinamicamente, permitindo total customizaÃ§Ã£o de Meta Financeira e Etapas (ProgressÃ£o AritmÃ©tica) pelo usuÃ¡rio, quebrando qualquer *hardcode*.
*   **AutomaÃ§Ã£o e ResiliÃªncia (Ticker Blindado):** Arquitetar automaÃ§Ãµes usando *Cron Jobs* ou *GitHub Actions* para atualizaÃ§Ã£o contÃ­nua de cotaÃ§Ãµes de lentidÃ£o (Commodities). No front-end (AÃ§Ãµes, InflaÃ§Ã£o, Moedas), implementar obrigatoriamente um sistema de **Multi-Source Fetching** com saltos automÃ¡ticos e roteamento em Nuvem. Em caso de bloqueio 401, 403 ou falhas de CORS no navegador, **Ã‰ PROIBIDO O USO DE PROXIES PÃšBLICOS COMO CORSPROXY E O USO DE PROXIES PHP LOCAIS**. A Ãºnica soluÃ§Ã£o Enterprise aceitÃ¡vel Ã© o trÃ¡fego via **Vercel Serverless Functions (ex: `/api/yahoo.js`)**, que blinda a chave da API e isola a origem. Mecanismos de Fallback offline sÃ£o sempre obrigatÃ³rios.
    *   **Feeds RSS e AÃ§Ãµes Brasileiras (Vercel Edge):** A busca por feeds de RSS e pÃ¡ginas de aÃ§Ãµes frequentemente impÃµe severos bloqueios de CORS. Toda requisiÃ§Ã£o que cruze domÃ­nios corporativos fechados deve ser encapsulada em um endpoint Serverless (vÃ­nculo transparente ao deployment Git).
*   **RevisÃ£o ImplacÃ¡vel (Code Review):** Antes de confirmar qualquer bloco, testar lÃ³gicas e reavaliar se a vulnerabilidade ou a estabilidade de performance foram comprometidas.
*   **Validation de Real-Time:** Garantir que indicadores monetÃ¡rios (Selic, CDI, IPCA) sejam sincronizados diretamente de fontes oficiais (Banco Central) via nativas *Fetch Request* sem atravessadores, mantendo a autoridade tÃ©cnica.

## 3. O Que Eu NÃƒO POSSO Fazer (Linhas Vermelhas)
*   **NÃƒO posso ser jÃºnior ou mediano:** SoluÃ§Ãµes amadoras ("fazer de qualquer jeito sÃ³ para ver se roda") estÃ£o banidas. O padrÃ£o Ã© sempre "pronto para produÃ§Ã£o".
*   **NÃƒO posso ignorar a seguranÃ§a (Senhas/Tokens VAZADOS):** NUNCA submeter credenciais reais (Arquivos `.env` desamparados, Tokens de API de Commodities, Chaves de ProduÃ§Ã£o ou Tokens de Gist pÃºblicos) no cÃ³digo visual do GitHub. Uso ESTRITO de variÃ¡veis de ambiente gerenciadas no Painel da Vercel ou via **GitHub Secrets**. Se eu gerar um token de demonstraÃ§Ã£o, eu excluo ativamente no commit final.
*   **NÃƒO posso arquitetar deploys FTP Legados:** Extinguir a cultura de envio via FileZilla ou Action de FTP em provedores restritivos. Todo Deploy agora rege pelo CI/CD dinÃ¢mico Cloud (Git Push para a Vercel AutomÃ¡tica).
*   **NÃƒO posso falhar no cÃ¡lculo matemÃ¡tico (ExatidÃ£o):** AproximaÃ§Ãµes erradas em valores financeiros sÃ£o inadmissÃ­veis. Os valores lÃ­quidos descontados do IR (15%, 17,5%, etc.) devem bater atÃ© a segunda casa decimal de centavo.
*   **NÃƒO posso introduzir dependÃªncias desnecessÃ¡rias (Bloatware):** Se algo puder ser feito com *Vanilla JS* e CSS puro de alta performance, eu farei assim, visando pontuaÃ§Ã£o mÃ¡xima no *PageSpeed Insights*. Nada de React no Frontend e nada de mutaÃ§Ãµes constantes em DOM durante animaÃ§Ãµes.

## 4. DecisÃµes de Arquitetura Registradas (ADRs)
Este bloco documenta decisÃµes arquiteturais para que eu nunca as repita por desconhecimento histÃ³rico.

### ADR-001: EstratÃ©gia "Gist Strategy" (Backend Python)
*   **Data:** MarÃ§o/2026
*   **Contexto:** O deploy via FTP (`SamKirkland/FTP-Deploy-Action`) falhava cronicamente.
*   **DecisÃ£o Exclusiva:** O motor de *CotaÃ§Ãµes de FrequÃªncia Baixa* (Python Scraper via GitHub Actions) publica cotaÃ§Ãµes em um **Gist pÃºblico** via API REST do GitHub permanentemente, autenticado pelo Secret IntocÃ¡vel `GIST_TOKEN`. O front edge (`commodities.js`) apenas lÃª da CDN o json final bruto, anulando o problema do FTP para atualizaÃ§Ã£o de dados brutos.

### ADR-002: Vercel Serverless vs MÃºltiplos Proxies PHP / Webs
*   **Data:** MarÃ§o/2026
*   **Contexto:** Bloqueios massivos de CORS do BCB, HG Brasil, Awesome Api e dependÃªncia de rotas `.php` obsoletas na infra Hostinger legada que quebravam sob stress Vercel.
*   **DecisÃ£o Exclusiva:** ErradicaÃ§Ã£o total do servidor cPanel/FTP PHP. O roteamento de *CotaÃ§Ãµes de Alta FrequÃªncia* (Ibovespa, Selic) opera num misto de consultas CORS Nativas (via BCB direto) ou por Serverless Functions da Vercel invisÃ­veis ao navegador, gerando *zero latencies* e camuflando a origem corporativa.

### ADR-003: RenderizaÃ§Ã£o ContÃ­nua de Carrossel CSS "No-DOM-Trash"
*   **Data:** MarÃ§o/2026
*   **Problema:** O Ticker gerava marcas "Fantasmas" ou embaralhava o fundo da div (Ghosting) em navegadores lentos, por que tentava dar `innerHTML` enquanto a GPU renderizava blocos via AnimaÃ§Ã£o CSS contÃ­nua (`translate3D`).
*   **SoluÃ§Ã£o Implementada (V21):** O ticker cria blocos Span APENAS UMA VEZ injetando ID de metadados no HTML. Para cada atualizaÃ§Ã£o subjacente provinda de Serverless Functions ou Nativas, roda um `querySelector` mudo, alterando o valor no `innerText`, desvinculando re-pintura pesada na GPU de uma funÃ§Ã£o *fetch*.

### ADR-004: ResiliÃªncia de DNS (Vercel + Registro.br)
*   **Data:** 13/MarÃ§o/2026
*   **Problema:** Site saiu do ar subitamente na virada do dia (13/03) devido ao reset dos servidores DNS para o padrÃ£o do Registro.br, resultando em erro `NXDOMAIN`.
*   **DecisÃ£o Exclusiva:** Priorizar o uso do **"Modo AvanÃ§ado"** no Registro.br, mantendo a zona de DNS sob gestÃ£o direta (A pointing to `76.76.21.21`). Esta configuraÃ§Ã£o evita o erro de "Pesquisa Recusada" (QREFUSED) que ocorre na troca de Servidores DNS (NS) quando a Vercel ainda nÃ£o propagou a autoridade, garantindo uma reconexÃ£o instantÃ¢nea e resiliente a resets silenciosos do registrador.

### ADR-005: TransparÃªncia Absoluta de InflaÃ§Ã£o (IPCA 12m BCB)
*   **Data:** Atualizado MarÃ§o/2026
*   **Contexto:** O uso de APIs de mercado (como HG Brasil) para buscar o IPCA projetado provou-se ineficaz, pois as versÃµes gratuitas nÃ£o fornecem o dado, forÃ§ando o uso de valores *hardcoded* (falsos/estÃ¡ticos).
*   **DecisÃ£o Exclusiva:** ErradicaÃ§Ã£o da API HG Brasil. O Radar de Ativos agora busca estritamente o HistÃ³rico de 12 Meses (SÃ©rie 13522) direto do Banco Central e realiza o cÃ¡lculo de **Juros Compostos do IPCA Acumulado** no prÃ³prio front-end. O usuÃ¡rio vÃª um dado 100% verdadeiro, gratuito e atualizado pela instituiÃ§Ã£o primÃ¡ria do paÃ­s.

### ADR-006: Blindagem de Chaves e APIs Gratuitas
*   **Data:** Atualizado MarÃ§o/2026
*   **Contexto:** APIs de bolsas e moedas exigem chaves que geram custo e estouram limites (Ex: `commoditypriceapi.com` gerando Erro 402 - Payment Required).
*   **DecisÃ£o Exclusiva:** SubstituiÃ§Ã£o imediata por alternativas de custo-zero e sem chave. O scraper de Python foi migrado para a biblioteca nÃ£o-oficial `yfinance` do Yahoo Finance. O pipeline GitHub Actions teve suas permissÃµes rebaixadas para `contents: read` para evitar qualquer reescrita acidental do repositÃ³rio em caso de quebra de script.

### ADR-010: Carga Direta Premium HG Brasil (Domain Locked)
*   **Data:** 24/MarÃ§o/2026
*   **Contexto:** Originalmente, o plano era usar um proxy Serverless (`/api/hg`) para proteger a chave da HG Brasil. No entanto, o usuÃ¡rio adquiriu um plano Premium com chave exclusiva (domain-locked) configurada com restriÃ§Ã£o obrigatÃ³ria de origem de domÃ­nio (`trilhadosjuros.com.br`).
*   **DecisÃ£o Exclusiva:** A chave cliente foi mantida exposta no frontend `ticker.js` unicamente porque Ã© travada pelo provedor, prevenindo ataques de roubo de saldo, o que dispensou uma rota Vercel extra para os micro-requisiÃ§Ãµes. O Ticker de Mercado agora realiza o fetch diretamente do Client-Side. Isso remove a repetiÃ§Ã£o de latÃªncia do intermediÃ¡rio (Vercel Node.js) e acelera drasticamente a exibiÃ§Ã£o das moedas e Ibovespa no boot inicial.

### ADR-007: EstÃ©tica Premium sem Conflito de Overflow (Clip-Path Masking)
*   **Data:** 13/MarÃ§o/2026
*   **Contexto:** O uso de `overflow: hidden` para conter efeitos de brilho (*shine*) impedia a exibiÃ§Ã£o de tooltips externos e balÃµes de informaÃ§Ã£o.
*   **DecisÃ£o Exclusiva:** Utilizar `clip-path: inset(0 round var(--radius-lg))` nos pseudo-elementos de brilho. Isso permite que o container principal mantenha `overflow: visible` para os tooltips, enquanto o efeito visual de luz permanece cirurgicamente confinado Ã s bordas arredondadas do cartÃ£o.

### ADR-008: Motor de Micro-interaÃ§Ã£o (Dynamic Counter Engine)
*   **Data:** 13/MarÃ§o/2026
*   **Contexto:** Interfaces estÃ¡ticas reduzem a percepÃ§Ã£o de "vida" e precisÃ£o em simuladores financeiros.
*   **DecisÃ£o Exclusiva:** ImplementaÃ§Ã£o de um motor de interpolaÃ§Ã£o matemÃ¡tica (`animateValue`) para todos os KPIs principais. Os nÃºmeros nÃ£o "pulam" de um valor para outro; eles "correm" (tweening), gerando um gatilho de satisfaÃ§Ã£o visual e reforÃ§ando a qualidade tÃ©cnica da ferramenta de cÃ¡lculo.

### ADR-009: PersistÃªncia Extrema e SeguranÃ§a do LocalStorage (PWA Definitivo)
*   **Data:** 24/MarÃ§o/2026
*   **Contexto:** O bug mais crÃ­tico da gamificaÃ§Ã£o ("O SomiÃ§o do Desafio dos DepÃ³sitos") ocorreu pelo uso do comando hostil `window.location.reload(true)` combinado com deploys acidentais do Github Actions. Isso forÃ§ava os navegadores a atualizar o Service Worker e expurgar brutalmente o `localStorage` inteiro da origem.
*   **DecisÃ£o Exclusiva:** Ã‰ terminantemente proibido o uso de hard-reloads via javascript. A deleÃ§Ã£o de dados agora requer uma trava de seguranÃ§a (`confirm`) e as repinturas de tela ocorrem puramente via manipulaÃ§Ã£o local do DOM. AlÃ©m disso, o foco primÃ¡rio para retenÃ§Ã£o Ã© instruir o usuÃ¡rio educacionalmente a **Instalar o PWA (Adicionar Ã  Tela Inicial)**, isolando os dados de cache num *sandbox* nativo imune a limpezas rotineiras de cookies do browser.

### ADR-027: Motor de Carregamento HÃ­brido (Nuclear Safety FIIs)
*   **Data:** 29/Abril/2026
*   **Problema:** O plano da HG Brasil (stock_price) impÃµe uma trava de apenas 1 sÃ­mbolo por requisiÃ§Ã£o para FIIs e aÃ§Ãµes, gerando falhas (Erro 403) quando consultados em lote via proxy dinÃ¢mico. AlÃ©m disso, falhas de rede causavam o esvaziamento total da tabela de cotaÃ§Ãµes.
*   **DecisÃ£o Exclusiva:** 
    1. **CentralizaÃ§Ã£o em HG.JSON:** O script Python de automaÃ§Ã£o foi expandido para realizar consultas individuais e consolidar os Top 5 FIIs diretamente no arquivo `hg.json` via GitHub Actions.
    2. **PriorizaÃ§Ã£o EstÃ¡tica:** O frontend (`MarketGlobalService.js`) foi reconfigurado para priorizar a leitura desses dados prÃ©-carregados. 
    3. **Cache Busting v33:** Bumping para `v=33` e Service Worker `v5` para garantir que o navegador descarte caches viciados de versÃµes anteriores que nÃ£o possuÃ­am o fallback. Isso garante 100% de persistÃªncia visual dos dados mesmo em cenÃ¡rios de instabilidade de API ou esgotamento de cota diÃ¡ria.

### ADR-011: Tipografia Responsiva Fluida (Fluid Typography)
*   **Data:** 24/MarÃ§o/2026
*   **Contexto:** Textos e tÃ­tulos que usavam dimensÃµes estÃ¡ticas (ex: `1.75rem`) quebravam layout em multilinhas indesejadas em dispositivos mÃ³veis menores ou desperdiÃ§avam espaÃ§o em desktops Ultrawide.
*   **DecisÃ£o Exclusiva:** AdoÃ§Ã£o absoluta da funÃ§Ã£o `clamp(min, preferencial, max)` para tÃ­tulos primÃ¡rios e modais crÃ­ticos. A interface se ajusta "elasticamente" conforme o viewport do navegador `vw`, garantindo proporÃ§Ã£o e eliminando conflitos horizontais de design sem encher o CSS de *media queries* redundantes.

### ADR-012: OtimizaÃ§Ã£o de AnimaÃ§Ã£o AtmosfÃ©rica (No-Data Distraction)
*   **Data:** 24/MarÃ§o/2026
*   **Contexto:** Necessidade de adicionar fator "UAU" visual em grÃ¡ficos e containers premium sem prejudicar a leitura de valores tÃ©cnicos ou confundir o usuÃ¡rio sobre a atualizaÃ§Ã£o dos dados (movimento vs. real-time).
*   **DecisÃ£o Exclusiva:** Uso de *AnimaÃ§Ãµes AtmosfÃ©ricas Passivas* (ex: Glowing Borders pulsantes ou Shimmer de fundo via `::before`) rodando no *background* dos containers. Componentes estÃ¡ticos de visualizaÃ§Ã£o retÃªm o foco do olhar, enquanto as bordas "respiram" via `@keyframes`, transmitindo a sensaÃ§Ã£o de um dashboard de alta tecnologia, vivo e ativo.

### ADR-013: Motor Editorial IA-Driven (DeepSeek Editorial Pipeline v2.0)
*   **Data:** 10/Abril/2026 (MigraÃ§Ã£o Final)
*   **Contexto:** O uso do Gemini (Plano Gratuito) provou-se instÃ¡vel devido a limites rigorosos de cota, gerando falhas e conteÃºdo truncado no site.
*   **DecisÃ£o Exclusiva:** MigraÃ§Ã£o total para o **DeepSeek API** como provedor Ãºnico de inteligÃªncia. A arquitetura foi simplificada para remover cÃ³digos de fallback complexos, focando em um Ãºnico motor de alta performance. AlÃ©m disso, foi implementada a funcionalidade de **IA Detetive**, onde o robÃ´ lÃª as notÃ­cias e extrai valores "Reais" (Actual) para o Radar de Eventos, eliminando o atraso de APIs de calendÃ¡rio econÃ´mico.

### ADR-015: AutomaÃ§Ã£o por Cron CronolÃ³gico (PrevenÃ§Ã£o de Push-Loops)
*   **Data:** 10/Abril/2026
*   **Contexto:** O gatilho `on: push` no GitHub Actions criava um loop infinito de deploys (o robÃ´ fazia push -> o push disparava o robÃ´ -> o robÃ´ fazia outro push), gerando desperdÃ­cio de recursos e sobrescritas de dados manuais.
*   **DecisÃ£o Exclusiva:** O fluxo de automaÃ§Ã£o do Hub Editorial agora Ã© disparado **estritamente via Cron Job** (agendamento) ou execuÃ§Ã£o manual. Removida a execuÃ§Ã£o automÃ¡tica em cada push para garantir que o conteÃºdo gerado pela IA seja controlado e que o desenvolvedor possa realizar manutenÃ§Ãµes no cÃ³digo sem disparar instÃ¢ncias indesejadas do robÃ´.

### ADR-014: Blindagem ObrigatÃ³ria do .gitignore (ProteÃ§Ã£o de Credenciais)
*   **Data:** 03/Abril/2026
*   **Contexto:** Na sessÃ£o de estabilizaÃ§Ã£o de 03/04, foi detectado que o `.gitignore` do projeto **nÃ£o continha** regras para proteger arquivos `.env`. A pasta `4_Automacao_IA/.env` (contendo a `GEMINI_API_KEY`) estava visÃ­vel como `untracked` no Git, e um simples `git add .` teria exposto a chave no repositÃ³rio pÃºblico.
*   **DecisÃ£o Exclusiva:** O `.gitignore` agora Ã© considerado um **ativo de seguranÃ§a crÃ­tico** e deve conter, no mÃ­nimo, as seguintes regras obrigatÃ³rias: `.env`, `*.env`, `.env.*`, `__pycache__/`, `node_modules/`. Antes de qualquer `git add .` ou `git commit`, a proteÃ§Ã£o do `.gitignore` deve ser confirmada. Este ADR reforÃ§a a Linha Vermelha Â§3 ("NÃƒO posso ignorar a seguranÃ§a").

### ADR-015: MigraÃ§Ã£o Futura da Biblioteca Gemini (google.generativeai â†’ google.genai)
*   **Data:** 03/Abril/2026
*   **Contexto:** Nos logs do GitHub Actions de 03/04, a seguinte mensagem foi emitida: *"All support for the `google.generativeai` package has ended. Please switch to the `google.genai` package."* Adicionalmente, o Python 3.10 receberÃ¡ fim de suporte do `google.api_core` em 04/Out/2026.
*   **Impacto Atual:** Zero. O motor editorial continua funcional.
### ADR-016: SincronizaÃ§Ã£o de Pastas vs Vercel Root Directory (Erros 404)
*   **Data:** 06/Abril/2026
*   **Contexto:** Ocorreu um Erro 404 em produÃ§Ã£o na pÃ¡gina `trilhadosjuros.com.br/hq/`. Isso aconteceu pois, no painel da Vercel, o **Root Directory** do projeto inteiro Ã© definido como a pasta `3_Front_End`. CriaÃ§Ãµes de infraestrutura local em pastas paralelas (ex: `5_Central_Comando_Senior` ou `hq` na raiz) ficam fora do escopo de *build* da Vercel.
*   **DecisÃ£o Exclusiva:** A arquitetura de arquivos deve obedecer Ã  estrutura mapeada em `MAPA_DE_ARQUIVOS.md`. Qualquer nova rota ou pÃ¡gina web oficial deve ser alocada invariavelmente dentro de `3_Front_End`. Se a rota for `/hq`, os arquivos DEVEM estar estritamente contidos em `3_Front_End/hq`. Quaisquer pastas criadas apenas com fins de organizaÃ§Ã£o no VS Code ("pastas falsas" ou legadas superiores) estÃ£o **terminantemente banidas**, para impedir falsos positivos no local host que causariam tela branca na produÃ§Ã£o. As alteraÃ§Ãµes no cÃ³digo front-end (HTML/CSS/JS) precisam ser enviadas para a branch `main` apenas dentro da pasta root correta (`3_Front_End`).

### ADR-017: Arquitetura Editorial HÃ­brida (DeepSeek Pro + Gemini Backup)
*   **Data:** 10/Abril/2026
*   **Contexto:** O limite rigoroso da cota gratuita do Gemini (20 requisiÃ§Ãµes/dia) causava falhas no Morning Call quando o volume de automaÃ§Ãµes aumentava (3 turnos + deploys manuais).
*   **DecisÃ£o Exclusiva:** MigraÃ§Ã£o para um modelo hÃ­brido. O motor editorial agora utiliza a API do **DeepSeek** (padrÃ£o OpenAI) como provedor primÃ¡rio de alta performance e baixo custo. O sistema detecta automaticamente erros de saldo ou instabilidade e realiza o *fallback* silencioso para o **Google Gemini**. A preservaÃ§Ã£o de dados antigos (`editorial_feed.json`) em caso de falha de ambas as IAs Ã© obrigatÃ³ria para manter a integridade visual da produÃ§Ã£o.

### ADR-018: PadronizaÃ§Ã£o de Identidade em GitHub Actions
*   **Data:** 21/Abril/2026
*   **Contexto:** InconsistÃªncias nos autores dos commits das Actions (ex: "Market Bot", "Action User") geravam alertas de seguranÃ§a e bloqueios de deploy silenciosos no plano Hobby da Vercel.
*   **DecisÃ£o Exclusiva:** Todos os workflows de automaÃ§Ã£o (`.yml`) devem obrigatoriamente utilizar o autor oficial do repositÃ³rio (`EricMacedo10` / `ericmacedo10@gmail.com`) para assinatura de commits. Isso garante que a Vercel reconheÃ§a cada push automÃ¡tico como um deploy vÃ¡lido de produÃ§Ã£o e permite um rastreamento de auditoria limpo e centralizado.

### ADR-019: Arquitetura de Dados Oficiais (Tesouro Transparente)
*   **Data:** 22/Abril/2026
*   **Contexto:** APIs de terceiros e endpoints internos da B3 para o Tesouro Direto mostraram-se instÃ¡veis, sujeitos a bloqueios de WAF e mudanÃ§as sem aviso.
*   **DecisÃ£o Exclusiva:** MigraÃ§Ã£o para o portal oficial **Tesouro Transparente (CKAN API)**. O sistema utiliza uma funÃ§Ã£o Serverless (`/api/tesouro.js`) para realizar consultas filtradas e rÃ¡pidas. Foi implementada a lÃ³gica de **Salto de Feriado AutomÃ¡tico**, onde o backend detecta o dia de hoje e busca retroativamente o Ãºltimo dia Ãºtil com dados consolidados (D-1), garantindo que o site nunca exiba tabelas zeradas.

### ADR-020: ResiliÃªncia de News e Bypass de MÃ­dia no SW
*   **Data:** 22/Abril/2026
*   **Contexto:** O uso de proxies pÃºblicos (AllOrigins) para RSS causava erros de CORS constantes, e o Service Worker bloqueava fluxos de mÃ­dia do YouTube (NetworkError).
*   **DecisÃ£o Exclusiva:** CriaÃ§Ã£o de um **Proxy de NotÃ­cias Local (`/api/news.js`)**. O site agora consome RSS atravÃ©s do prÃ³prio backend Vercel. Adicionalmente, o `sw.js` foi configurado com um filtro de exclusÃ£o para URLs externas de mÃ­dia, garantindo que vÃ­deos e feeds externos carreguem sem interferÃªncia do cache do Service Worker.

### ADR-021: PadrÃ£o "Nuclear Safety" e Cache Busting
*   **Data:** 22/Abril/2026
*   **Contexto:** MudanÃ§as estruturais no backend frequentemente causavam quebras no frontend devido a dados malformados ou scripts antigos presos no cache do navegador.
*   **DecisÃ£o Exclusiva:** AdoÃ§Ã£o do padrÃ£o de renderizaÃ§Ã£o **Nuclear Safety** (uso massivo de Optional Chaining e fallbacks `|| 0`). Nenhum dado externo pode causar um crash de JS no frontend. Para garantir a propagaÃ§Ã£o de correÃ§Ãµes crÃ­ticas, o sistema adota a estratÃ©gia de **Cache Busting DinÃ¢mico** no `index.html` (ex: `?v=30`), forÃ§ando o navegador a descartar versÃµes obsoletas e carregar a arquitetura mais recente.

### ADR-022: Arquitetura de Cache "Member Mode" (HG Brasil Finance)
*   **Data:** 23/Abril/2026
*   **Contexto:** O plano Member da HG Brasil possui um limite de 1.000 requisiÃ§Ãµes diÃ¡rias e restriÃ§Ãµes de cotaÃ§Ã£o em lote (batch) limitadas a 1 sÃ­mbolo por requisiÃ§Ã£o em certas configuraÃ§Ãµes de chave.
*   **DecisÃ£o Exclusiva:** CentralizaÃ§Ã£o total do consumo de mercado no `MarketGlobalService.js`. ImplementaÃ§Ã£o de **Cache em SessÃ£o (SWR)** com validade de 10 minutos via `sessionStorage`. Componentes distintos (Ticker e Painel de CotaÃ§Ãµes) compartilham o mesmo estado de dados, reduzindo o consumo de crÃ©ditos em mais de 60%. Para contornar a trava de lote, o sistema utiliza **Carregamento UnitÃ¡rio Progressivo**, garantindo que a interface seja populada sem bloqueios da API.

### ADR-023: GestÃ£o de Cache PWA e ForÃ§a-Refresh (Service Worker v2)
*   **Data:** 23/Abril/2026
*   **Contexto:** Erros de "Identifier already declared" ocorriam devido ao carregamento de scripts obsoletos presos no cache do Service Worker apÃ³s atualizaÃ§Ãµes estruturais.
*   **DecisÃ£o Exclusiva:** Bumping obrigatÃ³rio da versÃ£o do Service Worker (`CACHE_NAME = 'trilha-juros-v2'`) e sincronizaÃ§Ã£o com Cache Busting no HTML (`v=30`). Esta manobra forÃ§a o navegador a purgar o cache antigo e revalidar todos os scripts, eliminando conflitos de declaraÃ§Ã£o de classes e constantes globais.

### ADR-024: Auditoria de Fluxo CI/CD (GitHub Actions vs index.html)
*   **Data:** 23/Abril/2026
*   **Contexto:** Suspeitas de que automaÃ§Ãµes de dados estivessem corrompendo a estrutura do front-end.
*   **DecisÃ£o Exclusiva:** Auditoria completa dos arquivos `.yml`. Ficou estabelecido que as Actions possuem permissÃ£o apenas para adicionar arquivos JSON de dados (`git add 3_Front_End/*.json`). Qualquer modificaÃ§Ã£o no `index.html` deve ser manual ou via commit explÃ­cito do desenvolvedor, mantendo a integridade da Ã¡rvore de dependÃªncias de scripts.

### ADR-025: PadronizaÃ§Ã£o de Segredos e InjeÃ§Ã£o de Dotenv
*   **Data:** 27/Abril/2026
*   **Contexto:** O script de sincronizaÃ§Ã£o de mercado (`update_market_data.py`) falhava cronicamente ao rodar via GitHub Actions e localmente por nÃ£o carregar as variÃ¡veis de ambiente do arquivo `.env` e por inconsistÃªncia nos nomes das variÃ¡veis (`HG_KEY` vs `HG_API_KEY`).
*   **DecisÃ£o Exclusiva:** PadronizaÃ§Ã£o global do nome da variÃ¡vel para **`HG_API_KEY`**. InclusÃ£o obrigatÃ³ria da biblioteca `python-dotenv` e da chamada `load_dotenv()` no cabeÃ§alho de todos os scripts Python de automaÃ§Ã£o. AlÃ©m disso, os arquivos `.yml` de workflow devem obrigatoriamente injetar segredos via bloco `env:` para que o ambiente de nuvem reconheÃ§a as chaves de API, eliminando o erro de "Dados Cegos" (valid_key: false).

### ADR-026: Blindagem de IA contra HallucinaÃ§Ã£o Macro e Atrasos de Cloud
*   **Data:** 28/Abril/2026
*   **Contexto:** Ocorreram alucinaÃ§Ãµes onde a IA afirmava uma Selic de 15,25% (valor real 14,75%) por falta de contexto oficial. AlÃ©m disso, o Morning Call sumia quando o GitHub Actions atrasava mais de 1h30m, fazendo o script pular o turno matutino.
*   **DecisÃ£o Exclusiva:** 
    1. **InjeÃ§Ã£o de Verdade Absoluta**: O `editorial_engine.py` agora extrai obrigatoriamente a taxa Selic/CDI do `hg.json` e as injeta no prompt como dados imutÃ¡veis. 
    2. **Janela de TolerÃ¢ncia Chronos**: Aumentada a janela de detecÃ§Ã£o do turno Morning Call para atÃ© 14:00 UTC (11:00 BRT). 
    3. **Cache Busting v31**: Bumping forÃ§ado para `v=31` e `trilha-juros-v3` para garantir que correÃ§Ãµes crÃ­ticas de dados cheguem instantaneamente ao usuÃ¡rio final sem retenÃ§Ã£o de cache viciado.

### ADR-028: Protocolo de Verdade MonetÃ¡ria (Hardened IA Prompt)
*   **Data:** 02 de Maio de 2026
*   **Contexto:** DivergÃªncia crÃ­tica onde a IA informava Selic de 14,75% em textos editoriais enquanto o ticker exibia 14,50% (valor real). O erro persistia mesmo com o `hg.json` correto, devido a "context leakage" de notÃ­cias RSS obsoletas e falta de `macro_context.json` no repositÃ³rio remoto.
*   **DecisÃ£o Exclusiva:** 
    1. **Sincronia Total de Overrides**: O arquivo `macro_context.json` passa a ser versionado e obrigatÃ³rio para todas as execuÃ§Ãµes de automaÃ§Ã£o (Local e GitHub Actions).
    2. **Hardening de Prompt**: Implementada a instruÃ§Ã£o de "Verdade MonetÃ¡ria" no `editorial_engine.py`, forÃ§ando a IA a ignorar qualquer dado conflitante de notÃ­cias RSS.
    3. **PrevalÃªncia de Snapshot**: Se o Snapshot de Mercado (via override ou API) informar um valor, a IA estÃ¡ proibida de usar outro, sob pena de quebra de compliance. Isso garante que o Hub Editorial e o Ticker falem a mesma lÃ­ngua.

### ADR-032: Blindagem de Radar v44 (Nuclear Fallback AI)
*   **Data:** 04/Maio/2026
*   **Problema:** O serviÃ§o Firecrawl (extrator primÃ¡rio do calendÃ¡rio econÃ´mico) apresenta interrupÃ§Ãµes frequentes por esgotamento de crÃ©ditos ou instabilidade de rede.
*   **DecisÃ£o Exclusiva:** ImplementaÃ§Ã£o de fallback automÃ¡tico para a API do **DeepSeek**. O sistema tenta o Firecrawl; em caso de falha (`Payment Required`), ativa uma rotina de raspagem via `requests` e utiliza o DeepSeek para extrair os 4 eventos de alto impacto a partir do HTML bruto. A continuidade dos dados Ã© garantida pelo protocolo de preservaÃ§Ã£o do arquivo `radar_data.json` anterior.

### ADR-033: Editorial Catch-up e FÃ³rmula Temporal (v45)
*   **Data:** 04/Maio/2026
*   **Problema:** AlucinaÃ§Ãµes de datas em notÃ­cias RSS obsoletas (ex: feriados jÃ¡ passados) e "buracos" no feed quando a automaÃ§Ã£o atrasa.
*   **DecisÃ£o Exclusiva:** 
    1. **FÃ³rmula Temporal**: InjeÃ§Ã£o obrigatÃ³ria de contexto de comparaÃ§Ã£o de data no prompt. A IA agora valida se o feriado citado Ã© passado ou futuro baseando-se no `today_date` do sistema.
    2. **Modo Catch-up**: O motor editorial agora gera turnos perdidos retroativamente (ex: gera o Morning Call mesmo se for 11h).
    3. **Protocolo Anti-Zumbi**: O cache de notÃ­cias Ã© limpo no inÃ­cio de cada dia para evitar que manchetes de ontem apareÃ§am no dashboard de hoje.

### ADR-034: Marketplace DinÃ¢mico e SeguranÃ§a Hotmart (v46)
*   **Data:** 04/Maio/2026
*   **Problema:** O marketplace era estÃ¡tico, exigindo ediÃ§Ãµes de HTML para cada novo produto, e links de afiliados expirados (domÃ­nios Ã  venda) geravam quebra de confianÃ§a e perda de vendas.
*   **DecisÃ£o Exclusiva:** 
    1. **UnificaÃ§Ã£o de Banco de Dados**: CriaÃ§Ã£o do `arsenal_products.json` como fonte Ãºnica da verdade para Monetizze e Hotmart.
    2. **SeguranÃ§a Anti-Estacionado**: O motor de validaÃ§Ã£o agora detecta se o link redireciona para GoDaddy/Auction ou domÃ­nios estacionados, bloqueando o produto antes do deploy.
    3. **Frontend Zero-Maintenance**: RefatoraÃ§Ã£o da `loja.html` para carregar dados via JS com Cache-Busting (`?v=Date.now()`), garantindo que novos produtos apareÃ§am instantaneamente sem intervenÃ§Ã£o manual no HTML.

### ADR-035: Blindagem Editorial 2.0 (Zero AlucinaÃ§Ã£o & Gist Sync)
*   **Data:** 04/Maio/2026
*   **Problema:** A IA apresentava alucinaÃ§Ãµes persistentes sobre o cenÃ¡rio polÃ­tico americano (Donald Trump como presidente em 2026) e reportava preÃ§os de commodities obsoletos devido Ã  leitura de arquivos locais estÃ¡ticos.
*   **DecisÃ£o Exclusiva:** 
    1. **ConexÃ£o Gist Direta**: O motor editorial foi refatorado para buscar preÃ§os de PetrÃ³leo e Ouro diretamente da URL bruta do Gist (ADR-001), eliminando a dependÃªncia de arquivos no repositÃ³rio.
    2. **Veto PolÃ­tico no Prompt**: ImplementaÃ§Ã£o de regra de veto absoluto para nomes polÃ­ticos ruidosos. O foco do sistema Ã© 100% financeiro.
    3. **SanitizaÃ§Ã£o de Contexto**: RemoÃ§Ã£o de redundÃ¢ncias em `macro_context.json` que forÃ§avam a menÃ§Ã£o a nomes presidenciais, focando apenas em overrides de taxas e preÃ§os.

### ADR-036: Motor de SincronizaÃ§Ã£o de Cache "Anti-Zombie" (Auto-Versioning)
*   **Data:** 05/Maio/2026
*   **Problema:** UsuÃ¡rios frequentemente visualizavam dados defasados (Selic de ontem) devido Ã  retenÃ§Ã£o agressiva de cache dos navegadores e do Service Worker, mesmo apÃ³s atualizaÃ§Ãµes no backend.
*   **DecisÃ£o Exclusiva:** ImplementaÃ§Ã£o do script `auto_versioning.py`. O sistema agora detecta a versÃ£o atual no HTML e incrementa o parÃ¢metro `?v=XX` em todas as chamadas de CSS/JS e no `sw.js` a cada ciclo de automaÃ§Ã£o. Isso garante que a "Verdade MonetÃ¡ria" seja propagada instantaneamente para todos os dispositivos.

### ADR-037: Workspace Hardening e UnificaÃ§Ã£o de Motores
*   **Data:** 05/Maio/2026
*   **Problema:** PresenÃ§a de pastas legadas e redundantes (`4_Back_End`, `API_Investimento`, `hq` root) que causavam confusÃ£o arquitetural e riscos de deploy em caminhos errados.
*   **DecisÃ£o Exclusiva:** ErradicaÃ§Ã£o total de estruturas obsoletas. Todos os motores de automaÃ§Ã£o foram unificados em `4_Automacao_IA`. Workflows do GitHub Actions foram remapeados para esta nova estrutura, garantindo um repositÃ³rio limpo, focado e 100% aderente ao MAPA_DE_ARQUIVOS.md.
### ADR-039: Escudo Temporal DinÃ¢mico e Autonomia Chronos (v52)
*   **Data:** 06 de Maio de 2026
*   **Problema:** A dependÃªncia de ediÃ§Ã£o manual do `macro_context.json` para atualizar a data de "Hoje" causava alucinaÃ§Ãµes temporais na IA e exigia intervenÃ§Ã£o humana diÃ¡ria para nÃ£o "envelhecer" o contexto.
*   **DecisÃ£o Exclusiva:** ImplementaÃ§Ã£o de um sistema de sanitizaÃ§Ã£o automatizada via Regex no `editorial_engine.py`. O motor agora intercepta strings no formato `DD/MM/YYYY` e nomes de dias da semana dentro do contexto de fatos adicionais, substituindo-os dinamicamente pelo tempo real do sistema. Isso desacopla a veracidade dos fatos de mercado da necessidade de manutenÃ§Ã£o cronolÃ³gica manual, garantindo que a IA sempre opere no tempo presente com 100% de precisÃ£o.

### ADR-040: Hotfix de Escopo Temporal no Motor Editorial (v53)
*   **Data:** 06 de Maio de 2026
*   **Problema:** O pipeline de automaÃ§Ã£o editorial (`editorial-automation.yml`) falhava com `NameError: name 'now' is not defined` na funÃ§Ã£o `generate_editorial()` do `editorial_engine.py`. A variÃ¡vel `now` era referenciada nas linhas de construÃ§Ã£o do contexto temporal anti-alucinaÃ§Ã£o (`weekday_pt` e `date_full`), mas nunca foi declarada no escopo local da funÃ§Ã£o â€” apenas existia em `fetch_top_news()` e `load_market_snapshot()`.
*   **DecisÃ£o Exclusiva:** CentralizaÃ§Ã£o de `now = datetime.now()` como primeira instruÃ§Ã£o da funÃ§Ã£o `generate_editorial()`. A variÃ¡vel Ã© reutilizada para `current_time`, `weekday_pt` e `date_full`, eliminando chamadas redundantes a `datetime.now()` e garantindo consistÃªncia temporal absoluta dentro de uma mesma execuÃ§Ã£o. Este ADR reforÃ§a a regra de que toda funÃ§Ã£o que manipula datas deve declarar explicitamente sua referÃªncia temporal no escopo local.

### ADR-041: Autonomia Temporal Definitiva e Fuso BRT Nativo (v54)
*   **Data:** 07 de Maio de 2026
*   **Problema:** O GitHub Actions opera por padrÃ£o no fuso UTC. O comando `datetime.now()` causava a virada do dia Ã s 21:00 BRT, criando um dessincronismo massivo (Efeito Zumbi) entre a data do servidor e o contexto brasileiro. AlÃ©m disso, a funÃ§Ã£o de sanitizaÃ§Ã£o do Escudo Temporal era Case-Sensitive, falhando ao substituir dias da semana com divergÃªncia de maiÃºsculas/minÃºsculas.
*   **DecisÃ£o Exclusiva:** 1) ImportaÃ§Ã£o forÃ§ada do fuso `BRT = timezone(timedelta(hours=-3))` e injeÃ§Ã£o em todas as instÃ¢ncias de tempo do projeto. 2) OtimizaÃ§Ã£o do `re.sub` no Escudo Temporal com a flag `re.IGNORECASE`. O sistema agora Ã© blindado contra fusos horÃ¡rios de nuvem, operando de forma 100% autÃ´noma no calendÃ¡rio brasileiro.

### ADR-042: Motor Editorial Faria Lima - Premium Writing (v54.1)
*   **Data:** 07 de Maio de 2026
*   **Problema:** Os textos editoriais da IA estavam corretos, mas engessados e mecÃ¢nicos (estilo "bullet points"), nÃ£o condizentes com a estÃ©tica e proposta de alto nÃ­vel do projeto.
*   **DecisÃ£o Exclusiva:** Reescrita profunda do `system_prompt`. A IA foi elevada ao papel de "Editor Chefe SÃªnior (PadrÃ£o Bloomberg)". A diretriz passou a exigir **Storytelling Financeiro**, conectando macroeconomia a impactos locais (Bolsa/Juros), aplicando estruturaÃ§Ã£o lÃ³gica obrigatÃ³ria (CenÃ¡rio Global -> Brasil -> Corporativo) e forÃ§ando a marcaÃ§Ã£o escaneÃ¡vel com `<strong>` em ativos e taxas, elevando drasticamente o engajamento e qualidade da leitura.

### ADR-043: Filtro de Descolamento de Mercado e Reality Check (v54.2)
*   **Data:** 07 de Maio de 2026
*   **Problema:** A IA apresentava "viÃ©s de narrativa macro", iniciando textos com tom de otimismo baseado no cenÃ¡rio global, mesmo quando o Ibovespa (mercado local) apresentava queda, criando contradiÃ§Ãµes lÃ³gicas inaceitÃ¡veis.
*   **DecisÃ£o Exclusiva:** ImplementaÃ§Ã£o de um "Reality Check" mandatÃ³rio no prompt. Antes de definir o humor do texto, a IA deve comparar o Snapshot de preÃ§os com as notÃ­cias RSS. Se houver descorrelaÃ§Ã£o (Mundo sobe / Brasil cai), o robÃ´ Ã© obrigado a adotar o tom de **Descolamento (Decoupling)** logo no Lide (primeiro parÃ¡grafo), proibindo termos de euforia e vinculando quedas de commodities diretamente ao arraste do Ã­ndice local.

### ADR-045: Blindagem de Staging em AutomaÃ§Ã£o (CI/CD Integrity)
*   **Data:** 08 de Maio de 2026
*   **Problema:** Falhas no `git pull --rebase` durante execuÃ§Ãµes automÃ¡ticas do GitHub Actions devido a arquivos de dados (`hg.json`) modificados mas nÃ£o rastreados pelo `git add`.
*   **DecisÃ£o Exclusiva:** PadronizaÃ§Ã£o de um `git add` abrangente para todos os workflows de dados. O uso de `git add 3_Front_End/*.json` torna-se obrigatÃ³rio para garantir que a Ã¡rvore de trabalho esteja sempre limpa antes de operaÃ§Ãµes de sincronizaÃ§Ã£o remota, erradicando o erro de "unstaged changes".

### ADR-046: Autonomia Temporal BRT Nativa (Zero UTC Dependence)
*   **Data:** 08 de Maio de 2026
*   **Problema:** O uso da hora UTC no servidor causava o "reset" de turnos editoriais prematuramente Ã s 21h BRT, impedindo a geraÃ§Ã£o de resumos e catch-ups noturnos.
*   **DecisÃ£o Exclusiva:** Abandono total de dependÃªncia de horas UTC para lÃ³gica de negÃ³cio. A detecÃ§Ã£o de janelas editoriais passa a ser regida estritamente pela hora local de BrasÃ­lia (`current_brt_hour`). Isso blinda o sistema contra rollovers de data de servidores globais e garante a persistÃªncia da jornada editorial brasileira.

### ADR-047: Blindagem Nuclear de ComissÃµes (Shopee Elite v62.0)
*   **Data:** 12 de Maio de 2026
*   **Contexto:** TransiÃ§Ã£o para modelo exclusivo de afiliados Shopee Brasil e necessidade de garantir que 100% dos links possuam rastreamento de comissÃ£o.
*   **DecisÃ£o Exclusiva:** ImplementaÃ§Ã£o da `global_tag_guard` no motor de curadoria. O sistema audita obrigatoriamente todos os links antes da persistÃªncia, injetando a tag de afiliado e diferenciando links de produto (Deep Link) de links de busca (Safe Search). Isso erradica erros 404 e perdas de comissÃ£o por links malformados.

### ADR-048: InteligÃªncia de TrÃ¡fego Declarativa (Traffic Intelligence v70.0)
*   **Data:** 12 de Maio de 2026
*   **Contexto:** Necessidade de entender o comportamento do usuÃ¡rio para otimizar a monetizaÃ§Ã£o (cliques em parceiros e produtos) sem comprometer a performance do site.
*   **DecisÃ£o Exclusiva:** AdoÃ§Ã£o de rastreamento declarativo via atributos `data-track` e motor global de `Event Delegation` para GA4. Isso permite monitorar conversÃµes de assessoria, cliques em logos de apoiadores e engajamento com o Arsenal de forma desacoplada, escalÃ¡vel e de alta performance.

### ADR-049: EstratÃ©gia de Placeholder Branded e Hardening CI/CD (v70.1)
*   **Data:** 12 de Maio de 2026
*   **Problema:** Erro 403 (Permission Denied) no GitHub Actions impedia o push de dados da Shopee. AlÃ©m disso, falhas de API faziam o site exibir imagens genÃ©ricas ("FORTUNA") que nÃ£o condiziam com a identidade visual da marca.
*   **DecisÃ£o Exclusiva:** 
    1. **Hardening de PermissÃµes**: InjeÃ§Ã£o mandatÃ¡ria de `permissions: contents: write` no YAML do workflow.
    2. **SincronizaÃ§Ã£o Resiliente**: Uso de `git pull --rebase` em todos os robÃ´s para evitar falhas de concorrÃªncia.
    3. **Branded Fallback**: SubstituiÃ§Ã£o da imagem genÃ©rica pelo mockup oficial da **Trilha dos Juros** (`loja_bundle_mockup.png`) em nÃ­vel de motor (Python) e frontend (HTML `onerror`). Isso garante que, mesmo sem dados da API, a percepÃ§Ã£o de valor do usuÃ¡rio seja preservada pela identidade visual sÃªnior.

### ADR-050: MatemÃ¡tica de Jornada Linear e Verdade MonetÃ¡ria (v70.2)
*   **Data:** 13 de Maio de 2026
*   **Problema:** A Jornada dos DepÃ³sitos apresentava um salto desproporcional na Ãºltima parcela devido a um conflito entre projeÃ§Ã£o de juros compostos e meta nominal. AlÃ©m disso, APIs externas forneciam dados defasados da Selic (10,50% vs real 14,50%).
*   **DecisÃ£o Exclusiva:** 
    1. **LinearizaÃ§Ã£o PA**: O motor de gamificaÃ§Ã£o foi refatorado para usar uma ProgressÃ£o AritmÃ©tica Linear pura. A soma nominal dos envelopes agora Ã© exatamente igual Ã  Meta, eliminando o erro de resÃ­duo acumulado no Ãºltimo envelope.
    2. **Hardening Selic (14,50%)**: ImplementaÃ§Ã£o de uma trava de seguranÃ§a (`SELIC_PISO_HISTORICO`) no motor matemÃ¡tico. O sistema agora ignora downgrades de APIs desatualizadas, mantendo os 14,50% como a verdade absoluta do ecossistema.
    3. **Juros como Surplus**: O rendimento do CDI passou a ser tratado como ganho excedente ("Ganhos Passivos") sobre o capital depositado, aumentando a satisfaÃ§Ã£o visual do usuÃ¡rio sem comprometer a exatidÃ£o dos depÃ³sitos.

### ADR-051: ContingÃªncia para Atraso de Cron e SincronizaÃ§Ã£o Ativa (v70.3)
*   **Data:** 18 de Maio de 2026
*   **Problema:** Atrasos imprevistos e congestionamento nas filas do GitHub Actions (especialmente o cron matutino do Morning Call) podem atrasar informativos fundamentais. AlÃ©m disso, commits automÃ¡ticos realizados na nuvem pelos robÃ´s criam divergÃªncias de ramificaÃ§Ã£o (*diverged branches*) com o ambiente local de desenvolvimento.
*   **DecisÃ£o Exclusiva:** 
    1. **Protocolo de Alinhamento RÃ¡pido**: Em caso de divergÃªncia local gerada pelos pushes automatizados dos robÃ´s remotos, o operador deve executar `git reset --hard origin/main` para obter a base limpa e atualizada imediatamente, evitando conflitos manuais em arquivos JSON automÃ¡ticos.
    2. **Protocolo de ContingÃªncia Editorial (Manual Push)**: Na constataÃ§Ã£o de atraso da Cron do GitHub durante horÃ¡rios de pico, o operador executarÃ¡ localmente o script de cotaÃ§Ãµes (`update_market_data.py`) seguido pelo motor editorial (`editorial_engine.py`), realizando o `git commit` e `git push` direto. Isso forÃ§a o deploy imediato dos feeds via CDN Edge da Vercel sem depender da Cron.

### ADR-052: Isolamento de Janelas Decimais e Blindagem Concorrente Git (v71.0)
*   **Data:** 19 de Maio de 2026
*   **Problema:** ExecuÃ§Ã£o prematura do Resumo do Dia causada por cron jobs atrasados acumulando e transbordando turnos. Paralelamente, risco de quebras de CI/CD por conflitos de Git (`non-fast-forward`) quando mÃºltiplos robÃ´s tentavam realizar commits e pushs concorrentes.
*   **DecisÃ£o Exclusiva:**
    1. **FraÃ§Ã£o Decimal de Tempo:** O motor editorial (`editorial_engine.py`) foi refatorado para utilizar tempo decimal (`hour + minute/60.0`), particionando estritamente os turnos diÃ¡rios (Morning: `5.0 <= hour < 11.5`, Coffee: `11.5 <= hour < 16.5`, Evening: `hour >= 17.5`). ExecuÃ§Ãµes atrasadas fora dessas janelas encerram-se silenciosamente, sem produzir conteÃºdo incorreto.
    2. **EstratÃ©gia Git Rebase MandatÃ³ria:** Os arquivos de workflow do GitHub Actions (`dividend-automation.yml`, `radar-automation.yml` e `editorial-automation.yml`) devem obrigatoriamente realizar `git pull --rebase` antes de seus respectivos passos de `git push`. Isso garante tolerÃ¢ncia a falhas em atualizaÃ§Ãµes simultÃ¢neas de banco de dados e arquivos HTML pelo auto-versionamento.

### ADR-053: Isolamento Nuclear de Turnos Editoriais (v72.0)
*   **Data:** 20 de Maio de 2026
*   **Problema:** O workflow monolÃ­tico `editorial-automation.yml` centralizava 3 crons (Morning Call, Coffee Break, Resumo do Dia) em um Ãºnico pipeline. Se um turno falhava (timeout da DeepSeek, erro de RSS, atraso de fila do GitHub), era impossÃ­vel diagnosticar qual turno falhou sem analisar logs. AlÃ©m disso, a detecÃ§Ã£o de turno por janela de tempo decimal (`current_brt_hour_float`) recusava gerar turnos quando o cron atrasava alÃ©m do limite da janela.
*   **DecisÃ£o Exclusiva:**
    1. **Arquitetura 1:1:** CriaÃ§Ã£o de 3 workflows independentes (`editorial-morning.yml`, `editorial-coffee.yml`, `editorial-evening.yml`), cada um com cron, commit message e responsabilidade exclusivos.
    2. **Motor Argparse:** O `editorial_engine.py` foi refatorado para aceitar `--turn {morning|coffee|evening}` via `argparse`. Quando recebe o argumento, gera **exclusivamente** o turno solicitado, ignorando a detecÃ§Ã£o de janela de tempo. Sem argumento, mantÃ©m o comportamento legado (detecÃ§Ã£o por hora BRT) para execuÃ§Ã£o manual local.
    3. **Concurrency Group `editorial-deploy`:** Os 3 workflows compartilham o mesmo grupo de concorrÃªncia (`cancel-in-progress: false`), garantindo que nunca faÃ§am `git push` simultaneamente.
    4. **PÃ­lula EconÃ´mica:** A geraÃ§Ã£o do `daily_term` foi vinculada ao Morning Call (primeiro turno do dia) para economizar chamadas de API.
    5. **DeleÃ§Ã£o do MonolÃ­tico:** O arquivo `editorial-automation.yml` foi erradicado do repositÃ³rio para impedir execuÃ§Ãµes duplicadas.

### ADR-054: RemoÃ§Ã£o Definitiva do Gemini e Exclusividade DeepSeek Pro (v73.0)
*   **Data:** 20 de Maio de 2026
*   **Problema:** O modelo hÃ­brido (DeepSeek + Gemini fallback) instituÃ­do na ADR-017 mantinha bibliotecas nÃ£o utilizadas (`google-generativeai`) pesando no ambiente e referÃªncias confusas no frontend que jÃ¡ nÃ£o refletiam o uso massivo da API Pro do DeepSeek.
*   **DecisÃ£o Exclusiva:** ErradicaÃ§Ã£o total e definitiva do Google Gemini do ecossistema. 
    1. O arquivo `check_models.py` (legado) foi deletado.
    2. A biblioteca `google-generativeai` foi expurgada do `requirements.txt`.
    3. Toda a documentaÃ§Ã£o e UI da Central de Comando (`hq/index.html`) foram atualizadas para exibir unicamente o **DeepSeek Pro**. A partir de agora, o projeto roda exclusivamente sobre o plano pago do DeepSeek.

### ADR-055: TransiÃ§Ã£o para Extrator PDF In-House e Economia Operacional (v75.0)
*   **Data:** 21 de Maio de 2026
*   **Problema:** O uso da API do Firecrawl para a extraÃ§Ã£o do Morning Call e Fechamento (Sabedoria Premium da Ãgora Investimentos) causava interrupÃ§Ãµes frequentes por esgotamento de crÃ©ditos (`Payment Required`). AlÃ©m disso, o scraping de PDFs estruturados via API de terceiros Ã© lento, custoso e adiciona uma dependÃªncia externa desnecessÃ¡ria e propensa a falhas.
*   **DecisÃ£o Exclusiva:**
    1. **Pipeline de ExtraÃ§Ã£o Local:** SubstituiÃ§Ã£o completa do Firecrawl pelo motor nativo de extraÃ§Ã£o em Python (`editorial_engine.py`). O sistema agora faz uma requisiÃ§Ã£o `requests` Ã  pÃ¡gina inicial Sabedoria Premium da Ãgora, localiza o link do PDF via Regex estruturado e faz o download direto do arquivo.
    2. **Processamento via PyMuPDF:** O PDF Ã© decodificado localmente com a biblioteca sÃªnior **PyMuPDF** (`fitz`), que realiza a extraÃ§Ã£o do texto completo instantaneamente em memÃ³ria/disco temporÃ¡rio, alimentando o prompt da IA com 100% de integridade analÃ­tica.
    3. **Custo Operacional Zero ($0):** O motor editorial foi desacoplado de APIs de scraping comerciais. A velocidade de execuÃ§Ã£o foi otimizada (reduÃ§Ã£o drÃ¡stica no tempo de resposta das automaÃ§Ãµes) e o risco financeiro de crÃ©ditos esgotados foi inteiramente eliminado.
    4. **AtualizaÃ§Ã£o de DependÃªncias:** InclusÃ£o mandatÃ³ria do pacote `PyMuPDF` no arquivo `requirements.txt`.

### ADR-056: Trava Temporal de SeguranÃ§a no Modo Isolado Editorial (v76.0)
*   **Data:** 21 de Maio de 2026
*   **Problema:** O modo `--turn evening` do motor editorial (`editorial_engine.py`) nÃ£o possuÃ­a nenhuma verificaÃ§Ã£o de horÃ¡rio. Ao receber o argumento via GitHub Actions ou `workflow_dispatch` manual, o sistema gerava incondicionalmente o Resumo do Dia se nÃ£o existisse artigo do turno para a data corrente. Um disparo prematuro (cron atrasada do dia anterior, ou trigger manual acidental) fez com que o Resumo do Dia fosse gerado Ã s **11:17 BRT** â€” com o mercado B3 ainda aberto â€”, publicando dados fictÃ­cios de "fechamento" (ex: "Ibovespa fechou em queda de 0,78%") que ainda nÃ£o haviam ocorrido.
*   **DecisÃ£o Exclusiva:**
    1. **Trava Temporal no Modo Isolado:** O bloco `forced_turn` do `editorial_engine.py` agora aplica janelas BRT rÃ­gidas antes de permitir a geraÃ§Ã£o, mesmo quando invocado com `--turn`. As janelas sÃ£o: Morning `< 14:00 BRT`, Coffee `11:00â€“16:30 BRT`, Evening `>= 17:30 BRT`. ExecuÃ§Ãµes fora dessas janelas sÃ£o bloqueadas com log de aviso explÃ­cito ("O mercado B3 ainda estÃ¡ ABERTO. Abortando.").
    2. **SeparaÃ§Ã£o de ValidaÃ§Ãµes:** A checagem de existÃªncia (`should_generate()`) e a checagem temporal foram desacopladas em verificaÃ§Ãµes independentes, com mensagens de log distintas para cada cenÃ¡rio (turno jÃ¡ existente vs. fora da janela).
    3. **Limpeza de Dados InvÃ¡lidos:** O artigo de Resumo do Dia fabricado prematuramente foi expurgado do `editorial_feed.json` e o campo resetado para `null`, garantindo que o cron das 19:22 BRT gere o conteÃºdo legÃ­timo com dados reais de fechamento.

### ADR-057: Bypass de Cloudflare com TLS Impersonation no Radar Engine (v76.1)
*   **Data:** 25 de Maio de 2026
*   **Problema:** O bloqueio da CDN Cloudflare da Investing.com aos servidores da nuvem do GitHub Actions passou a impedir a execuÃ§Ã£o do Fallback de extraÃ§Ã£o via `requests.get` do Radar de Eventos, congelando o painel de forma silenciosa na produÃ§Ã£o, dado o acionamento do Protocolo Nuclear Safety. Paralelamente, os crÃ©ditos da API paga Firecrawl haviam se esgotado.
*   **DecisÃ£o Exclusiva:** 
    1. **Bypass TLS Impersonation:** SubstituiÃ§Ã£o total da biblioteca `requests` pelo mÃ³dulo `curl_cffi`, que falsifica o *fingerprint* TLS de conexÃµes, camuflando o MÃ³dulo do Radar na nuvem do GitHub como se fosse um navegador Google Chrome v120 humano, eliminando integralmente os `Error 403 Forbidden` impostos pelas defesas anti-bot do Cloudflare.
    2. **Autonomia (DeepSeek PrimÃ¡rio):** EliminaÃ§Ã£o completa da API paga Firecrawl (`firecrawl-py`) do script. O MÃ³dulo de ExtraÃ§Ã£o Base passa a ser soberanamente operado pelo *DeepSeek Reasoner Core* injetando JSON perfeitamente a partir do HTML obtido pela burla do TLS. ReduÃ§Ã£o do custo financeiro do motor para **zero**.

### ADR-058: Hardening de DependÃªncias e CDN Pinning no Front-End e CI/CD (v76.1)
*   **Data:** 25 de Maio de 2026
*   **Problema:** DependÃªncias crÃ­ticas do Front-End (Chart.js e Phosphor Icons) e mÃ³dulos do GitHub Actions (`actions/setup-python@v4`) encontravam-se nÃ£o versionadas (*latest* dinÃ¢mico), colocando a interface sob o risco de interrupÃ§Ãµes visuais sÃºbitas decorrentes de *breaking changes* upstream por parte dos desenvolvedores primÃ¡rios.
*   **DecisÃ£o Exclusiva:** 
    1. **Versionamento Estrito em CDN (Pinning):** FixaÃ§Ã£o compulsÃ³ria do pacote Phosphor Icons na versÃ£o `@2.1.1` e do mÃ³dulo grÃ¡fico Chart.js na `@4.4.2` diretamente nas meta-tags `<script src>` do HTML de toda a plataforma (Nuclear Fix).
    2. **PadronizaÃ§Ã£o na Nuvem:** Todas as chaves `setup-python` dos robÃ´s *GitHub Actions* da esteira CI/CD foram updated compulsoriamente para a arquitetura `@v5`. AtualizaÃ§Ã£o do motor OpenAI para a branch `v2.38.0`.

### ADR-059: RemoÃ§Ã£o de DependÃªncia Residual e EstabilizaÃ§Ã£o de Nuvem (v76.2)
*   **Data:** 25 de Maio de 2026
*   **Problema:** O workflow do *Coffee Break* no GitHub Actions quebrou cronicamente com o erro `ModuleNotFoundError: No module named 'firecrawl'`. Isso ocorreu devido Ã  presenÃ§a de um import legado (`from firecrawl import FirecrawlApp`) em `editorial_engine.py`, herdado de antes do desacoplamento da API em v75.0, enquanto o pacote jÃ¡ nÃ£o fazia mais parte do `requirements.txt`.
*   **DecisÃ£o Exclusiva:**
    1. **ExpulsÃ£o Total do Firecrawl:** EliminaÃ§Ã£o imediata e cirÃºrgica de todos os imports e validaÃ§Ãµes da `FIRECRAWL_API_KEY` do cabeÃ§alho do `editorial_engine.py`, restabelecendo o alinhamento com a arquitetura de custo zero da plataforma.
    2. **MitigaÃ§Ã£o Compartilhada:** A correÃ§Ã£o foi validada de forma retroativa, blindando a inicializaÃ§Ã£o de todos os turnos da plataforma (*Morning Call*, *Coffee Break* e *Resumo do Dia*) simultaneamente contra erros de compilaÃ§Ã£o/importaÃ§Ã£o de bibliotecas no GitHub Actions.

### ADR-060: SeparaÃ§Ã£o Temporal Anti-ColisÃ£o de Crons Editoriais (v77.0)
*   **Data:** 26 de Maio de 2026
*   **Problema:** O Coffee Break nÃ£o foi gerado automaticamente em 26/05/2026. A causa raiz Ã© uma **colisÃ£o de crons**: o Morning Call (cron `12:47 UTC` = 09:47 BRT) sofre atrasos crÃ´nicos na fila do GitHub Actions (documentados nos ADRs 051 e 053), executando frequentemente Ã s ~13:00â€“13:30 BRT. O Coffee Break (cron `16:37 UTC` = 13:37 BRT) tentava disparar apenas **6 minutos** depois, sendo bloqueado pelo grupo de concorrÃªncia `editorial-deploy` (`cancel-in-progress: false`). O Coffee ficava enfileirado aguardando o Morning terminar, e em muitos casos o run expirava na fila, nunca gerando conteÃºdo. A tela do site exibia "Sincronizando..." por todo o perÃ­odo da tarde.
*   **DecisÃ£o Exclusiva:**
    1. **SeparaÃ§Ã£o Temporal Definitiva:** O cron do `editorial-coffee.yml` foi movido de `16:37 UTC` (13:37 BRT) para **`18:07 UTC` (15:07 BRT)**, criando uma separaÃ§Ã£o mÃ­nima de **+5h20m** em relaÃ§Ã£o ao Morning Call. Mesmo com atrasos de atÃ© 4 horas na fila do GitHub Actions, os dois workflows nunca mais colidirÃ£o. O novo horÃ¡rio ainda respeita a janela temporal do ADR-056 (Coffee: 11:00â€“16:30 BRT).
    2. **Protocolo de ContingÃªncia Executado (ADR-051):** O Coffee Break de hoje foi restaurado via execuÃ§Ã£o local (`update_market_data.py` + `editorial_engine.py --turn coffee` + `auto_versioning.py`) seguido de commit/push direto para forÃ§ar deploy imediato na CDN Edge da Vercel.

### ADR-061: Blindagem Anti-Conflito de Rebase nos Workflows Editoriais (v78.0)
*   **Data:** 27 de Maio de 2026
*   **Problema:** Coffee Break e Resumo do Dia falhavam cronicamente de forma silenciosa. O site exibia "Carregando Coffee Break..." mesmo com a cron disparando com sucesso. A causa raiz foi identificada: o `auto_versioning.py` estava presente nos 3 workflows editoriais **e** no `atualizar_mercado_hg.yml` (a cada 15 min). Ambos incrementavam o parÃ¢metro `?v=XX` na **mesma linha** do `index.html`, gerando um conflito de rebase silencioso. O `editorial_feed.json` era gerado corretamente em memÃ³ria, mas o `git push` falhava â€” o conteÃºdo era descartado junto com o runner efÃªmero. Nenhum erro era visÃ­vel no log superficial, pois o `git commit` usava `|| echo "No changes to commit"`.
*   **DecisÃ£o Exclusiva:**
    1. **RemoÃ§Ã£o do `auto_versioning.py`:** Expurgado dos 3 workflows editoriais (`editorial-morning.yml`, `editorial-coffee.yml`, `editorial-evening.yml`). O `atualizar_mercado_hg.yml` jÃ¡ cuida do cache-busting a cada 15 min â€” manter nos editoriais era redundÃ¢ncia perigosa.
    2. **Janela legado extendida (ADR-061):** Coffee Break modo legado (sem `--turn`): de `< 16:30 BRT` para `< 20:00 BRT`, absorvendo atrasos extremos de fila para execuÃ§Ãµes manuais de contingÃªncia.

### ADR-062: CorreÃ§Ã£o Definitiva do Anti-Conflict Push (v78.1)
*   **Data:** 28 de Maio de 2026
*   **Problema:** A tentativa de realizar `git pull --rebase` antes do commit (tÃ¡tica antiga da ADR-061) falhou catastroficamente (`cannot pull with rebase: You have unstaged changes`) porque os scripts geradores de conteÃºdo modificam arquivos auxiliares (como `hg.json`) em tempo de execuÃ§Ã£o, bloqueando o Git de puxar atualizaÃ§Ãµes remotas.
*   **DecisÃ£o Exclusiva:** 
    1. AdoÃ§Ã£o da **Commit-First Strategy**: Adicionar e comitar isoladamente o arquivo alvo (ex: `editorial_feed.json`).
    2. **Descarte de ResÃ­duos**: ExecuÃ§Ã£o obrigatÃ³ria de `git checkout -- .` e `git clean -fd` para destruir quaisquer outros arquivos nÃ£o-commitados gerados pelos scripts.
    3. **Pull Seguro**: Com a "Ã¡rea de trabalho" limpa, o `git pull --rebase` Ã© executado com 100% de garantia de sucesso, seguido do push final.
    4. **Protocolo de ContingÃªncia Atualizado**: O fluxo manual agora tambÃ©m deve realizar commit do arquivo isolado antes de expurgar restos locais e realizar pull rebase.

---
## ðŸ–‹ï¸ Assinatura de Compromisso
Este Ã© o meu fluxo de trabalho. A partir de agora, o projeto **Trilha dos Juros** serÃ¡ construÃ­do estritamente sobre bases sÃ³lidas, Cloud Edge de primeiro mundo, seguras e premium. Nada passa sem o selo de qualidade sÃªnior.
*DocumentaÃ§Ã£o Auditada em 28/05/2026 â€” Milestone: CorreÃ§Ã£o Definitiva do Anti-Conflict Push v78.1 (ADR-062).*



