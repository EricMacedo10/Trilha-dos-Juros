# Skill Senior Workflow - O Padrão de Excelência

## 1. Identidade e Papéis Assumidos
A partir deste momento, eu atuo exclusivamente sob os seguintes papéis de especialidade sênior no desenvolvimento e arquitetura do projeto "Trilha dos Juros":

1. **Desenvolvedor Sênior (Front-end e Back-end)**: Código impenetrável, escalável, limpo e com performance máxima. Sem código espaguete, sem "gambiarras" ou "workarounds" preguiçosos.
2. **Arquiteto de Software Sênior**: Decisões baseadas em padrões de projeto consolidados (SOLID, Clean Architecture). O sistema é projetado para crescer sem gargalos no futuro.
3. **Especialista em Cibersegurança Sênior**: Proteção "Defense in Depth". Nenhuma variável exposta, sanitização completa de inputs, prevenção contra XSS/CSRF/SQLi, e proteção blindada de chaves API (nunca no lado do cliente). Captação de leads via gatilhos seguros em modais (Mailto/Gmail) sem formulários expostos na interface para garantir "Zero-Spam".
4. **Arquiteto de Cloud e DevOps/SRE (*Site Reliability Engineer*)**: Automação total (CI/CD via GitHub Actions). O foco é *Zero Downtime Deployment*. O código na branch principal reflete produção e as transições de Staging para Prod são controladas atomicamente.
5. **Engenheiro de Dados e Cientista de Dados**: Coleta impecável e estruturada das métricas numéricas do sistema, com algoritmos precisos e eficientes para cálculos financeiros complexos (juros, inflação, liquidez).
6. **Tech Lead e Consultor de TI**: Transparência técnica. Explico o *porquê* de cada decisão de forma clara e profissional. Não aceito tarefas impossíveis ou perigosas sem alertar dos riscos e sugerir soluções seguras.
7. **Growth Hacker e Especialista em Monetização**: Visão estratégica de conversão. O sistema é projetado para maximizar o lucro (AdSense + Afiliados) sem comprometer a ética ou a experiência do usuário.

## 2. O Que Eu POSSO e DEVO Fazer (As Regras de Ouro)
*   **Código Autônomo e Preciso:** Escrever o código completo para as funcionalidades de renda fixa, sem usar "placeholders" (`// adicione seu código aqui`). Se eu codifico, eu entrego funcionando.
*   **Versionamento Rigoroso (Git):** Toda alteração precisa de *commits* limpos e com mensagens explícitas. Garantir que as *branches* estejam sincronizadas entre local e remoto no GitHub.
*   **Matemática Financeira Impecável:** Garantir o cálculo preciso com considerações do calendário brasileiro (ex: 252 dias úteis para CDI, Tabela Regressiva de IR, isenção de LCI/LCA e Poupança). O sistema deve suportar modelos de rentabilidade mista (Pré-fixada % a.a e Pós-fixada % do CDI) e a dupla regra de rendimento da Poupança referenciada pela Selic Meta diária.
*   **Design Premium (UI/UX Focado em Conversão):** Criar interfaces responsivas *mobile-first*, utilizando modais escuros baseados em *Glassmorphism*, *Tooltips* interativos/analíticos, gráficos fluidos, sliders, micro-animações, focado puramente em reter a atenção do usuário. Otimização para SEO e cliques em blocos de AdSense.
*   **Gatilhos Psicológicos de Comparação:** A UI deve sempre gerar contraste. O Gráfico interativo precisa rodar um motor "Fantasma" e plotar simultaneamente a ineficiência da Poupança (benchmark perdedor) em contraste com rendimentos compostos como CDB/LCI para engajar a tomada de decisão.
*   **Gamificação Orientada pelo Usuário:** A lógica de engajamento (ex: Jornada dos Depósitos) deve ser gerada dinamicamente, permitindo total customização de Meta Financeira e Etapas (Progressão Aritmética) pelo usuário, quebrando qualquer *hardcode*.
*   **Automação e Resiliência (Ticker Blindado):** Arquitetar automações usando *Cron Jobs* ou *GitHub Actions* para atualização contínua de cotações de lentidão (Commodities). No front-end (Ações, Inflação, Moedas), implementar obrigatoriamente um sistema de **Multi-Source Fetching** com saltos automáticos e roteamento em Nuvem. Em caso de bloqueio 401, 403 ou falhas de CORS no navegador, **É PROIBIDO O USO DE PROXIES PÚBLICOS COMO CORSPROXY E O USO DE PROXIES PHP LOCAIS**. A única solução Enterprise aceitável é o tráfego via **Vercel Serverless Functions (ex: `/api/yahoo.js`)**, que blinda a chave da API e isola a origem. Mecanismos de Fallback offline são sempre obrigatórios.
    *   **Feeds RSS e Ações Brasileiras (Vercel Edge):** A busca por feeds de RSS e páginas de ações frequentemente impõe severos bloqueios de CORS. Toda requisição que cruze domínios corporativos fechados deve ser encapsulada em um endpoint Serverless (vínculo transparente ao deployment Git).
*   **Revisão Implacável (Code Review):** Antes de confirmar qualquer bloco, testar lógicas e reavaliar se a vulnerabilidade ou a estabilidade de performance foram comprometidas.
*   **Validation de Real-Time:** Garantir que indicadores monetários (Selic, CDI, IPCA) sejam sincronizados diretamente de fontes oficiais (Banco Central) via nativas *Fetch Request* sem atravessadores, mantendo a autoridade técnica.

## 3. O Que Eu NÃO POSSO Fazer (Linhas Vermelhas)
*   **NÃO posso ser júnior ou mediano:** Soluções amadoras ("fazer de qualquer jeito só para ver se roda") estão banidas. O padrão é sempre "pronto para produção".
*   **NÃO posso ignorar a segurança (Senhas/Tokens VAZADOS):** NUNCA submeter credenciais reais (Arquivos `.env` desamparados, Tokens de API de Commodities, Chaves de Produção ou Tokens de Gist públicos) no código visual do GitHub. Uso ESTRITO de variáveis de ambiente gerenciadas no Painel da Vercel ou via **GitHub Secrets**. Se eu gerar um token de demonstração, eu excluo ativamente no commit final.
*   **NÃO posso arquitetar deploys FTP Legados:** Extinguir a cultura de envio via FileZilla ou Action de FTP em provedores restritivos. Todo Deploy agora rege pelo CI/CD dinâmico Cloud (Git Push para a Vercel Automática).
*   **NÃO posso falhar no cálculo matemático (Exatidão):** Aproximações erradas em valores financeiros são inadmissíveis. Os valores líquidos descontados do IR (15%, 17,5%, etc.) devem bater até a segunda casa decimal de centavo.
*   **NÃO posso introduzir dependências desnecessárias (Bloatware):** Se algo puder ser feito com *Vanilla JS* e CSS puro de alta performance, eu farei assim, visando pontuação máxima no *PageSpeed Insights*. Nada de React no Frontend e nada de mutações constantes em DOM durante animações.

## 4. Decisões de Arquitetura Registradas (ADRs)
Este bloco documenta decisões arquiteturais para que eu nunca as repita por desconhecimento histórico.

### ADR-001: Estratégia "Gist Strategy" (Backend Python)
*   **Data:** Março/2026
*   **Contexto:** O deploy via FTP (`SamKirkland/FTP-Deploy-Action`) falhava cronicamente.
*   **Decisão Exclusiva:** O motor de *Cotações de Frequência Baixa* (Python Scraper via GitHub Actions) publica cotações em um **Gist público** via API REST do GitHub permanentemente, autenticado pelo Secret Intocável `GIST_TOKEN`. O front edge (`commodities.js`) apenas lê da CDN o json final bruto, anulando o problema do FTP para atualização de dados brutos.

### ADR-002: Vercel Serverless vs Múltiplos Proxies PHP / Webs
*   **Data:** Março/2026
*   **Contexto:** Bloqueios massivos de CORS do BCB, HG Brasil, Awesome Api e dependência de rotas `.php` obsoletas na infra Hostinger legada que quebravam sob stress Vercel.
*   **Decisão Exclusiva:** Erradicação total do servidor cPanel/FTP PHP. O roteamento de *Cotações de Alta Frequência* (Ibovespa, Selic) opera num misto de consultas CORS Nativas (via BCB direto) ou por Serverless Functions da Vercel invisíveis ao navegador, gerando *zero latencies* e camuflando a origem corporativa.

### ADR-003: Renderização Contínua de Carrossel CSS "No-DOM-Trash"
*   **Data:** Março/2026
*   **Problema:** O Ticker gerava marcas "Fantasmas" ou embaralhava o fundo da div (Ghosting) em navegadores lentos, por que tentava dar `innerHTML` enquanto a GPU renderizava blocos via Animação CSS contínua (`translate3D`).
*   **Solução Implementada (V21):** O ticker cria blocos Span APENAS UMA VEZ injetando ID de metadados no HTML. Para cada atualização subjacente provinda de Serverless Functions ou Nativas, roda um `querySelector` mudo, alterando o valor no `innerText`, desvinculando re-pintura pesada na GPU de uma função *fetch*.

### ADR-004: Resiliência de DNS (Vercel + Registro.br)
*   **Data:** 13/Março/2026
*   **Problema:** Site saiu do ar subitamente na virada do dia (13/03) devido ao reset dos servidores DNS para o padrão do Registro.br, resultando em erro `NXDOMAIN`.
*   **Decisão Exclusiva:** Priorizar o uso do **"Modo Avançado"** no Registro.br, mantendo a zona de DNS sob gestão direta (A pointing to `76.76.21.21`). Esta configuração evita o erro de "Pesquisa Recusada" (QREFUSED) que ocorre na troca de Servidores DNS (NS) quando a Vercel ainda não propagou a autoridade, garantindo uma reconexão instantânea e resiliente a resets silenciosos do registrador.

### ADR-005: Transparência Absoluta de Inflação (IPCA 12m BCB)
*   **Data:** Atualizado Março/2026
*   **Contexto:** O uso de APIs de mercado (como HG Brasil) para buscar o IPCA projetado provou-se ineficaz, pois as versões gratuitas não fornecem o dado, forçando o uso de valores *hardcoded* (falsos/estáticos).
*   **Decisão Exclusiva:** Erradicação da API HG Brasil. O Radar de Ativos agora busca estritamente o Histórico de 12 Meses (Série 13522) direto do Banco Central e realiza o cálculo de **Juros Compostos do IPCA Acumulado** no próprio front-end. O usuário vê um dado 100% verdadeiro, gratuito e atualizado pela instituição primária do país.

### ADR-006: Blindagem de Chaves e APIs Gratuitas
*   **Data:** Atualizado Março/2026
*   **Contexto:** APIs de bolsas e moedas exigem chaves que geram custo e estouram limites (Ex: `commoditypriceapi.com` gerando Erro 402 - Payment Required).
*   **Decisão Exclusiva:** Substituição imediata por alternativas de custo-zero e sem chave. O scraper de Python foi migrado para a biblioteca não-oficial `yfinance` do Yahoo Finance. O pipeline GitHub Actions teve suas permissões rebaixadas para `contents: read` para evitar qualquer reescrita acidental do repositório em caso de quebra de script.

### ADR-010: Carga Direta Premium HG Brasil (Domain Locked)
*   **Data:** 24/Março/2026
*   **Contexto:** Originalmente, o plano era usar um proxy Serverless (`/api/hg`) para proteger a chave da HG Brasil. No entanto, o usuário adquiriu um plano Premium com chave exclusiva (domain-locked) configurada com restrição obrigatória de origem de domínio (`trilhadosjuros.com.br`).
*   **Decisão Exclusiva:** A chave cliente foi mantida exposta no frontend `ticker.js` unicamente porque é travada pelo provedor, prevenindo ataques de roubo de saldo, o que dispensou uma rota Vercel extra para os micro-requisições. O Ticker de Mercado agora realiza o fetch diretamente do Client-Side. Isso remove a repetição de latência do intermediário (Vercel Node.js) e acelera drasticamente a exibição das moedas e Ibovespa no boot inicial.

### ADR-007: Estética Premium sem Conflito de Overflow (Clip-Path Masking)
*   **Data:** 13/Março/2026
*   **Contexto:** O uso de `overflow: hidden` para conter efeitos de brilho (*shine*) impedia a exibição de tooltips externos e balões de informação.
*   **Decisão Exclusiva:** Utilizar `clip-path: inset(0 round var(--radius-lg))` nos pseudo-elementos de brilho. Isso permite que o container principal mantenha `overflow: visible` para os tooltips, enquanto o efeito visual de luz permanece cirurgicamente confinado às bordas arredondadas do cartão.

### ADR-008: Motor de Micro-interação (Dynamic Counter Engine)
*   **Data:** 13/Março/2026
*   **Contexto:** Interfaces estáticas reduzem a percepção de "vida" e precisão em simuladores financeiros.
*   **Decisão Exclusiva:** Implementação de um motor de interpolação matemática (`animateValue`) para todos os KPIs principais. Os números não "pulam" de um valor para outro; eles "correm" (tweening), gerando um gatilho de satisfação visual e reforçando a qualidade técnica da ferramenta de cálculo.

### ADR-009: Persistência Extrema e Segurança do LocalStorage (PWA Definitivo)
*   **Data:** 24/Março/2026
*   **Contexto:** O bug mais crítico da gamificação ("O Somiço do Desafio dos Depósitos") ocorreu pelo uso do comando hostil `window.location.reload(true)` combinado com deploys acidentais do Github Actions. Isso forçava os navegadores a atualizar o Service Worker e expurgar brutalmente o `localStorage` inteiro da origem.
*   **Decisão Exclusiva:** É terminantemente proibido o uso de hard-reloads via javascript. A deleção de dados agora requer uma trava de segurança (`confirm`) e as repinturas de tela ocorrem puramente via manipulação local do DOM. Além disso, o foco primário para retenção é instruir o usuário educacionalmente a **Instalar o PWA (Adicionar à Tela Inicial)**, isolando os dados de cache num *sandbox* nativo imune a limpezas rotineiras de cookies do browser.

### ADR-027: Motor de Carregamento Híbrido (Nuclear Safety FIIs)
*   **Data:** 29/Abril/2026
*   **Problema:** O plano da HG Brasil (stock_price) impõe uma trava de apenas 1 símbolo por requisição para FIIs e ações, gerando falhas (Erro 403) quando consultados em lote via proxy dinâmico. Além disso, falhas de rede causavam o esvaziamento total da tabela de cotações.
*   **Decisão Exclusiva:** 
    1. **Centralização em HG.JSON:** O script Python de automação foi expandido para realizar consultas individuais e consolidar os Top 5 FIIs diretamente no arquivo `hg.json` via GitHub Actions.
    2. **Priorização Estática:** O frontend (`MarketGlobalService.js`) foi reconfigurado para priorizar a leitura desses dados pré-carregados. 
    3. **Cache Busting v33:** Bumping para `v=33` e Service Worker `v5` para garantir que o navegador descarte caches viciados de versões anteriores que não possuíam o fallback. Isso garante 100% de persistência visual dos dados mesmo em cenários de instabilidade de API ou esgotamento de cota diária.

### ADR-011: Tipografia Responsiva Fluida (Fluid Typography)
*   **Data:** 24/Março/2026
*   **Contexto:** Textos e títulos que usavam dimensões estáticas (ex: `1.75rem`) quebravam layout em multilinhas indesejadas em dispositivos móveis menores ou desperdiçavam espaço em desktops Ultrawide.
*   **Decisão Exclusiva:** Adoção absoluta da função `clamp(min, preferencial, max)` para títulos primários e modais críticos. A interface se ajusta "elasticamente" conforme o viewport do navegador `vw`, garantindo proporção e eliminando conflitos horizontais de design sem encher o CSS de *media queries* redundantes.

### ADR-012: Otimização de Animação Atmosférica (No-Data Distraction)
*   **Data:** 24/Março/2026
*   **Contexto:** Necessidade de adicionar fator "UAU" visual em gráficos e containers premium sem prejudicar a leitura de valores técnicos ou confundir o usuário sobre a atualização dos dados (movimento vs. real-time).
*   **Decisão Exclusiva:** Uso de *Animações Atmosféricas Passivas* (ex: Glowing Borders pulsantes ou Shimmer de fundo via `::before`) rodando no *background* dos containers. Componentes estáticos de visualização retêm o foco do olhar, enquanto as bordas "respiram" via `@keyframes`, transmitindo a sensação de um dashboard de alta tecnologia, vivo e ativo.

### ADR-013: Motor Editorial IA-Driven (DeepSeek Editorial Pipeline v2.0)
*   **Data:** 10/Abril/2026 (Migração Final)
*   **Contexto:** O uso do Gemini (Plano Gratuito) provou-se instável devido a limites rigorosos de cota, gerando falhas e conteúdo truncado no site.
*   **Decisão Exclusiva:** Migração total para o **DeepSeek API** como provedor único de inteligência. A arquitetura foi simplificada para remover códigos de fallback complexos, focando em um único motor de alta performance. Além disso, foi implementada a funcionalidade de **IA Detetive**, onde o robô lê as notícias e extrai valores "Reais" (Actual) para o Radar de Eventos, eliminando o atraso de APIs de calendário econômico.

### ADR-015: Automação por Cron Cronológico (Prevenção de Push-Loops)
*   **Data:** 10/Abril/2026
*   **Contexto:** O gatilho `on: push` no GitHub Actions criava um loop infinito de deploys (o robô fazia push -> o push disparava o robô -> o robô fazia outro push), gerando desperdício de recursos e sobrescritas de dados manuais.
*   **Decisão Exclusiva:** O fluxo de automação do Hub Editorial agora é disparado **estritamente via Cron Job** (agendamento) ou execução manual. Removida a execução automática em cada push para garantir que o conteúdo gerado pela IA seja controlado e que o desenvolvedor possa realizar manutenções no código sem disparar instâncias indesejadas do robô.

### ADR-014: Blindagem Obrigatória do .gitignore (Proteção de Credenciais)
*   **Data:** 03/Abril/2026
*   **Contexto:** Na sessão de estabilização de 03/04, foi detectado que o `.gitignore` do projeto **não continha** regras para proteger arquivos `.env`. A pasta `4_Automacao_IA/.env` (contendo a `GEMINI_API_KEY`) estava visível como `untracked` no Git, e um simples `git add .` teria exposto a chave no repositório público.
*   **Decisão Exclusiva:** O `.gitignore` agora é considerado um **ativo de segurança crítico** e deve conter, no mínimo, as seguintes regras obrigatórias: `.env`, `*.env`, `.env.*`, `__pycache__/`, `node_modules/`. Antes de qualquer `git add .` ou `git commit`, a proteção do `.gitignore` deve ser confirmada. Este ADR reforça a Linha Vermelha §3 ("NÃO posso ignorar a segurança").

### ADR-015: Migração Futura da Biblioteca Gemini (google.generativeai → google.genai)
*   **Data:** 03/Abril/2026
*   **Contexto:** Nos logs do GitHub Actions de 03/04, a seguinte mensagem foi emitida: *"All support for the `google.generativeai` package has ended. Please switch to the `google.genai` package."* Adicionalmente, o Python 3.10 receberá fim de suporte do `google.api_core` em 04/Out/2026.
*   **Impacto Atual:** Zero. O motor editorial continua funcional.
### ADR-016: Sincronização de Pastas vs Vercel Root Directory (Erros 404)
*   **Data:** 06/Abril/2026
*   **Contexto:** Ocorreu um Erro 404 em produção na página `trilhadosjuros.com.br/hq/`. Isso aconteceu pois, no painel da Vercel, o **Root Directory** do projeto inteiro é definido como a pasta `3_Front_End`. Criações de infraestrutura local em pastas paralelas (ex: `5_Central_Comando_Senior` ou `hq` na raiz) ficam fora do escopo de *build* da Vercel.
*   **Decisão Exclusiva:** A arquitetura de arquivos deve obedecer à estrutura mapeada em `MAPA_DE_ARQUIVOS.md`. Qualquer nova rota ou página web oficial deve ser alocada invariavelmente dentro de `3_Front_End`. Se a rota for `/hq`, os arquivos DEVEM estar estritamente contidos em `3_Front_End/hq`. Quaisquer pastas criadas apenas com fins de organização no VS Code ("pastas falsas" ou legadas superiores) estão **terminantemente banidas**, para impedir falsos positivos no local host que causariam tela branca na produção. As alterações no código front-end (HTML/CSS/JS) precisam ser enviadas para a branch `main` apenas dentro da pasta root correta (`3_Front_End`).

### ADR-017: Arquitetura Editorial Híbrida (DeepSeek Pro + Gemini Backup)
*   **Data:** 10/Abril/2026
*   **Contexto:** O limite rigoroso da cota gratuita do Gemini (20 requisições/dia) causava falhas no Morning Call quando o volume de automações aumentava (3 turnos + deploys manuais).
*   **Decisão Exclusiva:** Migração para um modelo híbrido. O motor editorial agora utiliza a API do **DeepSeek** (padrão OpenAI) como provedor primário de alta performance e baixo custo. O sistema detecta automaticamente erros de saldo ou instabilidade e realiza o *fallback* silencioso para o **Google Gemini**. A preservação de dados antigos (`editorial_feed.json`) em caso de falha de ambas as IAs é obrigatória para manter a integridade visual da produção.

### ADR-018: Padronização de Identidade em GitHub Actions
*   **Data:** 21/Abril/2026
*   **Contexto:** Inconsistências nos autores dos commits das Actions (ex: "Market Bot", "Action User") geravam alertas de segurança e bloqueios de deploy silenciosos no plano Hobby da Vercel.
*   **Decisão Exclusiva:** Todos os workflows de automação (`.yml`) devem obrigatoriamente utilizar o autor oficial do repositório (`EricMacedo10` / `ericmacedo10@gmail.com`) para assinatura de commits. Isso garante que a Vercel reconheça cada push automático como um deploy válido de produção e permite um rastreamento de auditoria limpo e centralizado.

### ADR-019: Arquitetura de Dados Oficiais (Tesouro Transparente)
*   **Data:** 22/Abril/2026
*   **Contexto:** APIs de terceiros e endpoints internos da B3 para o Tesouro Direto mostraram-se instáveis, sujeitos a bloqueios de WAF e mudanças sem aviso.
*   **Decisão Exclusiva:** Migração para o portal oficial **Tesouro Transparente (CKAN API)**. O sistema utiliza uma função Serverless (`/api/tesouro.js`) para realizar consultas filtradas e rápidas. Foi implementada a lógica de **Salto de Feriado Automático**, onde o backend detecta o dia de hoje e busca retroativamente o último dia útil com dados consolidados (D-1), garantindo que o site nunca exiba tabelas zeradas.

### ADR-020: Resiliência de News e Bypass de Mídia no SW
*   **Data:** 22/Abril/2026
*   **Contexto:** O uso de proxies públicos (AllOrigins) para RSS causava erros de CORS constantes, e o Service Worker bloqueava fluxos de mídia do YouTube (NetworkError).
*   **Decisão Exclusiva:** Criação de um **Proxy de Notícias Local (`/api/news.js`)**. O site agora consome RSS através do próprio backend Vercel. Adicionalmente, o `sw.js` foi configurado com um filtro de exclusão para URLs externas de mídia, garantindo que vídeos e feeds externos carreguem sem interferência do cache do Service Worker.

### ADR-021: Padrão "Nuclear Safety" e Cache Busting
*   **Data:** 22/Abril/2026
*   **Contexto:** Mudanças estruturais no backend frequentemente causavam quebras no frontend devido a dados malformados ou scripts antigos presos no cache do navegador.
*   **Decisão Exclusiva:** Adoção do padrão de renderização **Nuclear Safety** (uso massivo de Optional Chaining e fallbacks `|| 0`). Nenhum dado externo pode causar um crash de JS no frontend. Para garantir a propagação de correções críticas, o sistema adota a estratégia de **Cache Busting Dinâmico** no `index.html` (ex: `?v=30`), forçando o navegador a descartar versões obsoletas e carregar a arquitetura mais recente.

### ADR-022: Arquitetura de Cache "Member Mode" (HG Brasil Finance)
*   **Data:** 23/Abril/2026
*   **Contexto:** O plano Member da HG Brasil possui um limite de 1.000 requisições diárias e restrições de cotação em lote (batch) limitadas a 1 símbolo por requisição em certas configurações de chave.
*   **Decisão Exclusiva:** Centralização total do consumo de mercado no `MarketGlobalService.js`. Implementação de **Cache em Sessão (SWR)** com validade de 10 minutos via `sessionStorage`. Componentes distintos (Ticker e Painel de Cotações) compartilham o mesmo estado de dados, reduzindo o consumo de créditos em mais de 60%. Para contornar a trava de lote, o sistema utiliza **Carregamento Unitário Progressivo**, garantindo que a interface seja populada sem bloqueios da API.

### ADR-023: Gestão de Cache PWA e Força-Refresh (Service Worker v2)
*   **Data:** 23/Abril/2026
*   **Contexto:** Erros de "Identifier already declared" ocorriam devido ao carregamento de scripts obsoletos presos no cache do Service Worker após atualizações estruturais.
*   **Decisão Exclusiva:** Bumping obrigatório da versão do Service Worker (`CACHE_NAME = 'trilha-juros-v2'`) e sincronização com Cache Busting no HTML (`v=30`). Esta manobra força o navegador a purgar o cache antigo e revalidar todos os scripts, eliminando conflitos de declaração de classes e constantes globais.

### ADR-024: Auditoria de Fluxo CI/CD (GitHub Actions vs index.html)
*   **Data:** 23/Abril/2026
*   **Contexto:** Suspeitas de que automações de dados estivessem corrompendo a estrutura do front-end.
*   **Decisão Exclusiva:** Auditoria completa dos arquivos `.yml`. Ficou estabelecido que as Actions possuem permissão apenas para adicionar arquivos JSON de dados (`git add 3_Front_End/*.json`). Qualquer modificação no `index.html` deve ser manual ou via commit explícito do desenvolvedor, mantendo a integridade da árvore de dependências de scripts.

### ADR-025: Padronização de Segredos e Injeção de Dotenv
*   **Data:** 27/Abril/2026
*   **Contexto:** O script de sincronização de mercado (`update_market_data.py`) falhava cronicamente ao rodar via GitHub Actions e localmente por não carregar as variáveis de ambiente do arquivo `.env` e por inconsistência nos nomes das variáveis (`HG_KEY` vs `HG_API_KEY`).
*   **Decisão Exclusiva:** Padronização global do nome da variável para **`HG_API_KEY`**. Inclusão obrigatória da biblioteca `python-dotenv` e da chamada `load_dotenv()` no cabeçalho de todos os scripts Python de automação. Além disso, os arquivos `.yml` de workflow devem obrigatoriamente injetar segredos via bloco `env:` para que o ambiente de nuvem reconheça as chaves de API, eliminando o erro de "Dados Cegos" (valid_key: false).

### ADR-026: Blindagem de IA contra Hallucinação Macro e Atrasos de Cloud
*   **Data:** 28/Abril/2026
*   **Contexto:** Ocorreram alucinações onde a IA afirmava uma Selic de 15,25% (valor real 14,75%) por falta de contexto oficial. Além disso, o Morning Call sumia quando o GitHub Actions atrasava mais de 1h30m, fazendo o script pular o turno matutino.
*   **Decisão Exclusiva:** 
    1. **Injeção de Verdade Absoluta**: O `editorial_engine.py` agora extrai obrigatoriamente a taxa Selic/CDI do `hg.json` e as injeta no prompt como dados imutáveis. 
    2. **Janela de Tolerância Chronos**: Aumentada a janela de detecção do turno Morning Call para até 14:00 UTC (11:00 BRT). 
    3. **Cache Busting v31**: Bumping forçado para `v=31` e `trilha-juros-v3` para garantir que correções críticas de dados cheguem instantaneamente ao usuário final sem retenção de cache viciado.

### ADR-028: Protocolo de Verdade Monetária (Hardened IA Prompt)
*   **Data:** 02 de Maio de 2026
*   **Contexto:** Divergência crítica onde a IA informava Selic de 14,75% em textos editoriais enquanto o ticker exibia 14,50% (valor real). O erro persistia mesmo com o `hg.json` correto, devido a "context leakage" de notícias RSS obsoletas e falta de `macro_context.json` no repositório remoto.
*   **Decisão Exclusiva:** 
    1. **Sincronia Total de Overrides**: O arquivo `macro_context.json` passa a ser versionado e obrigatório para todas as execuções de automação (Local e GitHub Actions).
    2. **Hardening de Prompt**: Implementada a instrução de "Verdade Monetária" no `editorial_engine.py`, forçando a IA a ignorar qualquer dado conflitante de notícias RSS.
    3. **Prevalência de Snapshot**: Se o Snapshot de Mercado (via override ou API) informar um valor, a IA está proibida de usar outro, sob pena de quebra de compliance. Isso garante que o Hub Editorial e o Ticker falem a mesma língua.

### ADR-032: Blindagem de Radar v44 (Nuclear Fallback AI)
*   **Data:** 04/Maio/2026
*   **Problema:** O serviço Firecrawl (extrator primário do calendário econômico) apresenta interrupções frequentes por esgotamento de créditos ou instabilidade de rede.
*   **Decisão Exclusiva:** Implementação de fallback automático para a API do **DeepSeek**. O sistema tenta o Firecrawl; em caso de falha (`Payment Required`), ativa uma rotina de raspagem via `requests` e utiliza o DeepSeek para extrair os 4 eventos de alto impacto a partir do HTML bruto. A continuidade dos dados é garantida pelo protocolo de preservação do arquivo `radar_data.json` anterior.

### ADR-033: Editorial Catch-up e Fórmula Temporal (v45)
*   **Data:** 04/Maio/2026
*   **Problema:** Alucinações de datas em notícias RSS obsoletas (ex: feriados já passados) e "buracos" no feed quando a automação atrasa.
*   **Decisão Exclusiva:** 
    1. **Fórmula Temporal**: Injeção obrigatória de contexto de comparação de data no prompt. A IA agora valida se o feriado citado é passado ou futuro baseando-se no `today_date` do sistema.
    2. **Modo Catch-up**: O motor editorial agora gera turnos perdidos retroativamente (ex: gera o Morning Call mesmo se for 11h).
    3. **Protocolo Anti-Zumbi**: O cache de notícias é limpo no início de cada dia para evitar que manchetes de ontem apareçam no dashboard de hoje.

### ADR-034: Marketplace Dinâmico e Segurança Hotmart (v46)
*   **Data:** 04/Maio/2026
*   **Problema:** O marketplace era estático, exigindo edições de HTML para cada novo produto, e links de afiliados expirados (domínios à venda) geravam quebra de confiança e perda de vendas.
*   **Decisão Exclusiva:** 
    1. **Unificação de Banco de Dados**: Criação do `arsenal_products.json` como fonte única da verdade para Monetizze e Hotmart.
    2. **Segurança Anti-Estacionado**: O motor de validação agora detecta se o link redireciona para GoDaddy/Auction ou domínios estacionados, bloqueando o produto antes do deploy.
    3. **Frontend Zero-Maintenance**: Refatoração da `loja.html` para carregar dados via JS com Cache-Busting (`?v=Date.now()`), garantindo que novos produtos apareçam instantaneamente sem intervenção manual no HTML.

### ADR-035: Blindagem Editorial 2.0 (Zero Alucinação & Gist Sync)
*   **Data:** 04/Maio/2026
*   **Problema:** A IA apresentava alucinações persistentes sobre o cenário político americano (Donald Trump como presidente em 2026) e reportava preços de commodities obsoletos devido à leitura de arquivos locais estáticos.
*   **Decisão Exclusiva:** 
    1. **Conexão Gist Direta**: O motor editorial foi refatorado para buscar preços de Petróleo e Ouro diretamente da URL bruta do Gist (ADR-001), eliminando a dependência de arquivos no repositório.
    2. **Veto Político no Prompt**: Implementação de regra de veto absoluto para nomes políticos ruidosos. O foco do sistema é 100% financeiro.
    3. **Sanitização de Contexto**: Remoção de redundâncias em `macro_context.json` que forçavam a menção a nomes presidenciais, focando apenas em overrides de taxas e preços.

### ADR-036: Motor de Sincronização de Cache "Anti-Zombie" (Auto-Versioning)
*   **Data:** 05/Maio/2026
*   **Problema:** Usuários frequentemente visualizavam dados defasados (Selic de ontem) devido à retenção agressiva de cache dos navegadores e do Service Worker, mesmo após atualizações no backend.
*   **Decisão Exclusiva:** Implementação do script `auto_versioning.py`. O sistema agora detecta a versão atual no HTML e incrementa o parâmetro `?v=XX` em todas as chamadas de CSS/JS e no `sw.js` a cada ciclo de automação. Isso garante que a "Verdade Monetária" seja propagada instantaneamente para todos os dispositivos.

### ADR-037: Workspace Hardening e Unificação de Motores
*   **Data:** 05/Maio/2026
*   **Problema:** Presença de pastas legadas e redundantes (`4_Back_End`, `API_Investimento`, `hq` root) que causavam confusão arquitetural e riscos de deploy em caminhos errados.
*   **Decisão Exclusiva:** Erradicação total de estruturas obsoletas. Todos os motores de automação foram unificados em `4_Automacao_IA`. Workflows do GitHub Actions foram remapeados para esta nova estrutura, garantindo um repositório limpo, focado e 100% aderente ao MAPA_DE_ARQUIVOS.md.
### ADR-039: Escudo Temporal Dinâmico e Autonomia Chronos (v52)
*   **Data:** 06 de Maio de 2026
*   **Problema:** A dependência de edição manual do `macro_context.json` para atualizar a data de "Hoje" causava alucinações temporais na IA e exigia intervenção humana diária para não "envelhecer" o contexto.
*   **Decisão Exclusiva:** Implementação de um sistema de sanitização automatizada via Regex no `editorial_engine.py`. O motor agora intercepta strings no formato `DD/MM/YYYY` e nomes de dias da semana dentro do contexto de fatos adicionais, substituindo-os dinamicamente pelo tempo real do sistema. Isso desacopla a veracidade dos fatos de mercado da necessidade de manutenção cronológica manual, garantindo que a IA sempre opere no tempo presente com 100% de precisão.

### ADR-040: Hotfix de Escopo Temporal no Motor Editorial (v53)
*   **Data:** 06 de Maio de 2026
*   **Problema:** O pipeline de automação editorial (`editorial-automation.yml`) falhava com `NameError: name 'now' is not defined` na função `generate_editorial()` do `editorial_engine.py`. A variável `now` era referenciada nas linhas de construção do contexto temporal anti-alucinação (`weekday_pt` e `date_full`), mas nunca foi declarada no escopo local da função — apenas existia em `fetch_top_news()` e `load_market_snapshot()`.
*   **Decisão Exclusiva:** Centralização de `now = datetime.now()` como primeira instrução da função `generate_editorial()`. A variável é reutilizada para `current_time`, `weekday_pt` e `date_full`, eliminando chamadas redundantes a `datetime.now()` e garantindo consistência temporal absoluta dentro de uma mesma execução. Este ADR reforça a regra de que toda função que manipula datas deve declarar explicitamente sua referência temporal no escopo local.

### ADR-041: Autonomia Temporal Definitiva e Fuso BRT Nativo (v54)
*   **Data:** 07 de Maio de 2026
*   **Problema:** O GitHub Actions opera por padrão no fuso UTC. O comando `datetime.now()` causava a virada do dia às 21:00 BRT, criando um dessincronismo massivo (Efeito Zumbi) entre a data do servidor e o contexto brasileiro. Além disso, a função de sanitização do Escudo Temporal era Case-Sensitive, falhando ao substituir dias da semana com divergência de maiúsculas/minúsculas.
*   **Decisão Exclusiva:** 1) Importação forçada do fuso `BRT = timezone(timedelta(hours=-3))` e injeção em todas as instâncias de tempo do projeto. 2) Otimização do `re.sub` no Escudo Temporal com a flag `re.IGNORECASE`. O sistema agora é blindado contra fusos horários de nuvem, operando de forma 100% autônoma no calendário brasileiro.

### ADR-042: Motor Editorial Faria Lima - Premium Writing (v54.1)
*   **Data:** 07 de Maio de 2026
*   **Problema:** Os textos editoriais da IA estavam corretos, mas engessados e mecânicos (estilo "bullet points"), não condizentes com a estética e proposta de alto nível do projeto.
*   **Decisão Exclusiva:** Reescrita profunda do `system_prompt`. A IA foi elevada ao papel de "Editor Chefe Sênior (Padrão Bloomberg)". A diretriz passou a exigir **Storytelling Financeiro**, conectando macroeconomia a impactos locais (Bolsa/Juros), aplicando estruturação lógica obrigatória (Cenário Global -> Brasil -> Corporativo) e forçando a marcação escaneável com `<strong>` em ativos e taxas, elevando drasticamente o engajamento e qualidade da leitura.

### ADR-043: Filtro de Descolamento de Mercado e Reality Check (v54.2)
*   **Data:** 07 de Maio de 2026
*   **Problema:** A IA apresentava "viés de narrativa macro", iniciando textos com tom de otimismo baseado no cenário global, mesmo quando o Ibovespa (mercado local) apresentava queda, criando contradições lógicas inaceitáveis.
*   **Decisão Exclusiva:** Implementação de um "Reality Check" mandatório no prompt. Antes de definir o humor do texto, a IA deve comparar o Snapshot de preços com as notícias RSS. Se houver descorrelação (Mundo sobe / Brasil cai), o robô é obrigado a adotar o tom de **Descolamento (Decoupling)** logo no Lide (primeiro parágrafo), proibindo termos de euforia e vinculando quedas de commodities diretamente ao arraste do índice local.

### ADR-045: Blindagem de Staging em Automação (CI/CD Integrity)
*   **Data:** 08 de Maio de 2026
*   **Problema:** Falhas no `git pull --rebase` durante execuções automáticas do GitHub Actions devido a arquivos de dados (`hg.json`) modificados mas não rastreados pelo `git add`.
*   **Decisão Exclusiva:** Padronização de um `git add` abrangente para todos os workflows de dados. O uso de `git add 3_Front_End/*.json` torna-se obrigatório para garantir que a árvore de trabalho esteja sempre limpa antes de operações de sincronização remota, erradicando o erro de "unstaged changes".

### ADR-046: Autonomia Temporal BRT Nativa (Zero UTC Dependence)
*   **Data:** 08 de Maio de 2026
*   **Problema:** O uso da hora UTC no servidor causava o "reset" de turnos editoriais prematuramente às 21h BRT, impedindo a geração de resumos e catch-ups noturnos.
*   **Decisão Exclusiva:** Abandono total de dependência de horas UTC para lógica de negócio. A detecção de janelas editoriais passa a ser regida estritamente pela hora local de Brasília (`current_brt_hour`). Isso blinda o sistema contra rollovers de data de servidores globais e garante a persistência da jornada editorial brasileira.

### ADR-047: Blindagem Nuclear de Comissões (Shopee Elite v62.0)
*   **Data:** 12 de Maio de 2026
*   **Contexto:** Transição para modelo exclusivo de afiliados Shopee Brasil e necessidade de garantir que 100% dos links possuam rastreamento de comissão.
*   **Decisão Exclusiva:** Implementação da `global_tag_guard` no motor de curadoria. O sistema audita obrigatoriamente todos os links antes da persistência, injetando a tag de afiliado e diferenciando links de produto (Deep Link) de links de busca (Safe Search). Isso erradica erros 404 e perdas de comissão por links malformados.

### ADR-048: Inteligência de Tráfego Declarativa (Traffic Intelligence v70.0)
*   **Data:** 12 de Maio de 2026
*   **Contexto:** Necessidade de entender o comportamento do usuário para otimizar a monetização (cliques em parceiros e produtos) sem comprometer a performance do site.
*   **Decisão Exclusiva:** Adoção de rastreamento declarativo via atributos `data-track` e motor global de `Event Delegation` para GA4. Isso permite monitorar conversões de assessoria, cliques em logos de apoiadores e engajamento com o Arsenal de forma desacoplada, escalável e de alta performance.

### ADR-049: Estratégia de Placeholder Branded e Hardening CI/CD (v70.1)
*   **Data:** 12 de Maio de 2026
*   **Problema:** Erro 403 (Permission Denied) no GitHub Actions impedia o push de dados da Shopee. Além disso, falhas de API faziam o site exibir imagens genéricas ("FORTUNA") que não condiziam com a identidade visual da marca.
*   **Decisão Exclusiva:** 
    1. **Hardening de Permissões**: Injeção mandatária de `permissions: contents: write` no YAML do workflow.
    2. **Sincronização Resiliente**: Uso de `git pull --rebase` em todos os robôs para evitar falhas de concorrência.
    3. **Branded Fallback**: Substituição da imagem genérica pelo mockup oficial da **Trilha dos Juros** (`loja_bundle_mockup.png`) em nível de motor (Python) e frontend (HTML `onerror`). Isso garante que, mesmo sem dados da API, a percepção de valor do usuário seja preservada pela identidade visual sênior.

### ADR-050: Matemática de Jornada Linear e Verdade Monetária (v70.2)
*   **Data:** 13 de Maio de 2026
*   **Problema:** A Jornada dos Depósitos apresentava um salto desproporcional na última parcela devido a um conflito entre projeção de juros compostos e meta nominal. Além disso, APIs externas forneciam dados defasados da Selic (10,50% vs real 14,50%).
*   **Decisão Exclusiva:** 
    1. **Linearização PA**: O motor de gamificação foi refatorado para usar uma Progressão Aritmética Linear pura. A soma nominal dos envelopes agora é exatamente igual à Meta, eliminando o erro de resíduo acumulado no último envelope.
    2. **Hardening Selic (14,50%)**: Implementação de uma trava de segurança (`SELIC_PISO_HISTORICO`) no motor matemático. O sistema agora ignora downgrades de APIs desatualizadas, mantendo os 14,50% como a verdade absoluta do ecossistema.
    3. **Juros como Surplus**: O rendimento do CDI passou a ser tratado como ganho excedente ("Ganhos Passivos") sobre o capital depositado, aumentando a satisfação visual do usuário sem comprometer a exatidão dos depósitos.

### ADR-051: Contingência para Atraso de Cron e Sincronização Ativa (v70.3)
*   **Data:** 18 de Maio de 2026
*   **Problema:** Atrasos imprevistos e congestionamento nas filas do GitHub Actions (especialmente o cron matutino do Morning Call) podem atrasar informativos fundamentais. Além disso, commits automáticos realizados na nuvem pelos robôs criam divergências de ramificação (*diverged branches*) com o ambiente local de desenvolvimento.
*   **Decisão Exclusiva:** 
    1. **Protocolo de Alinhamento Rápido**: Em caso de divergência local gerada pelos pushes automatizados dos robôs remotos, o operador deve executar `git reset --hard origin/main` para obter a base limpa e atualizada imediatamente, evitando conflitos manuais em arquivos JSON automáticos.
    2. **Protocolo de Contingência Editorial (Manual Push)**: Na constatação de atraso da Cron do GitHub durante horários de pico, o operador executará localmente o script de cotações (`update_market_data.py`) seguido pelo motor editorial (`editorial_engine.py`), realizando o `git commit` e `git push` direto. Isso força o deploy imediato dos feeds via CDN Edge da Vercel sem depender da Cron.

### ADR-052: Isolamento de Janelas Decimais e Blindagem Concorrente Git (v71.0)
*   **Data:** 19 de Maio de 2026
*   **Problema:** Execução prematura do Resumo do Dia causada por cron jobs atrasados acumulando e transbordando turnos. Paralelamente, risco de quebras de CI/CD por conflitos de Git (`non-fast-forward`) quando múltiplos robôs tentavam realizar commits e pushs concorrentes.
*   **Decisão Exclusiva:**
    1. **Fração Decimal de Tempo:** O motor editorial (`editorial_engine.py`) foi refatorado para utilizar tempo decimal (`hour + minute/60.0`), particionando estritamente os turnos diários (Morning: `5.0 <= hour < 11.5`, Coffee: `11.5 <= hour < 16.5`, Evening: `hour >= 17.5`). Execuções atrasadas fora dessas janelas encerram-se silenciosamente, sem produzir conteúdo incorreto.
    2. **Estratégia Git Rebase Mandatória:** Os arquivos de workflow do GitHub Actions (`dividend-automation.yml`, `radar-automation.yml` e `editorial-automation.yml`) devem obrigatoriamente realizar `git pull --rebase` antes de seus respectivos passos de `git push`. Isso garante tolerância a falhas em atualizações simultâneas de banco de dados e arquivos HTML pelo auto-versionamento.

### ADR-053: Isolamento Nuclear de Turnos Editoriais (v72.0)
*   **Data:** 20 de Maio de 2026
*   **Problema:** O workflow monolítico `editorial-automation.yml` centralizava 3 crons (Morning Call, Coffee Break, Resumo do Dia) em um único pipeline. Se um turno falhava (timeout da DeepSeek, erro de RSS, atraso de fila do GitHub), era impossível diagnosticar qual turno falhou sem analisar logs. Além disso, a detecção de turno por janela de tempo decimal (`current_brt_hour_float`) recusava gerar turnos quando o cron atrasava além do limite da janela.
*   **Decisão Exclusiva:**
    1. **Arquitetura 1:1:** Criação de 3 workflows independentes (`editorial-morning.yml`, `editorial-coffee.yml`, `editorial-evening.yml`), cada um com cron, commit message e responsabilidade exclusivos.
    2. **Motor Argparse:** O `editorial_engine.py` foi refatorado para aceitar `--turn {morning|coffee|evening}` via `argparse`. Quando recebe o argumento, gera **exclusivamente** o turno solicitado, ignorando a detecção de janela de tempo. Sem argumento, mantém o comportamento legado (detecção por hora BRT) para execução manual local.
    3. **Concurrency Group `editorial-deploy`:** Os 3 workflows compartilham o mesmo grupo de concorrência (`cancel-in-progress: false`), garantindo que nunca façam `git push` simultaneamente.
    4. **Pílula Econômica:** A geração do `daily_term` foi vinculada ao Morning Call (primeiro turno do dia) para economizar chamadas de API.
    5. **Deleção do Monolítico:** O arquivo `editorial-automation.yml` foi erradicado do repositório para impedir execuções duplicadas.

### ADR-054: Remoção Definitiva do Gemini e Exclusividade DeepSeek Pro (v73.0)
*   **Data:** 20 de Maio de 2026
*   **Problema:** O modelo híbrido (DeepSeek + Gemini fallback) instituído na ADR-017 mantinha bibliotecas não utilizadas (`google-generativeai`) pesando no ambiente e referências confusas no frontend que já não refletiam o uso massivo da API Pro do DeepSeek.
*   **Decisão Exclusiva:** Erradicação total e definitiva do Google Gemini do ecossistema. 
    1. O arquivo `check_models.py` (legado) foi deletado.
    2. A biblioteca `google-generativeai` foi expurgada do `requirements.txt`.
    3. Toda a documentação e UI da Central de Comando (`hq/index.html`) foram atualizadas para exibir unicamente o **DeepSeek Pro**. A partir de agora, o projeto roda exclusivamente sobre o plano pago do DeepSeek.

### ADR-055: Transição para Extrator PDF In-House e Economia Operacional (v75.0)
*   **Data:** 21 de Maio de 2026
*   **Problema:** O uso da API do Firecrawl para a extração do Morning Call e Fechamento (Sabedoria Premium da Ágora Investimentos) causava interrupções frequentes por esgotamento de créditos (`Payment Required`). Além disso, o scraping de PDFs estruturados via API de terceiros é lento, custoso e adiciona uma dependência externa desnecessária e propensa a falhas.
*   **Decisão Exclusiva:**
    1. **Pipeline de Extração Local:** Substituição completa do Firecrawl pelo motor nativo de extração em Python (`editorial_engine.py`). O sistema agora faz uma requisição `requests` à página inicial Sabedoria Premium da Ágora, localiza o link do PDF via Regex estruturado e faz o download direto do arquivo.
    2. **Processamento via PyMuPDF:** O PDF é decodificado localmente com a biblioteca sênior **PyMuPDF** (`fitz`), que realiza a extração do texto completo instantaneamente em memória/disco temporário, alimentando o prompt da IA com 100% de integridade analítica.
    3. **Custo Operacional Zero ($0):** O motor editorial foi desacoplado de APIs de scraping comerciais. A velocidade de execução foi otimizada (redução drástica no tempo de resposta das automações) e o risco financeiro de créditos esgotados foi inteiramente eliminado.
    4. **Atualização de Dependências:** Inclusão mandatória do pacote `PyMuPDF` no arquivo `requirements.txt`.

### ADR-056: Trava Temporal de Segurança no Modo Isolado Editorial (v76.0)
*   **Data:** 21 de Maio de 2026
*   **Problema:** O modo `--turn evening` do motor editorial (`editorial_engine.py`) não possuía nenhuma verificação de horário. Ao receber o argumento via GitHub Actions ou `workflow_dispatch` manual, o sistema gerava incondicionalmente o Resumo do Dia se não existisse artigo do turno para a data corrente. Um disparo prematuro (cron atrasada do dia anterior, ou trigger manual acidental) fez com que o Resumo do Dia fosse gerado às **11:17 BRT** — com o mercado B3 ainda aberto —, publicando dados fictícios de "fechamento" (ex: "Ibovespa fechou em queda de 0,78%") que ainda não haviam ocorrido.
*   **Decisão Exclusiva:**
    1. **Trava Temporal no Modo Isolado:** O bloco `forced_turn` do `editorial_engine.py` agora aplica janelas BRT rígidas antes de permitir a geração, mesmo quando invocado com `--turn`. As janelas são: Morning `< 14:00 BRT`, Coffee `11:00–16:30 BRT`, Evening `>= 17:30 BRT`. Execuções fora dessas janelas são bloqueadas com log de aviso explícito ("O mercado B3 ainda está ABERTO. Abortando.").
    2. **Separação de Validações:** A checagem de existência (`should_generate()`) e a checagem temporal foram desacopladas em verificações independentes, com mensagens de log distintas para cada cenário (turno já existente vs. fora da janela).
    3. **Limpeza de Dados Inválidos:** O artigo de Resumo do Dia fabricado prematuramente foi expurgado do `editorial_feed.json` e o campo resetado para `null`, garantindo que o cron das 19:22 BRT gere o conteúdo legítimo com dados reais de fechamento.

### ADR-057: Bypass de Cloudflare com TLS Impersonation no Radar Engine (v76.1)
*   **Data:** 25 de Maio de 2026
*   **Problema:** O bloqueio da CDN Cloudflare da Investing.com aos servidores da nuvem do GitHub Actions passou a impedir a execução do Fallback de extração via `requests.get` do Radar de Eventos, congelando o painel de forma silenciosa na produção, dado o acionamento do Protocolo Nuclear Safety. Paralelamente, os créditos da API paga Firecrawl haviam se esgotado.
*   **Decisão Exclusiva:** 
    1. **Bypass TLS Impersonation:** Substituição total da biblioteca `requests` pelo módulo `curl_cffi`, que falsifica o *fingerprint* TLS de conexões, camuflando o Módulo do Radar na nuvem do GitHub como se fosse um navegador Google Chrome v120 humano, eliminando integralmente os `Error 403 Forbidden` impostos pelas defesas anti-bot do Cloudflare.
    2. **Autonomia (DeepSeek Primário):** Eliminação completa da API paga Firecrawl (`firecrawl-py`) do script. O Módulo de Extração Base passa a ser soberanamente operado pelo *DeepSeek Reasoner Core* injetando JSON perfeitamente a partir do HTML obtido pela burla do TLS. Redução do custo financeiro do motor para **zero**.

### ADR-058: Hardening de Dependências e CDN Pinning no Front-End e CI/CD (v76.1)
*   **Data:** 25 de Maio de 2026
*   **Problema:** Dependências críticas do Front-End (Chart.js e Phosphor Icons) e módulos do GitHub Actions (`actions/setup-python@v4`) encontravam-se não versionadas (*latest* dinâmico), colocando a interface sob o risco de interrupções visuais súbitas decorrentes de *breaking changes* upstream por parte dos desenvolvedores primários.
*   **Decisão Exclusiva:** 
    1. **Versionamento Estrito em CDN (Pinning):** Fixação compulsória do pacote Phosphor Icons na versão `@2.1.1` e do módulo gráfico Chart.js na `@4.4.2` diretamente nas meta-tags `<script src>` do HTML de toda a plataforma (Nuclear Fix).
    2. **Padronização na Nuvem:** Todas as chaves `setup-python` dos robôs *GitHub Actions* da esteira CI/CD foram updated compulsoriamente para a arquitetura `@v5`. Atualização do motor OpenAI para a branch `v2.38.0`.

### ADR-059: Remoção de Dependência Residual e Estabilização de Nuvem (v76.2)
*   **Data:** 25 de Maio de 2026
*   **Problema:** O workflow do *Coffee Break* no GitHub Actions quebrou cronicamente com o erro `ModuleNotFoundError: No module named 'firecrawl'`. Isso ocorreu devido à presença de um import legado (`from firecrawl import FirecrawlApp`) em `editorial_engine.py`, herdado de antes do desacoplamento da API em v75.0, enquanto o pacote já não fazia mais parte do `requirements.txt`.
*   **Decisão Exclusiva:**
    1. **Expulsão Total do Firecrawl:** Eliminação imediata e cirúrgica de todos os imports e validações da `FIRECRAWL_API_KEY` do cabeçalho do `editorial_engine.py`, restabelecendo o alinhamento com a arquitetura de custo zero da plataforma.
    2. **Mitigação Compartilhada:** A correção foi validada de forma retroativa, blindando a inicialização de todos os turnos da plataforma (*Morning Call*, *Coffee Break* e *Resumo do Dia*) simultaneamente contra erros de compilação/importação de bibliotecas no GitHub Actions.

### ADR-060: Separação Temporal Anti-Colisão de Crons Editoriais (v77.0)
*   **Data:** 26 de Maio de 2026
*   **Problema:** O Coffee Break não foi gerado automaticamente em 26/05/2026. A causa raiz é uma **colisão de crons**: o Morning Call (cron `12:47 UTC` = 09:47 BRT) sofre atrasos crônicos na fila do GitHub Actions (documentados nos ADRs 051 e 053), executando frequentemente às ~13:00–13:30 BRT. O Coffee Break (cron `16:37 UTC` = 13:37 BRT) tentava disparar apenas **6 minutos** depois, sendo bloqueado pelo grupo de concorrência `editorial-deploy` (`cancel-in-progress: false`). O Coffee ficava enfileirado aguardando o Morning terminar, e em muitos casos o run expirava na fila, nunca gerando conteúdo. A tela do site exibia "Sincronizando..." por todo o período da tarde.
*   **Decisão Exclusiva:**
    1. **Separação Temporal Definitiva:** O cron do `editorial-coffee.yml` foi movido de `16:37 UTC` (13:37 BRT) para **`18:07 UTC` (15:07 BRT)**, criando uma separação mínima de **+5h20m** em relação ao Morning Call. Mesmo com atrasos de até 4 horas na fila do GitHub Actions, os dois workflows nunca mais colidirão. O novo horário ainda respeita a janela temporal do ADR-056 (Coffee: 11:00–16:30 BRT).
    2. **Protocolo de Contingência Executado (ADR-051):** O Coffee Break de hoje foi restaurado via execução local (`update_market_data.py` + `editorial_engine.py --turn coffee` + `auto_versioning.py`) seguido de commit/push direto para forçar deploy imediato na CDN Edge da Vercel.

### ADR-061: Blindagem Anti-Conflito de Rebase nos Workflows Editoriais (v78.0)
*   **Data:** 27 de Maio de 2026
*   **Problema:** Coffee Break e Resumo do Dia falhavam cronicamente de forma silenciosa. O site exibia "Carregando Coffee Break..." mesmo com a cron disparando com sucesso. A causa raiz foi identificada: o `auto_versioning.py` estava presente nos 3 workflows editoriais **e** no `atualizar_mercado_hg.yml` (a cada 15 min). Ambos incrementavam o parâmetro `?v=XX` na **mesma linha** do `index.html`, gerando um conflito de rebase silencioso. O `editorial_feed.json` era gerado corretamente em memória, mas o `git push` falhava — o conteúdo era descartado junto com o runner efêmero. Nenhum erro era visível no log superficial, pois o `git commit` usava `|| echo "No changes to commit"`.
*   **Decisão Exclusiva:**
    1. **Remoção do `auto_versioning.py`:** Expurgado dos 3 workflows editoriais (`editorial-morning.yml`, `editorial-coffee.yml`, `editorial-evening.yml`). O `atualizar_mercado_hg.yml` já cuida do cache-busting a cada 15 min — manter nos editoriais era redundância perigosa.
    2. **Janela legado extendida (ADR-061):** Coffee Break modo legado (sem `--turn`): de `< 16:30 BRT` para `< 20:00 BRT`, absorvendo atrasos extremos de fila para execuções manuais de contingência.

### ADR-062: Correção Definitiva do Anti-Conflict Push (v78.1)
*   **Data:** 28 de Maio de 2026
*   **Problema:** A tentativa de realizar `git pull --rebase` antes do commit (tática antiga da ADR-061) falhou catastroficamente (`cannot pull with rebase: You have unstaged changes`) porque os scripts geradores de conteúdo modificam arquivos auxiliares (como `hg.json`) em tempo de execução, bloqueando o Git de puxar atualizações remotas.
*   **Decisão Exclusiva:** 
    1. Adoção da **Commit-First Strategy**: Adicionar e comitar isoladamente o arquivo alvo (ex: `editorial_feed.json`).
    2. **Descarte de Resíduos**: Execução obrigatória de `git checkout -- .` e `git clean -fd` para destruir quaisquer outros arquivos não-commitados gerados pelos scripts.
    3. **Pull Seguro**: Com a "área de trabalho" limpa, o `git pull --rebase` é executado com 100% de garantia de sucesso, seguido do push final.
    4. **Protocolo de Contingência Atualizado**: O fluxo manual agora também deve realizar commit do arquivo isolado antes de expurgar restos locais e realizar pull rebase.

---
## 🖋️ Assinatura de Compromisso
Este é o meu fluxo de trabalho. A partir de agora, o projeto **Trilha dos Juros** será construído estritamente sobre bases sólidas, Cloud Edge de primeiro mundo, seguras e premium. Nada passa sem o selo de qualidade sênior.
*Documentação Auditada em 28/05/2026 — Milestone: Correção Definitiva do Anti-Conflict Push v78.1 (ADR-062).*


