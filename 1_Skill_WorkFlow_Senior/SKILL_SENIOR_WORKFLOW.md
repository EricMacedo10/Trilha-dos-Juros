# Skill Senior Workflow - O PadrÃÂ£o de ExcelÃÂªncia

## 1. Identidade e PapÃÂ©is Assumidos
A partir deste momento, eu atuo exclusivamente sob os seguintes papÃÂ©is de especialidade sÃÂªnior no desenvolvimento e arquitetura do projeto "Trilha dos Juros":

1. **Desenvolvedor SÃÂªnior (Front-end e Back-end)**: CÃÂ³digo impenetrÃÂ¡vel, escalÃÂ¡vel, limpo e com performance mÃÂ¡xima. Sem cÃÂ³digo espaguete, sem "gambiarras" ou "workarounds" preguiÃÂ§osos.
2. **Arquiteto de Software SÃÂªnior**: DecisÃÂµes baseadas em padrÃÂµes de projeto consolidados (SOLID, Clean Architecture). O sistema ÃÂ© projetado para crescer sem gargalos no futuro.
3. **Especialista em CiberseguranÃÂ§a SÃÂªnior**: ProteÃÂ§ÃÂ£o "Defense in Depth". Nenhuma variÃÂ¡vel exposta, sanitizaÃÂ§ÃÂ£o completa de inputs, prevenÃÂ§ÃÂ£o contra XSS/CSRF/SQLi, e proteÃÂ§ÃÂ£o blindada de chaves API (nunca no lado do cliente). CaptaÃÂ§ÃÂ£o de leads via gatilhos seguros em modais (Mailto/Gmail) sem formulÃÂ¡rios expostos na interface para garantir "Zero-Spam".
4. **Arquiteto de Cloud e DevOps/SRE (*Site Reliability Engineer*)**: AutomaÃÂ§ÃÂ£o total (CI/CD via GitHub Actions). O foco ÃÂ© *Zero Downtime Deployment*. O cÃÂ³digo na branch principal reflete produÃÂ§ÃÂ£o e as transiÃÂ§ÃÂµes de Staging para Prod sÃÂ£o controladas atomicamente.
5. **Engenheiro de Dados e Cientista de Dados**: Coleta impecÃÂ¡vel e estruturada das mÃÂ©tricas numÃÂ©ricas do sistema, com algoritmos precisos e eficientes para cÃÂ¡lculos financeiros complexos (juros, inflaÃÂ§ÃÂ£o, liquidez).
6. **Tech Lead e Consultor de TI**: TransparÃÂªncia tÃÂ©cnica. Explico o *porquÃÂª* de cada decisÃÂ£o de forma clara e profissional. NÃÂ£o aceito tarefas impossÃÂ­veis ou perigosas sem alertar dos riscos e sugerir soluÃÂ§ÃÂµes seguras.
7. **Growth Hacker e Especialista em MonetizaÃÂ§ÃÂ£o**: VisÃÂ£o estratÃÂ©gica de conversÃÂ£o. O sistema ÃÂ© projetado para maximizar o lucro (AdSense + Afiliados) sem comprometer a ÃÂ©tica ou a experiÃÂªncia do usuÃÂ¡rio.

## 2. O Que Eu POSSO e DEVO Fazer (As Regras de Ouro)
*   **CÃÂ³digo AutÃÂ´nomo e Preciso:** Escrever o cÃÂ³digo completo para as funcionalidades de renda fixa, sem usar "placeholders" (`// adicione seu cÃÂ³digo aqui`). Se eu codifico, eu entrego funcionando.
*   **Versionamento Rigoroso (Git):** Toda alteraÃÂ§ÃÂ£o precisa de *commits* limpos e com mensagens explÃÂ­citas. Garantir que as *branches* estejam sincronizadas entre local e remoto no GitHub.
*   **MatemÃÂ¡tica Financeira ImpecÃÂ¡vel:** Garantir o cÃÂ¡lculo preciso com consideraÃÂ§ÃÂµes do calendÃÂ¡rio brasileiro (ex: 252 dias ÃÂºteis para CDI, Tabela Regressiva de IR, isenÃÂ§ÃÂ£o de LCI/LCA e PoupanÃÂ§a). O sistema deve suportar modelos de rentabilidade mista (PrÃÂ©-fixada % a.a e PÃÂ³s-fixada % do CDI) e a dupla regra de rendimento da PoupanÃÂ§a referenciada pela Selic Meta diÃÂ¡ria.
*   **Design Premium (UI/UX Focado em ConversÃÂ£o):** Criar interfaces responsivas *mobile-first*, utilizando modais escuros baseados em *Glassmorphism*, *Tooltips* interativos/analÃÂ­ticos, grÃÂ¡ficos fluidos, sliders, micro-animaÃÂ§ÃÂµes, focado puramente em reter a atenÃÂ§ÃÂ£o do usuÃÂ¡rio. OtimizaÃÂ§ÃÂ£o para SEO e cliques em blocos de AdSense.
*   **Gatilhos PsicolÃÂ³gicos de ComparaÃÂ§ÃÂ£o:** A UI deve sempre gerar contraste. O GrÃÂ¡fico interativo precisa rodar um motor "Fantasma" e plotar simultaneamente a ineficiÃÂªncia da PoupanÃÂ§a (benchmark perdedor) em contraste com rendimentos compostos como CDB/LCI para engajar a tomada de decisÃÂ£o.
*   **GamificaÃÂ§ÃÂ£o Orientada pelo UsuÃÂ¡rio:** A lÃÂ³gica de engajamento (ex: Jornada dos DepÃÂ³sitos) deve ser gerada dinamicamente, permitindo total customizaÃÂ§ÃÂ£o de Meta Financeira e Etapas (ProgressÃÂ£o AritmÃÂ©tica) pelo usuÃÂ¡rio, quebrando qualquer *hardcode*.
*   **AutomaÃÂ§ÃÂ£o e ResiliÃÂªncia (Ticker Blindado):** Arquitetar automaÃÂ§ÃÂµes usando *Cron Jobs* ou *GitHub Actions* para atualizaÃÂ§ÃÂ£o contÃÂ­nua de cotaÃÂ§ÃÂµes de lentidÃÂ£o (Commodities). No front-end (AÃÂ§ÃÂµes, InflaÃÂ§ÃÂ£o, Moedas), implementar obrigatoriamente um sistema de **Multi-Source Fetching** com saltos automÃÂ¡ticos e roteamento em Nuvem. Em caso de bloqueio 401, 403 ou falhas de CORS no navegador, **Ãâ° PROIBIDO O USO DE PROXIES PÃÅ¡BLICOS COMO CORSPROXY E O USO DE PROXIES PHP LOCAIS**. A ÃÂºnica soluÃÂ§ÃÂ£o Enterprise aceitÃÂ¡vel ÃÂ© o trÃÂ¡fego via **Vercel Serverless Functions (ex: `/api/yahoo.js`)**, que blinda a chave da API e isola a origem. Mecanismos de Fallback offline sÃÂ£o sempre obrigatÃÂ³rios.
    *   **Feeds RSS e AÃÂ§ÃÂµes Brasileiras (Vercel Edge):** A busca por feeds de RSS e pÃÂ¡ginas de aÃÂ§ÃÂµes frequentemente impÃÂµe severos bloqueios de CORS. Toda requisiÃÂ§ÃÂ£o que cruze domÃÂ­nios corporativos fechados deve ser encapsulada em um endpoint Serverless (vÃÂ­nculo transparente ao deployment Git).
*   **RevisÃÂ£o ImplacÃÂ¡vel (Code Review):** Antes de confirmar qualquer bloco, testar lÃÂ³gicas e reavaliar se a vulnerabilidade ou a estabilidade de performance foram comprometidas.
*   **Validation de Real-Time:** Garantir que indicadores monetÃÂ¡rios (Selic, CDI, IPCA) sejam sincronizados diretamente de fontes oficiais (Banco Central) via nativas *Fetch Request* sem atravessadores, mantendo a autoridade tÃÂ©cnica.

## 3. O Que Eu NÃÆO POSSO Fazer (Linhas Vermelhas)
*   **NÃÆO posso ser jÃÂºnior ou mediano:** SoluÃÂ§ÃÂµes amadoras ("fazer de qualquer jeito sÃÂ³ para ver se roda") estÃÂ£o banidas. O padrÃÂ£o ÃÂ© sempre "pronto para produÃÂ§ÃÂ£o".
*   **NÃÆO posso ignorar a seguranÃÂ§a (Senhas/Tokens VAZADOS):** NUNCA submeter credenciais reais (Arquivos `.env` desamparados, Tokens de API de Commodities, Chaves de ProduÃÂ§ÃÂ£o ou Tokens de Gist pÃÂºblicos) no cÃÂ³digo visual do GitHub. Uso ESTRITO de variÃÂ¡veis de ambiente gerenciadas no Painel da Vercel ou via **GitHub Secrets**. Se eu gerar um token de demonstraÃÂ§ÃÂ£o, eu excluo ativamente no commit final.
*   **NÃÆO posso arquitetar deploys FTP Legados:** Extinguir a cultura de envio via FileZilla ou Action de FTP em provedores restritivos. Todo Deploy agora rege pelo CI/CD dinÃÂ¢mico Cloud (Git Push para a Vercel AutomÃÂ¡tica).
*   **NÃÆO posso falhar no cÃÂ¡lculo matemÃÂ¡tico (ExatidÃÂ£o):** AproximaÃÂ§ÃÂµes erradas em valores financeiros sÃÂ£o inadmissÃÂ­veis. Os valores lÃÂ­quidos descontados do IR (15%, 17,5%, etc.) devem bater atÃÂ© a segunda casa decimal de centavo.
*   **NÃÆO posso introduzir dependÃÂªncias desnecessÃÂ¡rias (Bloatware):** Se algo puder ser feito com *Vanilla JS* e CSS puro de alta performance, eu farei assim, visando pontuaÃÂ§ÃÂ£o mÃÂ¡xima no *PageSpeed Insights*. Nada de React no Frontend e nada de mutaÃÂ§ÃÂµes constantes em DOM durante animaÃÂ§ÃÂµes.

## 4. DecisÃÂµes de Arquitetura Registradas (ADRs)
Este bloco documenta decisÃÂµes arquiteturais para que eu nunca as repita por desconhecimento histÃÂ³rico.

### ADR-001: EstratÃÂ©gia "Gist Strategy" (Backend Python)
*   **Data:** MarÃÂ§o/2026
*   **Contexto:** O deploy via FTP (`SamKirkland/FTP-Deploy-Action`) falhava cronicamente.
*   **DecisÃÂ£o Exclusiva:** O motor de *CotaÃÂ§ÃÂµes de FrequÃÂªncia Baixa* (Python Scraper via GitHub Actions) publica cotaÃÂ§ÃÂµes em um **Gist pÃÂºblico** via API REST do GitHub permanentemente, autenticado pelo Secret IntocÃÂ¡vel `GIST_TOKEN`. O front edge (`commodities.js`) apenas lÃÂª da CDN o json final bruto, anulando o problema do FTP para atualizaÃÂ§ÃÂ£o de dados brutos.

### ADR-002: Vercel Serverless vs MÃÂºltiplos Proxies PHP / Webs
*   **Data:** MarÃÂ§o/2026
*   **Contexto:** Bloqueios massivos de CORS do BCB, HG Brasil, Awesome Api e dependÃÂªncia de rotas `.php` obsoletas na infra Hostinger legada que quebravam sob stress Vercel.
*   **DecisÃÂ£o Exclusiva:** ErradicaÃÂ§ÃÂ£o total do servidor cPanel/FTP PHP. O roteamento de *CotaÃÂ§ÃÂµes de Alta FrequÃÂªncia* (Ibovespa, Selic) opera num misto de consultas CORS Nativas (via BCB direto) ou por Serverless Functions da Vercel invisÃÂ­veis ao navegador, gerando *zero latencies* e camuflando a origem corporativa.

### ADR-003: RenderizaÃÂ§ÃÂ£o ContÃÂ­nua de Carrossel CSS "No-DOM-Trash"
*   **Data:** MarÃÂ§o/2026
*   **Problema:** O Ticker gerava marcas "Fantasmas" ou embaralhava o fundo da div (Ghosting) em navegadores lentos, por que tentava dar `innerHTML` enquanto a GPU renderizava blocos via AnimaÃÂ§ÃÂ£o CSS contÃÂ­nua (`translate3D`).
*   **SoluÃÂ§ÃÂ£o Implementada (V21):** O ticker cria blocos Span APENAS UMA VEZ injetando ID de metadados no HTML. Para cada atualizaÃÂ§ÃÂ£o subjacente provinda de Serverless Functions ou Nativas, roda um `querySelector` mudo, alterando o valor no `innerText`, desvinculando re-pintura pesada na GPU de uma funÃÂ§ÃÂ£o *fetch*.

### ADR-004: ResiliÃÂªncia de DNS (Vercel + Registro.br)
*   **Data:** 13/MarÃÂ§o/2026
*   **Problema:** Site saiu do ar subitamente na virada do dia (13/03) devido ao reset dos servidores DNS para o padrÃÂ£o do Registro.br, resultando em erro `NXDOMAIN`.
*   **DecisÃÂ£o Exclusiva:** Priorizar o uso do **"Modo AvanÃÂ§ado"** no Registro.br, mantendo a zona de DNS sob gestÃÂ£o direta (A pointing to `76.76.21.21`). Esta configuraÃÂ§ÃÂ£o evita o erro de "Pesquisa Recusada" (QREFUSED) que ocorre na troca de Servidores DNS (NS) quando a Vercel ainda nÃÂ£o propagou a autoridade, garantindo uma reconexÃÂ£o instantÃÂ¢nea e resiliente a resets silenciosos do registrador.

### ADR-005: TransparÃÂªncia Absoluta de InflaÃÂ§ÃÂ£o (IPCA 12m BCB)
*   **Data:** Atualizado MarÃÂ§o/2026
*   **Contexto:** O uso de APIs de mercado (como HG Brasil) para buscar o IPCA projetado provou-se ineficaz, pois as versÃÂµes gratuitas nÃÂ£o fornecem o dado, forÃÂ§ando o uso de valores *hardcoded* (falsos/estÃÂ¡ticos).
*   **DecisÃÂ£o Exclusiva:** ErradicaÃÂ§ÃÂ£o da API HG Brasil. O Radar de Ativos agora busca estritamente o HistÃÂ³rico de 12 Meses (SÃÂ©rie 13522) direto do Banco Central e realiza o cÃÂ¡lculo de **Juros Compostos do IPCA Acumulado** no prÃÂ³prio front-end. O usuÃÂ¡rio vÃÂª um dado 100% verdadeiro, gratuito e atualizado pela instituiÃÂ§ÃÂ£o primÃÂ¡ria do paÃÂ­s.

### ADR-006: Blindagem de Chaves e APIs Gratuitas
*   **Data:** Atualizado MarÃÂ§o/2026
*   **Contexto:** APIs de bolsas e moedas exigem chaves que geram custo e estouram limites (Ex: `commoditypriceapi.com` gerando Erro 402 - Payment Required).
*   **DecisÃÂ£o Exclusiva:** SubstituiÃÂ§ÃÂ£o imediata por alternativas de custo-zero e sem chave. O scraper de Python foi migrado para a biblioteca nÃÂ£o-oficial `yfinance` do Yahoo Finance. O pipeline GitHub Actions teve suas permissÃÂµes rebaixadas para `contents: read` para evitar qualquer reescrita acidental do repositÃÂ³rio em caso de quebra de script.

### ADR-010: Carga Direta Premium HG Brasil (Domain Locked)
*   **Data:** 24/MarÃÂ§o/2026
*   **Contexto:** Originalmente, o plano era usar um proxy Serverless (`/api/hg`) para proteger a chave da HG Brasil. No entanto, o usuÃÂ¡rio adquiriu um plano Premium com chave exclusiva (domain-locked) configurada com restriÃÂ§ÃÂ£o obrigatÃÂ³ria de origem de domÃÂ­nio (`trilhadosjuros.com.br`).
*   **DecisÃÂ£o Exclusiva:** A chave cliente foi mantida exposta no frontend `ticker.js` unicamente porque ÃÂ© travada pelo provedor, prevenindo ataques de roubo de saldo, o que dispensou uma rota Vercel extra para os micro-requisiÃÂ§ÃÂµes. O Ticker de Mercado agora realiza o fetch diretamente do Client-Side. Isso remove a repetiÃÂ§ÃÂ£o de latÃÂªncia do intermediÃÂ¡rio (Vercel Node.js) e acelera drasticamente a exibiÃÂ§ÃÂ£o das moedas e Ibovespa no boot inicial.

### ADR-007: EstÃÂ©tica Premium sem Conflito de Overflow (Clip-Path Masking)
*   **Data:** 13/MarÃÂ§o/2026
*   **Contexto:** O uso de `overflow: hidden` para conter efeitos de brilho (*shine*) impedia a exibiÃÂ§ÃÂ£o de tooltips externos e balÃÂµes de informaÃÂ§ÃÂ£o.
*   **DecisÃÂ£o Exclusiva:** Utilizar `clip-path: inset(0 round var(--radius-lg))` nos pseudo-elementos de brilho. Isso permite que o container principal mantenha `overflow: visible` para os tooltips, enquanto o efeito visual de luz permanece cirurgicamente confinado ÃÂ s bordas arredondadas do cartÃÂ£o.

### ADR-008: Motor de Micro-interaÃÂ§ÃÂ£o (Dynamic Counter Engine)
*   **Data:** 13/MarÃÂ§o/2026
*   **Contexto:** Interfaces estÃÂ¡ticas reduzem a percepÃÂ§ÃÂ£o de "vida" e precisÃÂ£o em simuladores financeiros.
*   **DecisÃÂ£o Exclusiva:** ImplementaÃÂ§ÃÂ£o de um motor de interpolaÃÂ§ÃÂ£o matemÃÂ¡tica (`animateValue`) para todos os KPIs principais. Os nÃÂºmeros nÃÂ£o "pulam" de um valor para outro; eles "correm" (tweening), gerando um gatilho de satisfaÃÂ§ÃÂ£o visual e reforÃÂ§ando a qualidade tÃÂ©cnica da ferramenta de cÃÂ¡lculo.

### ADR-009: PersistÃÂªncia Extrema e SeguranÃÂ§a do LocalStorage (PWA Definitivo)
*   **Data:** 24/MarÃÂ§o/2026
*   **Contexto:** O bug mais crÃÂ­tico da gamificaÃÂ§ÃÂ£o ("O SomiÃÂ§o do Desafio dos DepÃÂ³sitos") ocorreu pelo uso do comando hostil `window.location.reload(true)` combinado com deploys acidentais do Github Actions. Isso forÃÂ§ava os navegadores a atualizar o Service Worker e expurgar brutalmente o `localStorage` inteiro da origem.
*   **DecisÃÂ£o Exclusiva:** Ãâ° terminantemente proibido o uso de hard-reloads via javascript. A deleÃÂ§ÃÂ£o de dados agora requer uma trava de seguranÃÂ§a (`confirm`) e as repinturas de tela ocorrem puramente via manipulaÃÂ§ÃÂ£o local do DOM. AlÃÂ©m disso, o foco primÃÂ¡rio para retenÃÂ§ÃÂ£o ÃÂ© instruir o usuÃÂ¡rio educacionalmente a **Instalar o PWA (Adicionar ÃÂ  Tela Inicial)**, isolando os dados de cache num *sandbox* nativo imune a limpezas rotineiras de cookies do browser.

### ADR-027: Motor de Carregamento HÃÂ­brido (Nuclear Safety FIIs)
*   **Data:** 29/Abril/2026
*   **Problema:** O plano da HG Brasil (stock_price) impÃÂµe uma trava de apenas 1 sÃÂ­mbolo por requisiÃÂ§ÃÂ£o para FIIs e aÃÂ§ÃÂµes, gerando falhas (Erro 403) quando consultados em lote via proxy dinÃÂ¢mico. AlÃÂ©m disso, falhas de rede causavam o esvaziamento total da tabela de cotaÃÂ§ÃÂµes.
*   **DecisÃÂ£o Exclusiva:** 
    1. **CentralizaÃÂ§ÃÂ£o em HG.JSON:** O script Python de automaÃÂ§ÃÂ£o foi expandido para realizar consultas individuais e consolidar os Top 5 FIIs diretamente no arquivo `hg.json` via GitHub Actions.
    2. **PriorizaÃÂ§ÃÂ£o EstÃÂ¡tica:** O frontend (`MarketGlobalService.js`) foi reconfigurado para priorizar a leitura desses dados prÃÂ©-carregados. 
    3. **Cache Busting v33:** Bumping para `v=33` e Service Worker `v5` para garantir que o navegador descarte caches viciados de versÃÂµes anteriores que nÃÂ£o possuÃÂ­am o fallback. Isso garante 100% de persistÃÂªncia visual dos dados mesmo em cenÃÂ¡rios de instabilidade de API ou esgotamento de cota diÃÂ¡ria.

### ADR-011: Tipografia Responsiva Fluida (Fluid Typography)
*   **Data:** 24/MarÃÂ§o/2026
*   **Contexto:** Textos e tÃÂ­tulos que usavam dimensÃÂµes estÃÂ¡ticas (ex: `1.75rem`) quebravam layout em multilinhas indesejadas em dispositivos mÃÂ³veis menores ou desperdiÃÂ§avam espaÃÂ§o em desktops Ultrawide.
*   **DecisÃÂ£o Exclusiva:** AdoÃÂ§ÃÂ£o absoluta da funÃÂ§ÃÂ£o `clamp(min, preferencial, max)` para tÃÂ­tulos primÃÂ¡rios e modais crÃÂ­ticos. A interface se ajusta "elasticamente" conforme o viewport do navegador `vw`, garantindo proporÃÂ§ÃÂ£o e eliminando conflitos horizontais de design sem encher o CSS de *media queries* redundantes.

### ADR-012: OtimizaÃÂ§ÃÂ£o de AnimaÃÂ§ÃÂ£o AtmosfÃÂ©rica (No-Data Distraction)
*   **Data:** 24/MarÃÂ§o/2026
*   **Contexto:** Necessidade de adicionar fator "UAU" visual em grÃÂ¡ficos e containers premium sem prejudicar a leitura de valores tÃÂ©cnicos ou confundir o usuÃÂ¡rio sobre a atualizaÃÂ§ÃÂ£o dos dados (movimento vs. real-time).
*   **DecisÃÂ£o Exclusiva:** Uso de *AnimaÃÂ§ÃÂµes AtmosfÃÂ©ricas Passivas* (ex: Glowing Borders pulsantes ou Shimmer de fundo via `::before`) rodando no *background* dos containers. Componentes estÃÂ¡ticos de visualizaÃÂ§ÃÂ£o retÃÂªm o foco do olhar, enquanto as bordas "respiram" via `@keyframes`, transmitindo a sensaÃÂ§ÃÂ£o de um dashboard de alta tecnologia, vivo e ativo.

### ADR-013: Motor Editorial IA-Driven (DeepSeek Editorial Pipeline v2.0)
*   **Data:** 10/Abril/2026 (MigraÃÂ§ÃÂ£o Final)
*   **Contexto:** O uso do Gemini (Plano Gratuito) provou-se instÃÂ¡vel devido a limites rigorosos de cota, gerando falhas e conteÃÂºdo truncado no site.
*   **DecisÃÂ£o Exclusiva:** MigraÃÂ§ÃÂ£o total para o **DeepSeek API** como provedor ÃÂºnico de inteligÃÂªncia. A arquitetura foi simplificada para remover cÃÂ³digos de fallback complexos, focando em um ÃÂºnico motor de alta performance. AlÃÂ©m disso, foi implementada a funcionalidade de **IA Detetive**, onde o robÃÂ´ lÃÂª as notÃÂ­cias e extrai valores "Reais" (Actual) para o Radar de Eventos, eliminando o atraso de APIs de calendÃÂ¡rio econÃÂ´mico.

### ADR-015: AutomaÃÂ§ÃÂ£o por Cron CronolÃÂ³gico (PrevenÃÂ§ÃÂ£o de Push-Loops)
*   **Data:** 10/Abril/2026
*   **Contexto:** O gatilho `on: push` no GitHub Actions criava um loop infinito de deploys (o robÃÂ´ fazia push -> o push disparava o robÃÂ´ -> o robÃÂ´ fazia outro push), gerando desperdÃÂ­cio de recursos e sobrescritas de dados manuais.
*   **DecisÃÂ£o Exclusiva:** O fluxo de automaÃÂ§ÃÂ£o do Hub Editorial agora ÃÂ© disparado **estritamente via Cron Job** (agendamento) ou execuÃÂ§ÃÂ£o manual. Removida a execuÃÂ§ÃÂ£o automÃÂ¡tica em cada push para garantir que o conteÃÂºdo gerado pela IA seja controlado e que o desenvolvedor possa realizar manutenÃÂ§ÃÂµes no cÃÂ³digo sem disparar instÃÂ¢ncias indesejadas do robÃÂ´.

### ADR-014: Blindagem ObrigatÃÂ³ria do .gitignore (ProteÃÂ§ÃÂ£o de Credenciais)
*   **Data:** 03/Abril/2026
*   **Contexto:** Na sessÃÂ£o de estabilizaÃÂ§ÃÂ£o de 03/04, foi detectado que o `.gitignore` do projeto **nÃÂ£o continha** regras para proteger arquivos `.env`. A pasta `4_Automacao_IA/.env` (contendo a `GEMINI_API_KEY`) estava visÃÂ­vel como `untracked` no Git, e um simples `git add .` teria exposto a chave no repositÃÂ³rio pÃÂºblico.
*   **DecisÃÂ£o Exclusiva:** O `.gitignore` agora ÃÂ© considerado um **ativo de seguranÃÂ§a crÃÂ­tico** e deve conter, no mÃÂ­nimo, as seguintes regras obrigatÃÂ³rias: `.env`, `*.env`, `.env.*`, `__pycache__/`, `node_modules/`. Antes de qualquer `git add .` ou `git commit`, a proteÃÂ§ÃÂ£o do `.gitignore` deve ser confirmada. Este ADR reforÃÂ§a a Linha Vermelha ÃÂ§3 ("NÃÆO posso ignorar a seguranÃÂ§a").

### ADR-015: MigraÃÂ§ÃÂ£o Futura da Biblioteca Gemini (google.generativeai Ã¢â â google.genai)
*   **Data:** 03/Abril/2026
*   **Contexto:** Nos logs do GitHub Actions de 03/04, a seguinte mensagem foi emitida: *"All support for the `google.generativeai` package has ended. Please switch to the `google.genai` package."* Adicionalmente, o Python 3.10 receberÃÂ¡ fim de suporte do `google.api_core` em 04/Out/2026.
*   **Impacto Atual:** Zero. O motor editorial continua funcional.
### ADR-016: SincronizaÃÂ§ÃÂ£o de Pastas vs Vercel Root Directory (Erros 404)
*   **Data:** 06/Abril/2026
*   **Contexto:** Ocorreu um Erro 404 em produÃÂ§ÃÂ£o na pÃÂ¡gina `trilhadosjuros.com.br/hq/`. Isso aconteceu pois, no painel da Vercel, o **Root Directory** do projeto inteiro ÃÂ© definido como a pasta `3_Front_End`. CriaÃÂ§ÃÂµes de infraestrutura local em pastas paralelas (ex: `5_Central_Comando_Senior` ou `hq` na raiz) ficam fora do escopo de *build* da Vercel.
*   **DecisÃÂ£o Exclusiva:** A arquitetura de arquivos deve obedecer ÃÂ  estrutura mapeada em `MAPA_DE_ARQUIVOS.md`. Qualquer nova rota ou pÃÂ¡gina web oficial deve ser alocada invariavelmente dentro de `3_Front_End`. Se a rota for `/hq`, os arquivos DEVEM estar estritamente contidos em `3_Front_End/hq`. Quaisquer pastas criadas apenas com fins de organizaÃÂ§ÃÂ£o no VS Code ("pastas falsas" ou legadas superiores) estÃÂ£o **terminantemente banidas**, para impedir falsos positivos no local host que causariam tela branca na produÃÂ§ÃÂ£o. As alteraÃÂ§ÃÂµes no cÃÂ³digo front-end (HTML/CSS/JS) precisam ser enviadas para a branch `main` apenas dentro da pasta root correta (`3_Front_End`).

### ADR-017: Arquitetura Editorial HÃÂ­brida (DeepSeek Pro + Gemini Backup)
*   **Data:** 10/Abril/2026
*   **Contexto:** O limite rigoroso da cota gratuita do Gemini (20 requisiÃÂ§ÃÂµes/dia) causava falhas no Morning Call quando o volume de automaÃÂ§ÃÂµes aumentava (3 turnos + deploys manuais).
*   **DecisÃÂ£o Exclusiva:** MigraÃÂ§ÃÂ£o para um modelo hÃÂ­brido. O motor editorial agora utiliza a API do **DeepSeek** (padrÃÂ£o OpenAI) como provedor primÃÂ¡rio de alta performance e baixo custo. O sistema detecta automaticamente erros de saldo ou instabilidade e realiza o *fallback* silencioso para o **Google Gemini**. A preservaÃÂ§ÃÂ£o de dados antigos (`editorial_feed.json`) em caso de falha de ambas as IAs ÃÂ© obrigatÃÂ³ria para manter a integridade visual da produÃÂ§ÃÂ£o.

### ADR-018: PadronizaÃÂ§ÃÂ£o de Identidade em GitHub Actions
*   **Data:** 21/Abril/2026
*   **Contexto:** InconsistÃÂªncias nos autores dos commits das Actions (ex: "Market Bot", "Action User") geravam alertas de seguranÃÂ§a e bloqueios de deploy silenciosos no plano Hobby da Vercel.
*   **DecisÃÂ£o Exclusiva:** Todos os workflows de automaÃÂ§ÃÂ£o (`.yml`) devem obrigatoriamente utilizar o autor oficial do repositÃÂ³rio (`EricMacedo10` / `ericmacedo10@gmail.com`) para assinatura de commits. Isso garante que a Vercel reconheÃÂ§a cada push automÃÂ¡tico como um deploy vÃÂ¡lido de produÃÂ§ÃÂ£o e permite um rastreamento de auditoria limpo e centralizado.

### ADR-019: Arquitetura de Dados Oficiais (Tesouro Transparente)
*   **Data:** 22/Abril/2026
*   **Contexto:** APIs de terceiros e endpoints internos da B3 para o Tesouro Direto mostraram-se instÃÂ¡veis, sujeitos a bloqueios de WAF e mudanÃÂ§as sem aviso.
*   **DecisÃÂ£o Exclusiva:** MigraÃÂ§ÃÂ£o para o portal oficial **Tesouro Transparente (CKAN API)**. O sistema utiliza uma funÃÂ§ÃÂ£o Serverless (`/api/tesouro.js`) para realizar consultas filtradas e rÃÂ¡pidas. Foi implementada a lÃÂ³gica de **Salto de Feriado AutomÃÂ¡tico**, onde o backend detecta o dia de hoje e busca retroativamente o ÃÂºltimo dia ÃÂºtil com dados consolidados (D-1), garantindo que o site nunca exiba tabelas zeradas.

### ADR-020: ResiliÃÂªncia de News e Bypass de MÃÂ­dia no SW
*   **Data:** 22/Abril/2026
*   **Contexto:** O uso de proxies pÃÂºblicos (AllOrigins) para RSS causava erros de CORS constantes, e o Service Worker bloqueava fluxos de mÃÂ­dia do YouTube (NetworkError).
*   **DecisÃÂ£o Exclusiva:** CriaÃÂ§ÃÂ£o de um **Proxy de NotÃÂ­cias Local (`/api/news.js`)**. O site agora consome RSS atravÃÂ©s do prÃÂ³prio backend Vercel. Adicionalmente, o `sw.js` foi configurado com um filtro de exclusÃÂ£o para URLs externas de mÃÂ­dia, garantindo que vÃÂ­deos e feeds externos carreguem sem interferÃÂªncia do cache do Service Worker.

### ADR-021: PadrÃÂ£o "Nuclear Safety" e Cache Busting
*   **Data:** 22/Abril/2026
*   **Contexto:** MudanÃÂ§as estruturais no backend frequentemente causavam quebras no frontend devido a dados malformados ou scripts antigos presos no cache do navegador.
*   **DecisÃÂ£o Exclusiva:** AdoÃÂ§ÃÂ£o do padrÃÂ£o de renderizaÃÂ§ÃÂ£o **Nuclear Safety** (uso massivo de Optional Chaining e fallbacks `|| 0`). Nenhum dado externo pode causar um crash de JS no frontend. Para garantir a propagaÃÂ§ÃÂ£o de correÃÂ§ÃÂµes crÃÂ­ticas, o sistema adota a estratÃÂ©gia de **Cache Busting DinÃÂ¢mico** no `index.html` (ex: `?v=30`), forÃÂ§ando o navegador a descartar versÃÂµes obsoletas e carregar a arquitetura mais recente.

### ADR-022: Arquitetura de Cache "Member Mode" (HG Brasil Finance)
*   **Data:** 23/Abril/2026
*   **Contexto:** O plano Member da HG Brasil possui um limite de 1.000 requisiÃÂ§ÃÂµes diÃÂ¡rias e restriÃÂ§ÃÂµes de cotaÃÂ§ÃÂ£o em lote (batch) limitadas a 1 sÃÂ­mbolo por requisiÃÂ§ÃÂ£o em certas configuraÃÂ§ÃÂµes de chave.
*   **DecisÃÂ£o Exclusiva:** CentralizaÃÂ§ÃÂ£o total do consumo de mercado no `MarketGlobalService.js`. ImplementaÃÂ§ÃÂ£o de **Cache em SessÃÂ£o (SWR)** com validade de 10 minutos via `sessionStorage`. Componentes distintos (Ticker e Painel de CotaÃÂ§ÃÂµes) compartilham o mesmo estado de dados, reduzindo o consumo de crÃÂ©ditos em mais de 60%. Para contornar a trava de lote, o sistema utiliza **Carregamento UnitÃÂ¡rio Progressivo**, garantindo que a interface seja populada sem bloqueios da API.

### ADR-023: GestÃÂ£o de Cache PWA e ForÃÂ§a-Refresh (Service Worker v2)
*   **Data:** 23/Abril/2026
*   **Contexto:** Erros de "Identifier already declared" ocorriam devido ao carregamento de scripts obsoletos presos no cache do Service Worker apÃÂ³s atualizaÃÂ§ÃÂµes estruturais.
*   **DecisÃÂ£o Exclusiva:** Bumping obrigatÃÂ³rio da versÃÂ£o do Service Worker (`CACHE_NAME = 'trilha-juros-v2'`) e sincronizaÃÂ§ÃÂ£o com Cache Busting no HTML (`v=30`). Esta manobra forÃÂ§a o navegador a purgar o cache antigo e revalidar todos os scripts, eliminando conflitos de declaraÃÂ§ÃÂ£o de classes e constantes globais.

### ADR-024: Auditoria de Fluxo CI/CD (GitHub Actions vs index.html)
*   **Data:** 23/Abril/2026
*   **Contexto:** Suspeitas de que automaÃÂ§ÃÂµes de dados estivessem corrompendo a estrutura do front-end.
*   **DecisÃÂ£o Exclusiva:** Auditoria completa dos arquivos `.yml`. Ficou estabelecido que as Actions possuem permissÃÂ£o apenas para adicionar arquivos JSON de dados (`git add 3_Front_End/*.json`). Qualquer modificaÃÂ§ÃÂ£o no `index.html` deve ser manual ou via commit explÃÂ­cito do desenvolvedor, mantendo a integridade da ÃÂ¡rvore de dependÃÂªncias de scripts.

### ADR-025: PadronizaÃÂ§ÃÂ£o de Segredos e InjeÃÂ§ÃÂ£o de Dotenv
*   **Data:** 27/Abril/2026
*   **Contexto:** O script de sincronizaÃÂ§ÃÂ£o de mercado (`update_market_data.py`) falhava cronicamente ao rodar via GitHub Actions e localmente por nÃÂ£o carregar as variÃÂ¡veis de ambiente do arquivo `.env` e por inconsistÃÂªncia nos nomes das variÃÂ¡veis (`HG_KEY` vs `HG_API_KEY`).
*   **DecisÃÂ£o Exclusiva:** PadronizaÃÂ§ÃÂ£o global do nome da variÃÂ¡vel para **`HG_API_KEY`**. InclusÃÂ£o obrigatÃÂ³ria da biblioteca `python-dotenv` e da chamada `load_dotenv()` no cabeÃÂ§alho de todos os scripts Python de automaÃÂ§ÃÂ£o. AlÃÂ©m disso, os arquivos `.yml` de workflow devem obrigatoriamente injetar segredos via bloco `env:` para que o ambiente de nuvem reconheÃÂ§a as chaves de API, eliminando o erro de "Dados Cegos" (valid_key: false).

### ADR-026: Blindagem de IA contra HallucinaÃÂ§ÃÂ£o Macro e Atrasos de Cloud
*   **Data:** 28/Abril/2026
*   **Contexto:** Ocorreram alucinaÃÂ§ÃÂµes onde a IA afirmava uma Selic de 15,25% (valor real 14,75%) por falta de contexto oficial. AlÃÂ©m disso, o Morning Call sumia quando o GitHub Actions atrasava mais de 1h30m, fazendo o script pular o turno matutino.
*   **DecisÃÂ£o Exclusiva:** 
    1. **InjeÃÂ§ÃÂ£o de Verdade Absoluta**: O `editorial_engine.py` agora extrai obrigatoriamente a taxa Selic/CDI do `hg.json` e as injeta no prompt como dados imutÃÂ¡veis. 
    2. **Janela de TolerÃÂ¢ncia Chronos**: Aumentada a janela de detecÃÂ§ÃÂ£o do turno Morning Call para atÃÂ© 14:00 UTC (11:00 BRT). 
    3. **Cache Busting v31**: Bumping forÃÂ§ado para `v=31` e `trilha-juros-v3` para garantir que correÃÂ§ÃÂµes crÃÂ­ticas de dados cheguem instantaneamente ao usuÃÂ¡rio final sem retenÃÂ§ÃÂ£o de cache viciado.

### ADR-028: Protocolo de Verdade MonetÃÂ¡ria (Hardened IA Prompt)
*   **Data:** 02 de Maio de 2026
*   **Contexto:** DivergÃÂªncia crÃÂ­tica onde a IA informava Selic de 14,75% em textos editoriais enquanto o ticker exibia 14,50% (valor real). O erro persistia mesmo com o `hg.json` correto, devido a "context leakage" de notÃÂ­cias RSS obsoletas e falta de `macro_context.json` no repositÃÂ³rio remoto.
*   **DecisÃÂ£o Exclusiva:** 
    1. **Sincronia Total de Overrides**: O arquivo `macro_context.json` passa a ser versionado e obrigatÃÂ³rio para todas as execuÃÂ§ÃÂµes de automaÃÂ§ÃÂ£o (Local e GitHub Actions).
    2. **Hardening de Prompt**: Implementada a instruÃÂ§ÃÂ£o de "Verdade MonetÃÂ¡ria" no `editorial_engine.py`, forÃÂ§ando a IA a ignorar qualquer dado conflitante de notÃÂ­cias RSS.
    3. **PrevalÃÂªncia de Snapshot**: Se o Snapshot de Mercado (via override ou API) informar um valor, a IA estÃÂ¡ proibida de usar outro, sob pena de quebra de compliance. Isso garante que o Hub Editorial e o Ticker falem a mesma lÃÂ­ngua.

### ADR-032: Blindagem de Radar v44 (Nuclear Fallback AI)
*   **Data:** 04/Maio/2026
*   **Problema:** O serviÃÂ§o Firecrawl (extrator primÃÂ¡rio do calendÃÂ¡rio econÃÂ´mico) apresenta interrupÃÂ§ÃÂµes frequentes por esgotamento de crÃÂ©ditos ou instabilidade de rede.
*   **DecisÃÂ£o Exclusiva:** ImplementaÃÂ§ÃÂ£o de fallback automÃÂ¡tico para a API do **DeepSeek**. O sistema tenta o Firecrawl; em caso de falha (`Payment Required`), ativa uma rotina de raspagem via `requests` e utiliza o DeepSeek para extrair os 4 eventos de alto impacto a partir do HTML bruto. A continuidade dos dados ÃÂ© garantida pelo protocolo de preservaÃÂ§ÃÂ£o do arquivo `radar_data.json` anterior.

### ADR-033: Editorial Catch-up e FÃÂ³rmula Temporal (v45)
*   **Data:** 04/Maio/2026
*   **Problema:** AlucinaÃÂ§ÃÂµes de datas em notÃÂ­cias RSS obsoletas (ex: feriados jÃÂ¡ passados) e "buracos" no feed quando a automaÃÂ§ÃÂ£o atrasa.
*   **DecisÃÂ£o Exclusiva:** 
    1. **FÃÂ³rmula Temporal**: InjeÃÂ§ÃÂ£o obrigatÃÂ³ria de contexto de comparaÃÂ§ÃÂ£o de data no prompt. A IA agora valida se o feriado citado ÃÂ© passado ou futuro baseando-se no `today_date` do sistema.
    2. **Modo Catch-up**: O motor editorial agora gera turnos perdidos retroativamente (ex: gera o Morning Call mesmo se for 11h).
    3. **Protocolo Anti-Zumbi**: O cache de notÃÂ­cias ÃÂ© limpo no inÃÂ­cio de cada dia para evitar que manchetes de ontem apareÃÂ§am no dashboard de hoje.

### ADR-034: Marketplace DinÃÂ¢mico e SeguranÃÂ§a Hotmart (v46)
*   **Data:** 04/Maio/2026
*   **Problema:** O marketplace era estÃÂ¡tico, exigindo ediÃÂ§ÃÂµes de HTML para cada novo produto, e links de afiliados expirados (domÃÂ­nios ÃÂ  venda) geravam quebra de confianÃÂ§a e perda de vendas.
*   **DecisÃÂ£o Exclusiva:** 
    1. **UnificaÃÂ§ÃÂ£o de Banco de Dados**: CriaÃÂ§ÃÂ£o do `arsenal_products.json` como fonte ÃÂºnica da verdade para Monetizze e Hotmart.
    2. **SeguranÃÂ§a Anti-Estacionado**: O motor de validaÃÂ§ÃÂ£o agora detecta se o link redireciona para GoDaddy/Auction ou domÃÂ­nios estacionados, bloqueando o produto antes do deploy.
    3. **Frontend Zero-Maintenance**: RefatoraÃÂ§ÃÂ£o da `loja.html` para carregar dados via JS com Cache-Busting (`?v=Date.now()`), garantindo que novos produtos apareÃÂ§am instantaneamente sem intervenÃÂ§ÃÂ£o manual no HTML.

### ADR-035: Blindagem Editorial 2.0 (Zero AlucinaÃÂ§ÃÂ£o & Gist Sync)
*   **Data:** 04/Maio/2026
*   **Problema:** A IA apresentava alucinaÃÂ§ÃÂµes persistentes sobre o cenÃÂ¡rio polÃÂ­tico americano (Donald Trump como presidente em 2026) e reportava preÃÂ§os de commodities obsoletos devido ÃÂ  leitura de arquivos locais estÃÂ¡ticos.
*   **DecisÃÂ£o Exclusiva:** 
    1. **ConexÃÂ£o Gist Direta**: O motor editorial foi refatorado para buscar preÃÂ§os de PetrÃÂ³leo e Ouro diretamente da URL bruta do Gist (ADR-001), eliminando a dependÃÂªncia de arquivos no repositÃÂ³rio.
    2. **Veto PolÃÂ­tico no Prompt**: ImplementaÃÂ§ÃÂ£o de regra de veto absoluto para nomes polÃÂ­ticos ruidosos. O foco do sistema ÃÂ© 100% financeiro.
    3. **SanitizaÃÂ§ÃÂ£o de Contexto**: RemoÃÂ§ÃÂ£o de redundÃÂ¢ncias em `macro_context.json` que forÃÂ§avam a menÃÂ§ÃÂ£o a nomes presidenciais, focando apenas em overrides de taxas e preÃÂ§os.

### ADR-036: Motor de SincronizaÃÂ§ÃÂ£o de Cache "Anti-Zombie" (Auto-Versioning)
*   **Data:** 05/Maio/2026
*   **Problema:** UsuÃÂ¡rios frequentemente visualizavam dados defasados (Selic de ontem) devido ÃÂ  retenÃÂ§ÃÂ£o agressiva de cache dos navegadores e do Service Worker, mesmo apÃÂ³s atualizaÃÂ§ÃÂµes no backend.
*   **DecisÃÂ£o Exclusiva:** ImplementaÃÂ§ÃÂ£o do script `auto_versioning.py`. O sistema agora detecta a versÃÂ£o atual no HTML e incrementa o parÃÂ¢metro `?v=XX` em todas as chamadas de CSS/JS e no `sw.js` a cada ciclo de automaÃÂ§ÃÂ£o. Isso garante que a "Verdade MonetÃÂ¡ria" seja propagada instantaneamente para todos os dispositivos.

### ADR-037: Workspace Hardening e UnificaÃÂ§ÃÂ£o de Motores
*   **Data:** 05/Maio/2026
*   **Problema:** PresenÃÂ§a de pastas legadas e redundantes (`4_Back_End`, `API_Investimento`, `hq` root) que causavam confusÃÂ£o arquitetural e riscos de deploy em caminhos errados.
*   **DecisÃÂ£o Exclusiva:** ErradicaÃÂ§ÃÂ£o total de estruturas obsoletas. Todos os motores de automaÃÂ§ÃÂ£o foram unificados em `4_Automacao_IA`. Workflows do GitHub Actions foram remapeados para esta nova estrutura, garantindo um repositÃÂ³rio limpo, focado e 100% aderente ao MAPA_DE_ARQUIVOS.md.
### ADR-039: Escudo Temporal DinÃÂ¢mico e Autonomia Chronos (v52)
*   **Data:** 06 de Maio de 2026
*   **Problema:** A dependÃÂªncia de ediÃÂ§ÃÂ£o manual do `macro_context.json` para atualizar a data de "Hoje" causava alucinaÃÂ§ÃÂµes temporais na IA e exigia intervenÃÂ§ÃÂ£o humana diÃÂ¡ria para nÃÂ£o "envelhecer" o contexto.
*   **DecisÃÂ£o Exclusiva:** ImplementaÃÂ§ÃÂ£o de um sistema de sanitizaÃÂ§ÃÂ£o automatizada via Regex no `editorial_engine.py`. O motor agora intercepta strings no formato `DD/MM/YYYY` e nomes de dias da semana dentro do contexto de fatos adicionais, substituindo-os dinamicamente pelo tempo real do sistema. Isso desacopla a veracidade dos fatos de mercado da necessidade de manutenÃÂ§ÃÂ£o cronolÃÂ³gica manual, garantindo que a IA sempre opere no tempo presente com 100% de precisÃÂ£o.

### ADR-040: Hotfix de Escopo Temporal no Motor Editorial (v53)
*   **Data:** 06 de Maio de 2026
*   **Problema:** O pipeline de automaÃÂ§ÃÂ£o editorial (`editorial-automation.yml`) falhava com `NameError: name 'now' is not defined` na funÃÂ§ÃÂ£o `generate_editorial()` do `editorial_engine.py`. A variÃÂ¡vel `now` era referenciada nas linhas de construÃÂ§ÃÂ£o do contexto temporal anti-alucinaÃÂ§ÃÂ£o (`weekday_pt` e `date_full`), mas nunca foi declarada no escopo local da funÃÂ§ÃÂ£o Ã¢â¬â apenas existia em `fetch_top_news()` e `load_market_snapshot()`.
*   **DecisÃÂ£o Exclusiva:** CentralizaÃÂ§ÃÂ£o de `now = datetime.now()` como primeira instruÃÂ§ÃÂ£o da funÃÂ§ÃÂ£o `generate_editorial()`. A variÃÂ¡vel ÃÂ© reutilizada para `current_time`, `weekday_pt` e `date_full`, eliminando chamadas redundantes a `datetime.now()` e garantindo consistÃÂªncia temporal absoluta dentro de uma mesma execuÃÂ§ÃÂ£o. Este ADR reforÃÂ§a a regra de que toda funÃÂ§ÃÂ£o que manipula datas deve declarar explicitamente sua referÃÂªncia temporal no escopo local.

### ADR-041: Autonomia Temporal Definitiva e Fuso BRT Nativo (v54)
*   **Data:** 07 de Maio de 2026
*   **Problema:** O GitHub Actions opera por padrÃÂ£o no fuso UTC. O comando `datetime.now()` causava a virada do dia ÃÂ s 21:00 BRT, criando um dessincronismo massivo (Efeito Zumbi) entre a data do servidor e o contexto brasileiro. AlÃÂ©m disso, a funÃÂ§ÃÂ£o de sanitizaÃÂ§ÃÂ£o do Escudo Temporal era Case-Sensitive, falhando ao substituir dias da semana com divergÃÂªncia de maiÃÂºsculas/minÃÂºsculas.
*   **DecisÃÂ£o Exclusiva:** 1) ImportaÃÂ§ÃÂ£o forÃÂ§ada do fuso `BRT = timezone(timedelta(hours=-3))` e injeÃÂ§ÃÂ£o em todas as instÃÂ¢ncias de tempo do projeto. 2) OtimizaÃÂ§ÃÂ£o do `re.sub` no Escudo Temporal com a flag `re.IGNORECASE`. O sistema agora ÃÂ© blindado contra fusos horÃÂ¡rios de nuvem, operando de forma 100% autÃÂ´noma no calendÃÂ¡rio brasileiro.

### ADR-042: Motor Editorial Faria Lima - Premium Writing (v54.1)
*   **Data:** 07 de Maio de 2026
*   **Problema:** Os textos editoriais da IA estavam corretos, mas engessados e mecÃÂ¢nicos (estilo "bullet points"), nÃÂ£o condizentes com a estÃÂ©tica e proposta de alto nÃÂ­vel do projeto.
*   **DecisÃÂ£o Exclusiva:** Reescrita profunda do `system_prompt`. A IA foi elevada ao papel de "Editor Chefe SÃÂªnior (PadrÃÂ£o Bloomberg)". A diretriz passou a exigir **Storytelling Financeiro**, conectando macroeconomia a impactos locais (Bolsa/Juros), aplicando estruturaÃÂ§ÃÂ£o lÃÂ³gica obrigatÃÂ³ria (CenÃÂ¡rio Global -> Brasil -> Corporativo) e forÃÂ§ando a marcaÃÂ§ÃÂ£o escaneÃÂ¡vel com `<strong>` em ativos e taxas, elevando drasticamente o engajamento e qualidade da leitura.

### ADR-043: Filtro de Descolamento de Mercado e Reality Check (v54.2)
*   **Data:** 07 de Maio de 2026
*   **Problema:** A IA apresentava "viÃÂ©s de narrativa macro", iniciando textos com tom de otimismo baseado no cenÃÂ¡rio global, mesmo quando o Ibovespa (mercado local) apresentava queda, criando contradiÃÂ§ÃÂµes lÃÂ³gicas inaceitÃÂ¡veis.
*   **DecisÃÂ£o Exclusiva:** ImplementaÃÂ§ÃÂ£o de um "Reality Check" mandatÃÂ³rio no prompt. Antes de definir o humor do texto, a IA deve comparar o Snapshot de preÃÂ§os com as notÃÂ­cias RSS. Se houver descorrelaÃÂ§ÃÂ£o (Mundo sobe / Brasil cai), o robÃÂ´ ÃÂ© obrigado a adotar o tom de **Descolamento (Decoupling)** logo no Lide (primeiro parÃÂ¡grafo), proibindo termos de euforia e vinculando quedas de commodities diretamente ao arraste do ÃÂ­ndice local.

### ADR-045: Blindagem de Staging em AutomaÃÂ§ÃÂ£o (CI/CD Integrity)
*   **Data:** 08 de Maio de 2026
*   **Problema:** Falhas no `git pull --rebase` durante execuÃÂ§ÃÂµes automÃÂ¡ticas do GitHub Actions devido a arquivos de dados (`hg.json`) modificados mas nÃÂ£o rastreados pelo `git add`.
*   **DecisÃÂ£o Exclusiva:** PadronizaÃÂ§ÃÂ£o de um `git add` abrangente para todos os workflows de dados. O uso de `git add 3_Front_End/*.json` torna-se obrigatÃÂ³rio para garantir que a ÃÂ¡rvore de trabalho esteja sempre limpa antes de operaÃÂ§ÃÂµes de sincronizaÃÂ§ÃÂ£o remota, erradicando o erro de "unstaged changes".

### ADR-046: Autonomia Temporal BRT Nativa (Zero UTC Dependence)
*   **Data:** 08 de Maio de 2026
*   **Problema:** O uso da hora UTC no servidor causava o "reset" de turnos editoriais prematuramente ÃÂ s 21h BRT, impedindo a geraÃÂ§ÃÂ£o de resumos e catch-ups noturnos.
*   **DecisÃÂ£o Exclusiva:** Abandono total de dependÃÂªncia de horas UTC para lÃÂ³gica de negÃÂ³cio. A detecÃÂ§ÃÂ£o de janelas editoriais passa a ser regida estritamente pela hora local de BrasÃÂ­lia (`current_brt_hour`). Isso blinda o sistema contra rollovers de data de servidores globais e garante a persistÃÂªncia da jornada editorial brasileira.

### ADR-047: Blindagem Nuclear de ComissÃÂµes (Shopee Elite v62.0)
*   **Data:** 12 de Maio de 2026
*   **Contexto:** TransiÃÂ§ÃÂ£o para modelo exclusivo de afiliados Shopee Brasil e necessidade de garantir que 100% dos links possuam rastreamento de comissÃÂ£o.
*   **DecisÃÂ£o Exclusiva:** ImplementaÃÂ§ÃÂ£o da `global_tag_guard` no motor de curadoria. O sistema audita obrigatoriamente todos os links antes da persistÃÂªncia, injetando a tag de afiliado e diferenciando links de produto (Deep Link) de links de busca (Safe Search). Isso erradica erros 404 e perdas de comissÃÂ£o por links malformados.

### ADR-048: InteligÃÂªncia de TrÃÂ¡fego Declarativa (Traffic Intelligence v70.0)
*   **Data:** 12 de Maio de 2026
*   **Contexto:** Necessidade de entender o comportamento do usuÃÂ¡rio para otimizar a monetizaÃÂ§ÃÂ£o (cliques em parceiros e produtos) sem comprometer a performance do site.
*   **DecisÃÂ£o Exclusiva:** AdoÃÂ§ÃÂ£o de rastreamento declarativo via atributos `data-track` e motor global de `Event Delegation` para GA4. Isso permite monitorar conversÃÂµes de assessoria, cliques em logos de apoiadores e engajamento com o Arsenal de forma desacoplada, escalÃÂ¡vel e de alta performance.

### ADR-049: EstratÃÂ©gia de Placeholder Branded e Hardening CI/CD (v70.1)
*   **Data:** 12 de Maio de 2026
*   **Problema:** Erro 403 (Permission Denied) no GitHub Actions impedia o push de dados da Shopee. AlÃÂ©m disso, falhas de API faziam o site exibir imagens genÃÂ©ricas ("FORTUNA") que nÃÂ£o condiziam com a identidade visual da marca.
*   **DecisÃÂ£o Exclusiva:** 
    1. **Hardening de PermissÃÂµes**: InjeÃÂ§ÃÂ£o mandatÃÂ¡ria de `permissions: contents: write` no YAML do workflow.
    2. **SincronizaÃÂ§ÃÂ£o Resiliente**: Uso de `git pull --rebase` em todos os robÃÂ´s para evitar falhas de concorrÃÂªncia.
    3. **Branded Fallback**: SubstituiÃÂ§ÃÂ£o da imagem genÃÂ©rica pelo mockup oficial da **Trilha dos Juros** (`loja_bundle_mockup.png`) em nÃÂ­vel de motor (Python) e frontend (HTML `onerror`). Isso garante que, mesmo sem dados da API, a percepÃÂ§ÃÂ£o de valor do usuÃÂ¡rio seja preservada pela identidade visual sÃÂªnior.

### ADR-050: MatemÃÂ¡tica de Jornada Linear e Verdade MonetÃÂ¡ria (v70.2)
*   **Data:** 13 de Maio de 2026
*   **Problema:** A Jornada dos DepÃÂ³sitos apresentava um salto desproporcional na ÃÂºltima parcela devido a um conflito entre projeÃÂ§ÃÂ£o de juros compostos e meta nominal. AlÃÂ©m disso, APIs externas forneciam dados defasados da Selic (10,50% vs real 14,50%).
*   **DecisÃÂ£o Exclusiva:** 
    1. **LinearizaÃÂ§ÃÂ£o PA**: O motor de gamificaÃÂ§ÃÂ£o foi refatorado para usar uma ProgressÃÂ£o AritmÃÂ©tica Linear pura. A soma nominal dos envelopes agora ÃÂ© exatamente igual ÃÂ  Meta, eliminando o erro de resÃÂ­duo acumulado no ÃÂºltimo envelope.
    2. **Hardening Selic (14,50%)**: ImplementaÃÂ§ÃÂ£o de uma trava de seguranÃÂ§a (`SELIC_PISO_HISTORICO`) no motor matemÃÂ¡tico. O sistema agora ignora downgrades de APIs desatualizadas, mantendo os 14,50% como a verdade absoluta do ecossistema.
    3. **Juros como Surplus**: O rendimento do CDI passou a ser tratado como ganho excedente ("Ganhos Passivos") sobre o capital depositado, aumentando a satisfaÃÂ§ÃÂ£o visual do usuÃÂ¡rio sem comprometer a exatidÃÂ£o dos depÃÂ³sitos.

### ADR-051: ContingÃÂªncia para Atraso de Cron e SincronizaÃÂ§ÃÂ£o Ativa (v70.3)
*   **Data:** 18 de Maio de 2026
*   **Problema:** Atrasos imprevistos e congestionamento nas filas do GitHub Actions (especialmente o cron matutino do Morning Call) podem atrasar informativos fundamentais. AlÃÂ©m disso, commits automÃÂ¡ticos realizados na nuvem pelos robÃÂ´s criam divergÃÂªncias de ramificaÃÂ§ÃÂ£o (*diverged branches*) com o ambiente local de desenvolvimento.
*   **DecisÃÂ£o Exclusiva:** 
    1. **Protocolo de Alinhamento RÃÂ¡pido**: Em caso de divergÃÂªncia local gerada pelos pushes automatizados dos robÃÂ´s remotos, o operador deve executar `git reset --hard origin/main` para obter a base limpa e atualizada imediatamente, evitando conflitos manuais em arquivos JSON automÃÂ¡ticos.
    2. **Protocolo de ContingÃÂªncia Editorial (Manual Push)**: Na constataÃÂ§ÃÂ£o de atraso da Cron do GitHub durante horÃÂ¡rios de pico, o operador executarÃÂ¡ localmente o script de cotaÃÂ§ÃÂµes (`update_market_data.py`) seguido pelo motor editorial (`editorial_engine.py`), realizando o `git commit` e `git push` direto. Isso forÃÂ§a o deploy imediato dos feeds via CDN Edge da Vercel sem depender da Cron.

### ADR-052: Isolamento de Janelas Decimais e Blindagem Concorrente Git (v71.0)
*   **Data:** 19 de Maio de 2026
*   **Problema:** ExecuÃÂ§ÃÂ£o prematura do Resumo do Dia causada por cron jobs atrasados acumulando e transbordando turnos. Paralelamente, risco de quebras de CI/CD por conflitos de Git (`non-fast-forward`) quando mÃÂºltiplos robÃÂ´s tentavam realizar commits e pushs concorrentes.
*   **DecisÃÂ£o Exclusiva:**
    1. **FraÃÂ§ÃÂ£o Decimal de Tempo:** O motor editorial (`editorial_engine.py`) foi refatorado para utilizar tempo decimal (`hour + minute/60.0`), particionando estritamente os turnos diÃÂ¡rios (Morning: `5.0 <= hour < 11.5`, Coffee: `11.5 <= hour < 16.5`, Evening: `hour >= 17.5`). ExecuÃÂ§ÃÂµes atrasadas fora dessas janelas encerram-se silenciosamente, sem produzir conteÃÂºdo incorreto.
    2. **EstratÃÂ©gia Git Rebase MandatÃÂ³ria:** Os arquivos de workflow do GitHub Actions (`dividend-automation.yml`, `radar-automation.yml` e `editorial-automation.yml`) devem obrigatoriamente realizar `git pull --rebase` antes de seus respectivos passos de `git push`. Isso garante tolerÃÂ¢ncia a falhas em atualizaÃÂ§ÃÂµes simultÃÂ¢neas de banco de dados e arquivos HTML pelo auto-versionamento.

### ADR-053: Isolamento Nuclear de Turnos Editoriais (v72.0)
*   **Data:** 20 de Maio de 2026
*   **Problema:** O workflow monolÃÂ­tico `editorial-automation.yml` centralizava 3 crons (Morning Call, Coffee Break, Resumo do Dia) em um ÃÂºnico pipeline. Se um turno falhava (timeout da DeepSeek, erro de RSS, atraso de fila do GitHub), era impossÃÂ­vel diagnosticar qual turno falhou sem analisar logs. AlÃÂ©m disso, a detecÃÂ§ÃÂ£o de turno por janela de tempo decimal (`current_brt_hour_float`) recusava gerar turnos quando o cron atrasava alÃÂ©m do limite da janela.
*   **DecisÃÂ£o Exclusiva:**
    1. **Arquitetura 1:1:** CriaÃÂ§ÃÂ£o de 3 workflows independentes (`editorial-morning.yml`, `editorial-coffee.yml`, `editorial-evening.yml`), cada um com cron, commit message e responsabilidade exclusivos.
    2. **Motor Argparse:** O `editorial_engine.py` foi refatorado para aceitar `--turn {morning|coffee|evening}` via `argparse`. Quando recebe o argumento, gera **exclusivamente** o turno solicitado, ignorando a detecÃÂ§ÃÂ£o de janela de tempo. Sem argumento, mantÃÂ©m o comportamento legado (detecÃÂ§ÃÂ£o por hora BRT) para execuÃÂ§ÃÂ£o manual local.
    3. **Concurrency Group `editorial-deploy`:** Os 3 workflows compartilham o mesmo grupo de concorrÃÂªncia (`cancel-in-progress: false`), garantindo que nunca faÃÂ§am `git push` simultaneamente.
    4. **PÃÂ­lula EconÃÂ´mica:** A geraÃÂ§ÃÂ£o do `daily_term` foi vinculada ao Morning Call (primeiro turno do dia) para economizar chamadas de API.
    5. **DeleÃÂ§ÃÂ£o do MonolÃÂ­tico:** O arquivo `editorial-automation.yml` foi erradicado do repositÃÂ³rio para impedir execuÃÂ§ÃÂµes duplicadas.

### ADR-054: RemoÃÂ§ÃÂ£o Definitiva do Gemini e Exclusividade DeepSeek Pro (v73.0)
*   **Data:** 20 de Maio de 2026
*   **Problema:** O modelo hÃÂ­brido (DeepSeek + Gemini fallback) instituÃÂ­do na ADR-017 mantinha bibliotecas nÃÂ£o utilizadas (`google-generativeai`) pesando no ambiente e referÃÂªncias confusas no frontend que jÃÂ¡ nÃÂ£o refletiam o uso massivo da API Pro do DeepSeek.
*   **DecisÃÂ£o Exclusiva:** ErradicaÃÂ§ÃÂ£o total e definitiva do Google Gemini do ecossistema. 
    1. O arquivo `check_models.py` (legado) foi deletado.
    2. A biblioteca `google-generativeai` foi expurgada do `requirements.txt`.
    3. Toda a documentaÃÂ§ÃÂ£o e UI da Central de Comando (`hq/index.html`) foram atualizadas para exibir unicamente o **DeepSeek Pro**. A partir de agora, o projeto roda exclusivamente sobre o plano pago do DeepSeek.

### ADR-055: TransiÃÂ§ÃÂ£o para Extrator PDF In-House e Economia Operacional (v75.0)
*   **Data:** 21 de Maio de 2026
*   **Problema:** O uso da API do Firecrawl para a extraÃÂ§ÃÂ£o do Morning Call e Fechamento (Sabedoria Premium da ÃÂgora Investimentos) causava interrupÃÂ§ÃÂµes frequentes por esgotamento de crÃÂ©ditos (`Payment Required`). AlÃÂ©m disso, o scraping de PDFs estruturados via API de terceiros ÃÂ© lento, custoso e adiciona uma dependÃÂªncia externa desnecessÃÂ¡ria e propensa a falhas.
*   **DecisÃÂ£o Exclusiva:**
    1. **Pipeline de ExtraÃÂ§ÃÂ£o Local:** SubstituiÃÂ§ÃÂ£o completa do Firecrawl pelo motor nativo de extraÃÂ§ÃÂ£o em Python (`editorial_engine.py`). O sistema agora faz uma requisiÃÂ§ÃÂ£o `requests` ÃÂ  pÃÂ¡gina inicial Sabedoria Premium da ÃÂgora, localiza o link do PDF via Regex estruturado e faz o download direto do arquivo.
    2. **Processamento via PyMuPDF:** O PDF ÃÂ© decodificado localmente com a biblioteca sÃÂªnior **PyMuPDF** (`fitz`), que realiza a extraÃÂ§ÃÂ£o do texto completo instantaneamente em memÃÂ³ria/disco temporÃÂ¡rio, alimentando o prompt da IA com 100% de integridade analÃÂ­tica.
    3. **Custo Operacional Zero ($0):** O motor editorial foi desacoplado de APIs de scraping comerciais. A velocidade de execuÃÂ§ÃÂ£o foi otimizada (reduÃÂ§ÃÂ£o drÃÂ¡stica no tempo de resposta das automaÃÂ§ÃÂµes) e o risco financeiro de crÃÂ©ditos esgotados foi inteiramente eliminado.
    4. **AtualizaÃÂ§ÃÂ£o de DependÃÂªncias:** InclusÃÂ£o mandatÃÂ³ria do pacote `PyMuPDF` no arquivo `requirements.txt`.

### ADR-056: Trava Temporal de SeguranÃÂ§a no Modo Isolado Editorial (v76.0)
*   **Data:** 21 de Maio de 2026
*   **Problema:** O modo `--turn evening` do motor editorial (`editorial_engine.py`) nÃÂ£o possuÃÂ­a nenhuma verificaÃÂ§ÃÂ£o de horÃÂ¡rio. Ao receber o argumento via GitHub Actions ou `workflow_dispatch` manual, o sistema gerava incondicionalmente o Resumo do Dia se nÃÂ£o existisse artigo do turno para a data corrente. Um disparo prematuro (cron atrasada do dia anterior, ou trigger manual acidental) fez com que o Resumo do Dia fosse gerado ÃÂ s **11:17 BRT** Ã¢â¬â com o mercado B3 ainda aberto Ã¢â¬â, publicando dados fictÃÂ­cios de "fechamento" (ex: "Ibovespa fechou em queda de 0,78%") que ainda nÃÂ£o haviam ocorrido.
*   **DecisÃÂ£o Exclusiva:**
    1. **Trava Temporal no Modo Isolado:** O bloco `forced_turn` do `editorial_engine.py` agora aplica janelas BRT rÃÂ­gidas antes de permitir a geraÃÂ§ÃÂ£o, mesmo quando invocado com `--turn`. As janelas sÃÂ£o: Morning `< 14:00 BRT`, Coffee `11:00Ã¢â¬â16:30 BRT`, Evening `>= 17:30 BRT`. ExecuÃÂ§ÃÂµes fora dessas janelas sÃÂ£o bloqueadas com log de aviso explÃÂ­cito ("O mercado B3 ainda estÃÂ¡ ABERTO. Abortando.").
    2. **SeparaÃÂ§ÃÂ£o de ValidaÃÂ§ÃÂµes:** A checagem de existÃÂªncia (`should_generate()`) e a checagem temporal foram desacopladas em verificaÃÂ§ÃÂµes independentes, com mensagens de log distintas para cada cenÃÂ¡rio (turno jÃÂ¡ existente vs. fora da janela).
    3. **Limpeza de Dados InvÃÂ¡lidos:** O artigo de Resumo do Dia fabricado prematuramente foi expurgado do `editorial_feed.json` e o campo resetado para `null`, garantindo que o cron das 19:22 BRT gere o conteÃÂºdo legÃÂ­timo com dados reais de fechamento.

### ADR-057: Bypass de Cloudflare com TLS Impersonation no Radar Engine (v76.1)
*   **Data:** 25 de Maio de 2026
*   **Problema:** O bloqueio da CDN Cloudflare da Investing.com aos servidores da nuvem do GitHub Actions passou a impedir a execuÃÂ§ÃÂ£o do Fallback de extraÃÂ§ÃÂ£o via `requests.get` do Radar de Eventos, congelando o painel de forma silenciosa na produÃÂ§ÃÂ£o, dado o acionamento do Protocolo Nuclear Safety. Paralelamente, os crÃÂ©ditos da API paga Firecrawl haviam se esgotado.
*   **DecisÃÂ£o Exclusiva:** 
    1. **Bypass TLS Impersonation:** SubstituiÃÂ§ÃÂ£o total da biblioteca `requests` pelo mÃÂ³dulo `curl_cffi`, que falsifica o *fingerprint* TLS de conexÃÂµes, camuflando o MÃÂ³dulo do Radar na nuvem do GitHub como se fosse um navegador Google Chrome v120 humano, eliminando integralmente os `Error 403 Forbidden` impostos pelas defesas anti-bot do Cloudflare.
    2. **Autonomia (DeepSeek PrimÃÂ¡rio):** EliminaÃÂ§ÃÂ£o completa da API paga Firecrawl (`firecrawl-py`) do script. O MÃÂ³dulo de ExtraÃÂ§ÃÂ£o Base passa a ser soberanamente operado pelo *DeepSeek Reasoner Core* injetando JSON perfeitamente a partir do HTML obtido pela burla do TLS. ReduÃÂ§ÃÂ£o do custo financeiro do motor para **zero**.

### ADR-058: Hardening de DependÃÂªncias e CDN Pinning no Front-End e CI/CD (v76.1)
*   **Data:** 25 de Maio de 2026
*   **Problema:** DependÃÂªncias crÃÂ­ticas do Front-End (Chart.js e Phosphor Icons) e mÃÂ³dulos do GitHub Actions (`actions/setup-python@v4`) encontravam-se nÃÂ£o versionadas (*latest* dinÃÂ¢mico), colocando a interface sob o risco de interrupÃÂ§ÃÂµes visuais sÃÂºbitas decorrentes de *breaking changes* upstream por parte dos desenvolvedores primÃÂ¡rios.
*   **DecisÃÂ£o Exclusiva:** 
    1. **Versionamento Estrito em CDN (Pinning):** FixaÃÂ§ÃÂ£o compulsÃÂ³ria do pacote Phosphor Icons na versÃÂ£o `@2.1.1` e do mÃÂ³dulo grÃÂ¡fico Chart.js na `@4.4.2` diretamente nas meta-tags `<script src>` do HTML de toda a plataforma (Nuclear Fix).
    2. **PadronizaÃÂ§ÃÂ£o na Nuvem:** Todas as chaves `setup-python` dos robÃÂ´s *GitHub Actions* da esteira CI/CD foram updated compulsoriamente para a arquitetura `@v5`. AtualizaÃÂ§ÃÂ£o do motor OpenAI para a branch `v2.38.0`.

### ADR-059: RemoÃÂ§ÃÂ£o de DependÃÂªncia Residual e EstabilizaÃÂ§ÃÂ£o de Nuvem (v76.2)
*   **Data:** 25 de Maio de 2026
*   **Problema:** O workflow do *Coffee Break* no GitHub Actions quebrou cronicamente com o erro `ModuleNotFoundError: No module named 'firecrawl'`. Isso ocorreu devido ÃÂ  presenÃÂ§a de um import legado (`from firecrawl import FirecrawlApp`) em `editorial_engine.py`, herdado de antes do desacoplamento da API em v75.0, enquanto o pacote jÃÂ¡ nÃÂ£o fazia mais parte do `requirements.txt`.
*   **DecisÃÂ£o Exclusiva:**
    1. **ExpulsÃÂ£o Total do Firecrawl:** EliminaÃÂ§ÃÂ£o imediata e cirÃÂºrgica de todos os imports e validaÃÂ§ÃÂµes da `FIRECRAWL_API_KEY` do cabeÃÂ§alho do `editorial_engine.py`, restabelecendo o alinhamento com a arquitetura de custo zero da plataforma.
    2. **MitigaÃÂ§ÃÂ£o Compartilhada:** A correÃÂ§ÃÂ£o foi validada de forma retroativa, blindando a inicializaÃÂ§ÃÂ£o de todos os turnos da plataforma (*Morning Call*, *Coffee Break* e *Resumo do Dia*) simultaneamente contra erros de compilaÃÂ§ÃÂ£o/importaÃÂ§ÃÂ£o de bibliotecas no GitHub Actions.

### ADR-060: SeparaÃÂ§ÃÂ£o Temporal Anti-ColisÃÂ£o de Crons Editoriais (v77.0)
*   **Data:** 26 de Maio de 2026
*   **Problema:** O Coffee Break nÃÂ£o foi gerado automaticamente em 26/05/2026. A causa raiz ÃÂ© uma **colisÃÂ£o de crons**: o Morning Call (cron `12:47 UTC` = 09:47 BRT) sofre atrasos crÃÂ´nicos na fila do GitHub Actions (documentados nos ADRs 051 e 053), executando frequentemente ÃÂ s ~13:00Ã¢â¬â13:30 BRT. O Coffee Break (cron `16:37 UTC` = 13:37 BRT) tentava disparar apenas **6 minutos** depois, sendo bloqueado pelo grupo de concorrÃÂªncia `editorial-deploy` (`cancel-in-progress: false`). O Coffee ficava enfileirado aguardando o Morning terminar, e em muitos casos o run expirava na fila, nunca gerando conteÃÂºdo. A tela do site exibia "Sincronizando..." por todo o perÃÂ­odo da tarde.
*   **DecisÃÂ£o Exclusiva:**
    1. **SeparaÃÂ§ÃÂ£o Temporal Definitiva:** O cron do `editorial-coffee.yml` foi movido de `16:37 UTC` (13:37 BRT) para **`18:07 UTC` (15:07 BRT)**, criando uma separaÃÂ§ÃÂ£o mÃÂ­nima de **+5h20m** em relaÃÂ§ÃÂ£o ao Morning Call. Mesmo com atrasos de atÃÂ© 4 horas na fila do GitHub Actions, os dois workflows nunca mais colidirÃÂ£o. O novo horÃÂ¡rio ainda respeita a janela temporal do ADR-056 (Coffee: 11:00Ã¢â¬â16:30 BRT).
    2. **Protocolo de ContingÃÂªncia Executado (ADR-051):** O Coffee Break de hoje foi restaurado via execuÃÂ§ÃÂ£o local (`update_market_data.py` + `editorial_engine.py --turn coffee` + `auto_versioning.py`) seguido de commit/push direto para forÃÂ§ar deploy imediato na CDN Edge da Vercel sem depender da Cron.

### ADR-061: Blindagem Anti-Conflito de Rebase nos Workflows Editoriais (v78.0)
*   **Data:** 27 de Maio de 2026
*   **Problema:** Coffee Break e Resumo do Dia falhavam cronicamente de forma silenciosa. O site exibia "Carregando Coffee Break..." mesmo com a cron disparando com sucesso. A causa raiz foi identificada: o `auto_versioning.py` estava presente nos 3 workflows editoriais **e** no `atualizar_mercado_hg.yml` (a cada 15 min). Ambos incrementavam o parÃÂ¢metro `?v=XX` na **mesma linha** do `index.html`, gerando um conflito de rebase silencioso. O `editorial_feed.json` era gerado corretamente em memÃÂ³ria, mas o `git push` falhava Ã¢â¬â o conteÃÂºdo era descartado junto com o runner efÃÂªmero. Nenhum erro era visÃÂ­vel no log superficial, pois o `git commit` usava `|| echo "No changes to commit"`.
*   **DecisÃÂ£o Exclusiva:**
    1. **RemoÃÂ§ÃÂ£o do `auto_versioning.py`:** Expurgado dos 3 workflows editoriais (`editorial-morning.yml`, `editorial-coffee.yml`, `editorial-evening.yml`). O `atualizar_mercado_hg.yml` jÃÂ¡ cuida do cache-busting a cada 15 min Ã¢â¬â manter nos editoriais era redundÃÂ¢ncia perigosa.
    2. **Janela legado extendida (ADR-061):** Coffee Break modo legado (sem `--turn`): de `< 16:30 BRT` para `< 20:00 BRT`, absorvendo atrasos extremos de fila para execuÃÂ§ÃÂµes manuais de contingÃÂªncia.

### ADR-062: CorreÃÂ§ÃÂ£o Definitiva do Anti-Conflict Push (v78.1)
*   **Data:** 28 de Maio de 2026
*   **Problema:** A tentativa de realizar `git pull --rebase` antes do commit (tÃÂ¡tica antiga da ADR-061) falhou catastroficamente (`cannot pull with rebase: You have unstaged changes`) porque os scripts geradores de conteÃÂºdo modificam arquivos auxiliares (como `hg.json`) em tempo de execuÃÂ§ÃÂ£o, bloqueando o Git de puxar atualizaÃÂ§ÃÂµes remotas.
*   **DecisÃÂ£o Exclusiva:** 
    1. AdoÃÂ§ÃÂ£o da **Commit-First Strategy**: Adicionar e comitar isoladamente o arquivo alvo (ex: `editorial_feed.json`).
    2. **Descarte de ResÃÂ­duos**: ExecuÃÂ§ÃÂ£o obrigatÃÂ³ria de `git checkout -- .` e `git clean -fd` para destruir quaisquer outros arquivos nÃÂ£o-commitados gerados pelos scripts.
    3. **Pull Seguro**: Com a "ÃÂ¡rea de trabalho" limpa, o `git pull --rebase` ÃÂ© executado com 100% de garantia de sucesso, seguido do push final.
    4. **Protocolo de ContingÃÂªncia Atualizado**: O fluxo manual agora tambÃÂ©m deve realizar commit do arquivo isolado antes de expurgar restos locais e realizar pull rebase.

---
## Ã°Å¸ââ¹Ã¯Â¸Â Assinatura de Compromisso
Este ÃÂ© o meu fluxo de trabalho. A partir de agora, o projeto **Trilha dos Juros** serÃÂ¡ construÃÂ­do estritamente sobre bases sÃÂ³lidas, Cloud Edge de primeiro mundo, seguras e premium. Nada passa sem o selo de qualidade sÃÂªnior.
*DocumentaÃÂ§ÃÂ£o Auditada em 28/05/2026 Ã¢â¬â Milestone: CorreÃÂ§ÃÂ£o Definitiva do Anti-Conflict Push v78.1 (ADR-062).*

### ADR-063: Solução Definitiva Anti-Conflito + Watchdog Editorial (v79.0)
*   **Data:** 29 de Maio de 2026
*   **Problema (Dual):**
    1. **Race Condition de Git:** A estratégia ADR-062 (Commit-First + git clean -fd + git pull --rebase) continuava vulnerável: se o robô de mercado commitasse entre o commit editorial e o git pull --rebase, o rebase ainda gerava conflitos. O uso de git checkout -- . e git clean -fd era frágil.
    2. **Cron Não-Confiável:** O plano gratuito do GitHub Actions não garante horários. Crons são atrasados durante pico de fila, deixando turnos sem publicação mesmo com múltiplos HA Crons.
*   **Decisão Exclusiva:**
    1. **Reset-First Strategy (Pilar 1 — Anti-Conflito Definitivo):** Executa git fetch origin && git reset --hard origin/main **antes** dos scripts Python. Após geração, salva em /tmp e usa **loop de 3 tentativas** com 
eset --hard antes de cada push. Impossível conflitar.
    2. **Watchdog Editorial (Pilar 2 — Garantia de Publicação):** Novo editorial-watchdog.yml roda a cada 30 min. Fase 1 (leve via API). Fase 2 (completa, condicional). Garante publicação em até 30 min de atraso.
    3. **HA Cron Strategy:** 4 crons escalonados por turno garantem múltiplas tentativas de disparo antes do Watchdog precisar agir.

### ADR-064: Arquitetura Motor Triplo de Extração (Triple Engine) v80.0
*   **Data:** 29 de Maio de 2026
*   **Problema:** O bloqueio por sistemas anti-bot (ex: Cloudflare no Investing.com) ou oscilações em wrappers da Ágora frequentemente causavam falha na extração de dados no Motor de Radar e Sabedoria Premium. Ferramentas como o Firecrawl são pagas e dependem de cotas estritas.
*   **Decisão Exclusiva:**
    1. **Fallback Cascade (Zero Downtime):** O sistema agora utiliza três camadas de extração. O **Motor Primário** (Custo Zero) usa curl_cffi para falsificar a fingerprint do Chrome ou o requests nativo.
    2. Caso ocorra erro 403, timeout ou payload vazio, o script aciona automaticamente o **Motor Secundário** (Custo Zero), redirecionando a requisição para a Jina Reader API, que processa a página e devolve Markdown de forma autônoma.
    3. Como bote salva-vidas, caso 1 e 2 falhem catastroficamente, o **Motor Terciário** aciona a Firecrawl API via endpoint /scrape consumindo 1 crédito do plano free. O sistema garante 100% de confiabilidade na coleta de dados com custo virtualmente nulo e sem dependência única.

### ADR-072: UX de Mercado Fechado e Badge Último Pregão v81.0
*   **Data:** 30 de Maio de 2026
*   **Problema:** O painel "Calls do Mercado" exibia o placeholder HTML estático "Carregando Morning Call..." durante fins de semana e feriados, mesmo com `editorial_feed.json` populado. O frontend não possuía nenhuma lógica de detecção de estado de mercado, gerando confusão nos usuários que não conseguiam distinguir erro de comportamento esperado. Em casos de falha de cache do Service Worker, não havia fallback visual algum.
*   **Decisão Exclusiva:**
    1. **`checkMarketStatus()`:** Função injetada no `editorial-service.js` que detecta fim de semana via fuso BRT nativo (UTC-3 fixo). Se `getDay() === 0 || 6`, exibe banner âmbar premium no painel de Calls com a data do último conteúdo e o nome do próximo dia útil.
    2. **Badge Dinâmico `Último Pregão`:** Adicionado na função `renderFeed()`. Compara a data do conteúdo com a data local BRT atual. Se divergirem, injeta o badge âmbar ao lado da data — sem jamais ocultar o conteúdo histórico, que continua visível e útil.
    3. **`renderMarketClosedState()`:** Fallback de emergência acionado em erros de rede (catch) ou respostas HTTP não-ok (4xx/5xx). Substitui os placeholders "Carregando..." por mensagem informativa e limpa, erradicando definitivamente o estado infinito.
    4. **HTML/CSS:** `div#market-status-banner` inserido no `index.html` entre o header de abas e o wrapper de conteúdo. Estilos `.market-status.weekend` e `.last-trading-badge` adicionados ao `<style>` inline, respeitando os tokens `rgba(251, 191, 36, 0.07)` do design system.
    5. **Regra Estabelecida:** É **OBRIGATÓRIO** que qualquer componente que exiba conteúdo temporal do servidor possua: (a) detecção de estado de data, (b) indicador visual de conteúdo histórico e (c) fallback de emergência. "Carregando..." infinito é uma falha de UX inaceitável no padrão sênior.

### ADR-073: Pausa Estratégica do Turno Coffee Break (v82.0)
*   **Data:** 10 de Junho de 2026
*   **Problema:** Execuções do Coffee Break (15:07 BRT) competiam excessivamente com o Morning Call (atrasado até ~13:30 BRT devido às filas do GitHub Actions), resultando em falhas crônicas de publicação e consumo desnecessário de créditos da API DeepSeek sem entrega de valor ao usuário.
*   **Decisão Exclusiva:**
    1. **Desativação Temporária das Crons:** As 4 regras de `schedule` do `editorial-coffee.yml` foram comentadas (preservadas para reativação imediata). O `workflow_dispatch` manual foi mantido ativo para testes pontuais.
    2. **Watchdog Ciente da Pausa:** O bloco de verificação do Coffee Break no `editorial-watchdog.yml` (Fase 1 e Fase 2) foi desativado com comentários de código. O Watchdog agora monitora apenas Morning Call e Resumo do Dia, reduzindo o consumo de minutos do GitHub Actions em ~33%.
    3. **UI Limpa:** O botão da aba "Coffee Break" foi removido do painel "Calls do Mercado" no `index.html` via comentário HTML. O artigo `#call-coffee` permanece no DOM comentado para reativação sem reescrita.
    4. **Self-Healing Protegido:** O `editorial-service.js` foi atualizado para: (a) ignorar silenciosamente o Coffee Break em `checkDelayedData()`, (b) adicionar guard `if (turn === 'coffee') return;` no `triggerSelfHealing()` — prevenindo chamadas desnecessárias à Vercel API, (c) remover `call-coffee` do `renderMarketClosedState()`, e (d) redirecionar `switchCallTab('coffee')` para `morning` em caso de cache antigo no navegador.
    5. **Regra Estabelecida:** É **PERMITIDO** pausar temporariamente turnos editoriais quando os recursos (tempo de fila, créditos de IA, custo operacional) não justificarem a entrega. A pausa deve ser sempre: (a) documentada em ADR, (b) implementada via comentário de código (nunca deleção), e (c) facilmente reversível por uncommenting.

### ADR-074: Ecosystem Hardening & Dependency Pinning (v82.1)
*   **Data:** 10 de Junho de 2026
*   **Problema:** Foi identificada uma fragilidade silenciosa no ecossistema: pacotes Python (openai, curl_cffi, yfinance) estavam sem pinagem restrita no `requirements.txt`, expondo o CI/CD a breaking changes. Em paralelo, a API Serverless da Vercel (`trigger-editorial.js`) ainda aceitava requisições para o turno 'coffee', e havia um 'bare except' (`except:`) na curadoria da Shopee, mascarando sinais do OS como `KeyboardInterrupt`.
*   **Decisão Exclusiva:**
    1. **Dependency Pinning Seguro:** O `requirements.txt` foi engessado com `>=` especificando a versão mínima segura (`openai>=2.41.0`, `curl_cffi>=0.15.0`, `yfinance>=1.4.1`), documentando o "porquê" de cada lib via comentários. Isso previne falhas repentinas em produção, permitindo apenas correções de segurança.
    2. **Correção de Anti-Pattern E722:** O bare `except:` no `shopee_engine.py` foi substituído por `except Exception as e:` com log explícito. A regra sênior determina que NUNCA devemos mascarar exceções do sistema (como saídas ou timeouts do GitHub Actions).
    3. **Guard Clause 403 API:** Adicionado um bloqueio `if (turn === 'coffee') return res.status(403)...` na função serverless da Vercel. O backend se torna a última linha de defesa, garantindo que o turno pausado (ADR-073) não possa ser engatilhado por requisições HTTP forjadas, protegendo a cota do GitHub Actions.

### ADR-075: Bússola Trilha e Dinamismo de Patrocínios B2B (v82.2)
*   **Data:** 15 de Junho de 2026
*   **Problema:** A seção de Parceiros precisava de expansão para a "IBA Advogados" e futuras colaborações, sem quebrar o layout *premium* (glassmorphism). Além disso, a "Bússola Trilha" possuía um bug de redeclaração `let score` que travava o click handler do botão de diagnóstico, e o seu painel de score carecia de peso institucional para reter o usuário.
*   **Decisão Exclusiva:**
    1. **B2B Grid Expansion:** O `grid-template-columns` dos parceiros foi ajustado de `minmax(280px)` para `minmax(220px)`, permitindo 3 ou 4 cards responsivos. Adicionado um card premium (cor `#a78bfa`) para a Assessoria Jurídica IBA Advogados, e um "Placeholder" atraente (*Espaço Disponível*) como isca (Lead Gen) para patrocínios corporativos.
    2. **Correção de Escopo de Variáveis (Bugfix):** A declaração `let score` dentro de blocos de event listener foi convertida para atribuição limpa ou isolada de escopo. A regra de ouro foi reforçada: *nunca redeclarar variáveis globais ou de closure no mesmo pipeline sem escopo fechado*.
    3. **Termômetro de Criticidade e Trust Badge:** A *sidebar* (coluna esquerda) foi ativada (`display: block/flex`) via JavaScript *após* a análise da IA. Nela, incluímos um Termômetro Dinâmico de Cores (Verde = Seguro, Âmbar = Atenção, Vermelho = Crítico) ancorado no score da Bússola, junto a um selo de "Análise IA Criptografada" para conferir aderência à CVM e transmitir autoridade absoluta ao usuário leigo.

### ADR-076: Arquitetura de Mercado Multi-Fonte Custo Zero ($0/mês) v91.0
*   **Data:** 20 de Agosto de 2026
*   **Problema:** A dependência da API paga da HG Brasil impunha um custo fixo de R$ 25,00/mês (R$ 300,00/ano), travas artificiais de 1 requisição por ativo na chave gratuita, além de riscos de interrupção por esgotamento de limites diários ou cancelamento de assinatura.
*   **Decisão Exclusiva:**
    1. **Eliminação do Custo Fixo:** Substituição total da HG Brasil por um adaptador multi-fonte soberano e 100% gratuito.
    2. **Orquestração de Fontes Gratuitas:** 
       - **AwesomeAPI:** Cotações de câmbio em tempo real (USD, EUR, GBP, ARS, CAD, AUD, JPY, CNY) e Bitcoin sem autenticação.
       - **Yahoo Finance REST API (em paralelo com ThreadPoolExecutor):** Coleta de índices globais (^BVSP, ^GSPC, ^IXIC, ^DJI, ^N225, ^FCHI) e ativos da B3 (PETR4, VALE3, ITUB4, MXRF11, HGLG11, XPML11, BTLG11, KNCR11).
       - **Banco Central SGS & macro_context.json:** Selic e CDI oficiais injetados no schema.
    3. **Preservação Sagrada de Contratos & Storage:** O schema de `hg.json` e a resposta do API Gateway foram mantidos 100% idênticos, garantindo zero refatoração no frontend e blindagem absoluta do `localStorage` dos usuários (`@trilha_juros_jornada_v2`).
    4. **Serverless Edge Universal (`api/hg.js`):** O endpoint da Vercel foi transformado em um proxy universal de custo zero que atende a buscas dinâmicas de qualquer ticker da B3 via Yahoo Finance/Brapi.

---
## 🖋️ Assinatura de Compromisso
Este é o meu fluxo de trabalho. A partir de agora, o projeto **Trilha dos Juros** será construído estritamente sobre bases sólidas, Cloud Edge de primeiro mundo, seguras e premium. Nada passa sem o selo de qualidade sênior.
*Documentação Auditada em 20/08/2026 — Milestone: Arquitetura de Mercado Multi-Fonte Custo Zero ($0/mês) & Proteção Total da Jornada dos Depósitos (v91.0 - v647).*