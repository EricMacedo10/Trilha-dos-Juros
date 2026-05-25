# Visão Geral do Sistema: Trilha dos Juros (v72.0)

## 1. O Propósito e a Identidade ("A Missão")
O projeto **"Trilha dos Juros"** Ã© uma plataforma financeira estratÃ©gica (*web app* e *PWA*) desenvolvida na sua premissa para entregar muito mais que meras calculadoras. Ela foi concebida sob os seguintes pilares fundamentais:
*   **MatemÃ¡tica Financeira ImpecÃ¡vel ("Resgate Exato"):** Oferecer aos usuÃ¡rios o valor real e lÃ­quido de seus investimentos, cravando as projeÃ§Ãµes de juros compostos, abatendo IOF e a Tabela Regressiva Tradicional de IR, com precisÃ£o absoluta nos rendimentos como CDI (base em 252 dias Ãºteis).
*   **Design Premium ("Faria Lima" / Fintech):** Distanciar-se dos velhos formulÃ¡rios estÃ¡ticos e aborrecidos e da UI engessada institucional, utilizando *Dark Mode* sofisticado, sliders intuitivos de neon, Ã¡reas analÃ­ticas e *Glassmorphism* moderno, gerando a sensaÃ§Ã£o de "terminal de investimentos de elite".
*   **MÃ¡quina de RetenÃ§Ã£o e MonetizaÃ§Ã£o (AdSense):** Estruturado logicamente via SEO extremo e "TrÃ¡fego Recorrente". A grande revoluÃ§Ã£o da "Trilha dos Juros" Ã© gamificar a rotina financeira do brasileiro por meio de uma "**Jornada de DepÃ³sitos DinÃ¢mica**" â€” onde o prÃ³prio usuÃ¡rio define sua Meta e Quantidade de Etapas, instigando-o a retornar religiosamente para bater metas personalizadas e garantindo um engajamento estrondoso nas visualizaÃ§Ãµes (RPM/CPC).
*   **Autonomia com IA (OperaÃ§Ãµes Zero-Toque):** Arquitetura "Self-Driving". O front-end puxa dados via orquestraÃ§Ã£o de APIs (Yahoo Finance Proxy, Banco Central SGS), atualizando Tickers e indicadores financeiros (Selic, CDI, IPCA) de forma sÃ­ncrona e resiliente, anulando a necessidade de manutenÃ§Ã£o manual.
*   **Hub Editorial IA Intraday:** Motor Python (DeepSeek) gera 3 turnos editoriais autÃ´nomos (Morning Call â†’ Coffee Break â†’ Resumo do Dia) e um CalendÃ¡rio EconÃ´mico alimentado por dados reais. O sistema utiliza um **Proxy Local Server-side (`/api/news`)** para feeds RSS, eliminando dependÃªncias de proxies de terceiros instÃ¡veis.

## 2. A Arquitetura do Sistema
O sistema opera em uma estrutura Ã¡gil, blindada de gargalos, e otimizada unicamente para velocidade (Vitals) e escalabilidade.

### 2.1. O Front-end ("O Palco Principal")
*   **A "Interface Fintech":** SPA/PWA responsiva projetada Mobile-First. ConstruÃ­da para deslizar perfeitamente no toque do dedo do celular.
*   **MÃ³dulos de CÃ¡lculos:** O motor javascript nativo, isolado para proteger e executar centenas de iteraÃ§Ãµes do simulador temporal de juros, com alternÃ¢ncia de modelo PÃ³s-Fixado (% CDI) e PrÃ©-Fixado (% a.a.). 
*   **Motor Fantasma de Contraste:** O simulador roda uma via invisÃ­vel permanente da PoupanÃ§a para plotar o benchmark no GrÃ¡fico `Chart.js`, esfregando na cara do usuÃ¡rio (contraste visual) a ineficiÃªncia daquele modelo arcaico em contraponto ao CDB/LCI.

### 2.2. A MatemÃ¡tica (O Motor de Juros Compostos)
*   **Algoritmo de ConversÃ£o de Taxa Equivalente:** ConversÃ£o matemÃ¡tica exata (ao Ano <> ao MÃªs, e ao Dia Ãštil para CDI).
*   **Regras do Imposto de Renda AutomÃ¡ticas:** ParametrizaÃ§Ã£o estrita. Prazo selecionado => Gatilho imediato do desconto condicional correspondente (22.5%, 20%, 17.5%, 15%) em cima unicamente da variÃ¡vel de *Lucro LÃ­quido*, ou anulaÃ§Ã£o para Cestas Isentas.

### 2.3. Cibersegurança e Infraestrutura (A Nuvem Vercel Edge)
*   **Hospedagem Zero-Config Integrada (Vercel):** Frontend servido via CDN Global ultra-rápida. Subverte atritos antigos do FTP legados trazendo deploy em segundos sob Criptografia TLS padrão de fábrica.
*   **Backend Proxy First (API Functions):** O sistema isola chamadas propensas a falhas de CORS através de funções Node.js (`/api/tesouro`, `/api/news`, `/api/hg`). Isso blinda as chaves de API, garante estabilidade contra bloqueios de origem e permite processamento de dados brutos (como CSV do Tesouro) antes de chegar ao cliente.
# VisÃ£o Geral do Sistema: Trilha dos Juros

## 1. O PropÃ³sito e a Identidade ("A MissÃ£o")
O projeto **"Trilha dos Juros"** Ã© uma plataforma financeira estratÃ©gica (*web app* e *PWA*) desenvolvida na sua premissa para entregar muito mais que meras calculadoras. Ela foi concebida sob os seguintes pilares fundamentais:
*   **MatemÃ¡tica Financeira ImpecÃ¡vel ("Resgate Exato"):** Oferecer aos usuÃ¡rios o valor real e lÃ­quido de seus investimentos, cravando as projeÃ§Ãµes de juros compostos, abatendo IOF e a Tabela Regressiva Tradicional de IR, com precisÃ£o absoluta nos rendimentos como CDI (base em 252 dias Ãºteis).
*   **Design Premium ("Faria Lima" / Fintech):** Distanciar-se dos velhos formulÃ¡rios estÃ¡ticos e aborrecidos e da UI engessada institucional, utilizando *Dark Mode* sofisticado, sliders intuitivos de neon, Ã¡reas analÃ­ticas e *Glassmorphism* moderno, gerando a sensaÃ§Ã£o de "terminal de investimentos de elite".
*   **MÃ¡quina de RetenÃ§Ã£o e MonetizaÃ§Ã£o (AdSense):** Estruturado logicamente via SEO extremo e "TrÃ¡fego Recorrente". A grande revoluÃ§Ã£o da "Trilha dos Juros" Ã© gamificar a rotina financeira do brasileiro por meio de uma "**Jornada de DepÃ³sitos DinÃ¢mica**" â€” onde o prÃ³prio usuÃ¡rio define sua Meta e Quantidade de Etapas, instigando-o a retornar religiosamente para bater metas personalizadas e garantindo um engajamento estrondoso nas visualizaÃ§Ãµes (RPM/CPC).
*   **Autonomia com IA (OperaÃ§Ãµes Zero-Toque):** Arquitetura "Self-Driving". O front-end puxa dados via orquestraÃ§Ã£o de APIs (Yahoo Finance Proxy, Banco Central SGS), atualizando Tickers e indicadores financeiros (Selic, CDI, IPCA) de forma sÃ­ncrona e resiliente, anulando a necessidade de manutenÃ§Ã£o manual.
*   **Hub Editorial IA Intraday:** Motor Python (DeepSeek) gera 3 turnos editoriais autÃ´nomos (Morning Call â†’ Coffee Break â†’ Resumo do Dia) e um CalendÃ¡rio EconÃ´mico alimentado por dados reais. O sistema utiliza um **Proxy Local Server-side (`/api/news`)** para feeds RSS, eliminando dependÃªncias de proxies de terceiros instÃ¡veis.

## 2. A Arquitetura do Sistema
O sistema opera em uma estrutura Ã¡gil, blindada de gargalos, e otimizada unicamente para velocidade (Vitals) e escalabilidade.

### 2.1. O Front-end ("O Palco Principal")
*   **A "Interface Fintech":** SPA/PWA responsiva projetada Mobile-First. ConstruÃ­da para deslizar perfeitamente no toque do dedo do celular.
*   **MÃ³dulos de CÃ¡lculos:** O motor javascript nativo, isolado para proteger e executar centenas de iteraÃ§Ãµes do simulador temporal de juros, com alternÃ¢ncia de modelo PÃ³s-Fixado (% CDI) e PrÃ©-Fixado (% a.a.). 
*   **Motor Fantasma de Contraste:** O simulador roda uma via invisÃ­vel permanente da PoupanÃ§a para plotar o benchmark no GrÃ¡fico `Chart.js`, esfregando na cara do usuÃ¡rio (contraste visual) a ineficiÃªncia daquele modelo arcaico em contraponto ao CDB/LCI.

### 2.2. A MatemÃ¡tica (O Motor de Juros Compostos)
*   **Algoritmo de ConversÃ£o de Taxa Equivalente:** ConversÃ£o matemÃ¡tica exata (ao Ano <> ao MÃªs, e ao Dia Ãštil para CDI).
*   **Regras do Imposto de Renda AutomÃ¡ticas:** ParametrizaÃ§Ã£o estrita. Prazo selecionado => Gatilho imediato do desconto condicional correspondente (22.5%, 20%, 17.5%, 15%) em cima unicamente da variÃ¡vel de *Lucro LÃ­quido*, ou anulaÃ§Ã£o para Cestas Isentas.

### 2.3. Cibersegurança e Infraestrutura (A Nuvem Vercel Edge)
*   **Hospedagem Zero-Config Integrada (Vercel):** Frontend servido via CDN Global ultra-rápida. Subverte atritos antigos do FTP legados trazendo deploy em segundos sob Criptografia TLS padrão de fábrica.
*   **Backend Proxy First (API Functions):** O sistema isola chamadas propensas a falhas de CORS através de funções Node.js (`/api/tesouro`, `/api/news`, `/api/hg`). Isso blinda as chaves de API, garante estabilidade contra bloqueios de origem e permite processamento de dados brutos (como CSV do Tesouro) antes de chegar ao cliente.
*   **Serviço de Notícias Resiliente:** Módulo `news-service.js` busca RSS através de um **Backend Proxy Próprio (`api/news.js`)**. Isso blinda a aplicação contra o bloqueio de origens externas e garante que o *Service Worker* não interfira em requisições de mídia externas (YouTube), eliminando erros de rede.
*   **Gestão de Cache PWA (Service Worker v2):** Implementação de um Service Worker otimizado com estratégia *Stale-While-Revalidate* e mecanismo de força-refresh (v2) para garantir que correções críticas no front-end sejam propagadas instantaneamente a todos os usuários, resolvendo conflitos de "cache trap".
*   **Defesa em Profundidade contra Vazamento de Credenciais (ADR-014):** Arquitetura de 3 camadas de proteção em série:
    1.  **Camada Local — Gitleaks v8.30 (Cão de Guarda):** Pre-commit hook que escaneia automaticamente cada `git commit` procurando padrões de API keys (DeepSeek, Firecrawl, Gemini, GitHub PAT, HG Brasil, FTP, Instagram). Se detectar uma credencial, o commit é **bloqueado na hora**. Configuração em `.gitleaks.toml` (versionado) com 11 regras customizadas e allowlist de falsos positivos.
    2.  **Camada Remota — GitHub Push Protection:** O GitHub bloqueia qualquer `git push` que contenha segredos reconhecidos por padrões de provedores (segunda barreira caso o hook local seja bypassado).
    3.  **Camada de Monitoramento — GitHub Secret Scanning + Dependabot:** Vigilância contínua 24/7 sobre o repositório e o histórico. Dependabot alerta automaticamente sobre vulnerabilidades conhecidas em dependências Python/Node.
    4.  **Camada de Integridade Editorial — Macro Context Override (ADR-028):** Uso de `macro_context.json` para injetar fatos imutáveis (como Selic real após Copom ou Feriados) que sobrepõem qualquer dado de API externa.
    5.  **Camada de Blindagem de Automação (v42):** Reengenharia dos scripts de back-end para consulta obrigatória ao `macro_context.json` antes de atualizar o site.
    6.  **Escudo Temporal Dinâmico (ADR-036 - v52):** Implementação de sanitização por Regex que intercepta o `macro_context.json` e substitui automaticamente datas e dias da semana obsoletos pela data real do sistema, eliminando a necessidade de manutenção manual da cronologia e erradicando alucinações temporais da IA.

### 2.4. Arquitetura de Dados Oficiais (Tesouro Direto)
*   **Fonte da Verdade:** MigraÃ§Ã£o total para o portal oficial **Tesouro Transparente (Dados Abertos/CKAN API)**. O site consome dados brutos do governo, garantindo taxas reais e oficiais.
*   **LÃ³gica Inteligente D-1:** ImplementaÃ§Ã£o de algoritmo de detecÃ§Ã£o automÃ¡tica do Ãºltimo dia Ãºtil fechado. O sistema "pula" feriados e fins de semana automaticamente para mostrar sempre a cotaÃ§Ã£o oficial mais recente.
*   **Nuclear Safety Rendering:** RefatoraÃ§Ã£o do motor de renderizaÃ§Ã£o do Tesouro com proteÃ§Ã£o contra dados malformados (null-checks e optional chaining), garantindo estabilidade total na UI.

### 2.5. MÃ³dulo de Mercado Global e Radar de FIIs
*   **IntegraÃ§Ã£o HG Brasil Finance:** O sistema utiliza um motor centralizado (`MarketGlobalService.js`) para orquestrar dados de moedas, Ã­ndices globais e ativos da B3.
*   **Arquitetura "Member Mode" (Cache de 10 min):** Para preservar a cota diÃ¡ria de 1.000 requisiÃ§Ãµes do plano do usuÃ¡rio, implementamos um sistema de persistÃªncia em `sessionStorage`. O site consome dados reais da API apenas uma vez a cada 10 minutos, compartilhando essa informaÃ§Ã£o entre o Ticker superior e o Painel de Mercado.
*   **Terminal de Consulta B3:** Implementação de um campo de busca dinâmico que permite ao usuário consultar qualquer ticker da bolsa brasileira (Ações/FIIs) em tempo real.
*   **Nuclear Safety Fallback (FIIs):** Devido à restrição de 1 símbolo por requisição no plano HG Brasil, o sistema adota um modelo híbrido: as GitHub Actions pré-carregam os principais FIIs no arquivo hg.json a cada 15 minutos. O frontend prioriza esses dados estáticos, recorrendo à API dinâmica apenas como última instância, garantindo 100% de disponibilidade visual.

### 2.6. Módulo Marketplace: Arsenal do Conhecimento (Monetização v2.1)
*   **Curadoria Inteligente:** Implementação de uma vitrine premium (`loja.html`) com design *Glassmorphism Gold*, focada em conversão de infoprodutos financeiros (Livros e Cursos).
*   **Integração Monetizze:** Sistema de afiliação blindado. Os links de checkout já carregam o ID de afiliado (`mcr`) na origem, garantindo o rastreamento de comissão em 100% dos cliques.
*   **Ticker Dourado Dinâmico:** Implementação de uma barra de rolagem horizontal infinita que exibe produtos, preços e avaliações em tempo real, aumentando o CTR (*Click-Through Rate*).

### 2.7. Protocolo Sentinela: Auditoria de Links (Nuclear Safety)
*   **Monitoramento Ativo (`arsenal_guard.py`):** Script Python que realiza varreduras periódicas (a cada 3 dias) em todos os links de afiliados.
*   **Mecanismo de Auto-Hide:** Se um link retornar erro 404 ou 500 (página fora do ar pelo produtor), o sistema marca o produto como `Offline` no banco de dados. O front-end oculta automaticamente o card e o item do ticker, preservando a autoridade e credibilidade do site.

#*   **Blindagem de Dados:** Lógica de Regex para tratamento de dados ruidosos e normalização de tipos, garantindo que valores financeiros sejam extraídos com precisão de centavos.

*   **Fusão Narrativa:** A "Sabedoria Premium" extraída é injetada como prioridade máxima no prompt do motor editorial, garantindo que o conteúdo da plataforma tenha a mesma profundidade e viés analítico das maiores corretoras do país.

### 2.10. Motor de Curadoria Shopee Elite (v62.0 - Nuclear Shield)
*   **Blindagem Nuclear de Comissões:** Implementação do `global_tag_guard`, um sistema de auditoria mandatória que intercepta todos os links do marketplace antes da publicação, garantindo a injeção da tag de afiliado (`an_18318830863`) e `utm_source`.
*   **Roteamento Inteligente (Deep Link vs Search):** O motor diferencia links de produtos (convertidos para `s.shopee.com.br`) de links de busca global (mantidos em `shopee.com.br` via *Safe Search*), evitando erros 404 e garantindo 100% de funcionalidade na experiência do usuário.
*   **Automação Persistente:** Ciclo de atualização de 3 horas via GitHub Actions, mantendo o Arsenal do Conhecimento sempre atualizado com as melhores ofertas e produtos validados.

### 2.11. Inteligência de Tráfego e Conversão (v70.0)
*   **Rastreamento Declarativo:** Abordagem de arquitetura sênior que utiliza atributos `data-track` nos elementos HTML, permitindo o monitoramento granular de cliques sem poluir o código com scripts redundantes.
*   **Event Delegation (GA4):** Motor global de captura de eventos que monitora cliques em parceiros (SGA/TopOne), conversão de leads (Assessoria) e interesse em produtos específicos no Arsenal, gerando dados acionáveis para otimização de comissões.

## 3. Fluxo de Vida Prática de Uso
1.  **A AtraÃ§Ã£o:** UsuÃ¡rio navega pelo celular atrÃ¡s de "Quanto rende R$ 1000 na poupanÃ§a?".
2.  **O Choque de UI:** Encontra o Painel do Tesouro com disclaimers claros sobre a fonte oficial e dados D-1, elevando a percepÃ§Ã£o de seguranÃ§a.
3.  **A RetenÃ§Ã£o AdSense:** Descobre a ferramenta mÃ¡gica de gamificaÃ§Ã£o e retorna com frequÃªncia para preencher os *envelopes virtuais*.

## 4. O Marco de EvoluÃ§Ã£o (Abr/2026)
1.  **EstabilizaÃ§Ã£o Tesouro 2.0:** TransiÃ§Ã£o para API CKAN do governo e lÃ³gica de D-1. **[CONCLUÃDO]**
2.  **Proxy de NotÃ­cias Local:** EliminaÃ§Ã£o do AllOrigins em favor de `/api/news`. **[CONCLUÃDO]**
3.  **TransparÃªncia AdSense:** InjeÃ§Ã£o de disclaimers oficiais e conformidade de dados governamentais. **[CONCLUÃDO]**
4.  **ResiliÃªncia PWA:** Cache-busting (`v=30`) e Service Worker otimizado para mÃ­dia externa. **[CONCLUÃDO]**
5.  **Painel de Mercado & Radar FIIs:** IntegraÃ§Ã£o HG Brasil com cache inteligente de 10 minutos. **[CONCLUÃDO]**
6. **EstabilizaÃ§Ã£o de Chaves & Sincronia de AutomaÃ§Ã£o:** PadronizaÃ§Ã£o de HG_API_KEY e correÃ§Ã£o de injeÃ§Ã£o de segredos via Dotenv. **[CONCLUÃDO - 27/04/2026]**
7. **Defesa em Profundidade (Cyber-Defense Stack):** Gitleaks pre-commit hook + GitHub Push Protection + Secret Scanning + Dependabot ativo. **[CONCLUÍDO - 28/04/2026]**
8. **Blindagem Macroeditorial (IA Hardening):** Injeção de "Verdade Absoluta" (Selic/CDI) no motor editorial, resiliência a atrasos de cron e cache-busting v31 para correção instantânea de dados macro. **[CONCLUÍDO - 28/04/2026]**
9. **Resiliência de Mercado v32 (Nuclear Fallback):** Implementação de busca individualizada de FIIs via GitHub Actions para contornar limites de API e fallback automático para dados estáticos em caso de erro 500 ou cota esgotada. **[CONCLUÍDO - 29/04/2026]**
10. **Supremacia de Dados v34 (Macro Overrides):** Criação do `macro_context.json` e lógica de detecção de dados obsoletos no motor editorial para blindagem contra atrasos de APIs em dias de Copom e Feriados. **[CONCLUÍDO - 30/04/2026]**
11. **Resolução de Divergência Selic v35 (Hardened IA):** Implementação do protocolo de "Verdade Monetária" para forçar a IA a ignorar ruídos de RSS/API e obedecer ao override de 14,50% em todos os turnos editoriais. **[CONCLUÍDO - 02/05/2026]**
12. **Blindagem Responsiva v38 (Ultra-Polish Mobile):** Refatoração completa do header, navegação e monitor de poder de compra para eliminação de sobreposições e otimização de legibilidade em dispositivos móveis. **[CONCLUÍDO - 02/05/2026]**
13. **Auditoria de Integridade e Blindagem v42 (System Hardening):** Varredura completa de segurança e performance. Implementação de trava de custos na IA (skip de chamadas redundantes), sincronização de "Verdade Monetária" nos robôs de mercado e ativação do Hub Editorial aos finais de semana. Sincronização automática da Jornada de Depósitos para preservar progresso sob novas taxas. **[CONCLUÍDO - 03/05/2026]**
14. **Radar de Dividendos v43 (Market Intelligence):** Implementação de motor de raspagem diária, agenda de proventos automatizada via GitHub Actions e painel educativo de Yield. Blindagem contra dados ruidosos via Regex e inclusão de link para fonte oficial B3. **[CONCLUÍDO - 03/05/2026]**
15. **Blindagem de Radar v44 (Nuclear Fallback AI):** Implementação de fallback automático para DeepSeek quando os créditos do Firecrawl são esgotados. Garantia de continuidade do calendário econômico mesmo sob restrições de API. **[CONCLUÍDO - 04/05/2026]**
16. **Editorial Catch-up v45 (Temporal Hardening):** Implementação de "Fórmula de Verificação Temporal" no prompt da IA para eliminar alucinações de datas. Criação do modo "Catch-up" para regenerar turnos perdidos (Morning Call) e protocolo de limpeza de dados obsoletos (Anti-Zombie) para manter o dashboard 100% atualizado. **[CONCLUÍDO - 04/05/2026]**
17. **Integração Hotmart & Arsenal Dinâmico v46 (Commercial Expansion):** Implementação da "Vitrine Inteligente" (Marketplace Dinâmico) que unifica Monetizze e Hotmart. Criação do `hotmart_engine.py` com camada de segurança anti-domínios estacionados. Refatoração da `loja.html` para renderização 100% via JS com cache-busting real-time. **[CONCLUÍDO - 04/05/2026]**
18. **Blindagem Editorial 2.0 v47 (Zero-Hallucination Hardening):** Erradicação completa de alucinações políticas e erros de preços em commodities. Implementação de roteamento direto via Gist (ADR-001) para o motor editorial, veto de nomes políticos no prompt e sanitização do `macro_context.json`. **[CONCLUÍDO - 04/05/2026]**
19. **Motor de Versionamento Automático v48 (Cache Control):** Implementação do `auto_versioning.py` integrado ao GitHub Actions. O sistema agora incrementa o parâmetro `?v=XX` globalmente em cada atualização de dados, garantindo que o usuário final nunca visualize dados obsoletos por retenção de cache do navegador. **[CONCLUÍDO - 05/05/2026]**
20. **Workspace Hardening e Limpeza Sênior:** Erradicação total de pastas legadas (`4_Back_End`, `API_Investimento`, `hq` root). Centralização de todos os motores em `4_Automacao_IA` e migração de documentos históricos para `Arquivo_Historico_e_Propostas`. **[CONCLUÍDO - 05/05/2026]**
21. **Motor de Relatórios Sênior v49 (Wealth Management):** Implementação do ecossistema de geração de propostas A4 (5 páginas). Entrega do relatório personalizado "Rayssa" com alocação defensiva (IPCA+), proteção cambial (Ouro/USD) e tese de dividendos. Criação do template mestre para escala comercial. **[CONCLUÍDO - 05/05/2026]**
22. **Blindagem Editorial e Concorrência v50 (Senior Hardening):** Otimização dos horários de disparo (09:47, 13:37, 19:22 BRT) para eliminar conflitos de concorrência com robôs de mercado. Implementação da trava "Zero-Hallucination" no motor editorial para impedir a invenção de métricas, períodos temporais ou recordes sem base factual. **[CONCLUÍDO - 05/05/2026]**
23. **Resolução de Conflitos e Sincronização v51:** Intervenção tática para resolver divergências de branch que bloqueavam as automações de mercado e editorial. Sincronização manual de todos os motores e limpeza de cache para normalização da produção em 06/05/2026. **[CONCLUÍDO - 06/05/2026]**
24. **Escudo Temporal Dinâmico v52 (Autonomia Temporal):** Implementação de sanitização automatizada via Regex no motor editorial para erradicar definitivamente alucinações de datas. O sistema agora desacopla a cronologia do `macro_context.json`, injetando a data real do sistema de forma invisível para a IA. **[CONCLUÍDO - 06/05/2026]**
25. **Correção Crítica do Motor Editorial v53 (NameError Hotfix):** Identificação e correção de bug fatal (`NameError: name 'now' is not defined`) na função `generate_editorial()` do `editorial_engine.py`. A variável `now` era referenciada para construção do contexto temporal anti-alucinação (dia da semana e data completa), mas nunca havia sido declarada no escopo da função. O hotfix centraliza `now = datetime.now()` no início da função, restaurando o pipeline de automação editorial no GitHub Actions. **[CONCLUÍDO - 06/05/2026]**
26. **Autonomia Temporal Definitiva v54 (Fuso BRT):** Resolução de erro crônico onde o GitHub Actions executava em UTC, causando rollover de data às 21h no Brasil e conflitos na sanitização (Case-Sensitive). Implementação nativa do fuso UTC-3 (`BRT = timezone(timedelta(hours=-3))`) e regex `IGNORECASE` no `editorial_engine.py`, erradicando definitivamente o efeito "Zumbi Temporal". **[CONCLUÍDO - 07/05/2026]**
27. **Motor Editorial Faria Lima v54.1 (Premium Writing):** Reestruturação profunda do prompt editorial para instruir a IA a assumir o papel de Editor Chefe. Implementação de "Storytelling Financeiro", estruturação lógica obrigatória (Cenário Global -> Impacto Brasil -> Corporativo) e uso de formatação escaneável com tags `<strong>`. Elevação drástica da qualidade narrativa para o padrão "Brazil Journal/Bloomberg". **[CONCLUÍDO - 07/05/2026]**
28. **Filtro Anti-Viés Macro e Reality Check v54.2:** Implementação de travas de segurança analítica para impedir contradições narrativas. O robô agora compara o Ibovespa com o cenário global antes de definir o tom do texto. Criada a "Regra de Descolamento" (Decoupling) que força a IA a admitir quedas locais mesmo com euforia externa, eliminando o falso otimismo e priorizando o resultado matemático do índice sobre o ruído das notícias. **[CONCLUÍDO - 07/05/2026]**
29. **Sabedoria Premium e Integração Ágora Insights v55.0 (Evolução In-House v75.0):** Implementação inicial via Firecrawl Extract, posteriormente otimizada para extrator nativo em Python (PyMuPDF). O sistema lê os relatórios da Ágora Investimentos (Morning Call e Fechamento) com custo operacional zero ($0) e utiliza essas análises sêniores para compor a narrativa editorial, elevando o patamar técnico das publicações para nível de corretora. **[CONCLUÍDO - 08/05/2026 / Refatorado - 21/05/2026]**
30. **Blindagem de Git Stage v55.1 (CI/CD Hardening):** Correção crítica no workflow de automação editorial. Implementação de `git add` abrangente (`*.json`) para incluir o `hg.json` e outros arquivos de dados modificados durante a execução, eliminando o erro de "unstaged changes" durante o pull/rebase. **[CONCLUÍDO - 08/05/2026]**
31. **Sincronia Temporal BRT v55.2 (Anti-Rollover):** Refatoração do motor editorial para utilizar o fuso horário de Brasília (BRT) na detecção de turnos. Erradicação do bug de "meia-noite UTC", garantindo que o Resumo do Dia e o Catch-up funcionem corretamente mesmo após o rollover de data no servidor. **[CONCLUÍDO - 08/05/2026]**
32. **Blindagem Sênior v56.0 (Null Safety Hardening):** Implementação de camada de proteção contra dados nulos no frontend. O sistema agora é resiliente a instabilidades de APIs externas (HG Brasil), tratando valores vazios sem interromper a execução do site e eliminando o erro de "Sincronização" infinita. **[CONCLUÍDO - 11/05/2026]**
33. **Redundância Multi-Fonte v57.0 (Failover Architecture):** Implementação de camada de redundância tripla. Em caso de falha da HG Brasil no pré-mercado, o sistema aciona automaticamente o Yahoo Finance (Índices) e a AwesomeAPI (Moedas), garantindo continuidade de dados 24/7 sem valores zerados. **[CONCLUÍDO - 11/05/2026]**
34. **Expansão Wealth Management v58.0 (Consultoria Sênior):** Geração do relatório estratégico para Paula Baroni com alocação em LCA, Commodities e Cripto. Implementação do **Gate de Segurança Sênior** (JavaScript Gate) com senha dinâmica para proteção de links públicos no GitHub Pages. **[CONCLUÍDO - 11/05/2026]**
36. **Inteligência de Tráfego v70.0:** Implementação de rastreamento declarativo GA4 via Event Delegation. Monitoramento cirúrgico de cliques em parceiros, assessoria e conversão do Arsenal. **[CONCLUÍDO - 12/05/2026]**
135. **Shopee Arsenal Hardening v70.1:** Resolução de erro 403 no GitHub Actions via permissões de escrita (`contents: write`) e sincronização resiliente (`git pull --rebase`). Substituição do placeholder genérico "FORTUNA" pelo mockup oficial branded da **Trilha dos Juros**, garantindo estética premium mesmo sob falhas de API. **[CONCLUÍDO - 12/05/2026]**
136. **Matemática de Jornada Linear e Hardening Selic v70.2:** Refatoração do motor de gamificação para eliminar o salto desproporcional na última parcela via Progressão Aritmética Linear. Implementação de trava de segurança Selic/CDI a 14,50%, blindando o site contra atrasos de APIs oficiais. **[CONCLUÍDO - 13/05/2026]**
137. **Sincronização Tática e Resiliência Cron v70.3:** Resolução de divergência histórica de 89 commits remotos gerados automaticamente pelos robôs de mercado. Sincronização do repositório local e diagnóstico de fila de espera na cron do GitHub Actions. Execução bem-sucedida do protocolo de contingência (Manual Trigger Local + Direct Push) para restabelecer de imediato o Morning Call e Coffee Break em produção. **[CONCLUÍDO - 18/05/2026]**
138. **Refatoração In-House Ágora PDF Extractor v75.0:** Eliminação completa do Firecrawl API no Motor Editorial. Implementação de pipeline nativo em Python (Requests + RegEx + PyMuPDF) para capturar o Morning Call e Fechamento diretamente das páginas Sabedoria Premium da Ágora Investimentos, reduzindo a zero ($0) os custos de infraestrutura e otimizando o tempo de processamento. **[CONCLUÍDO - 21/05/2026]**
139. **Trava Temporal de Segurança Editorial v76.0 (ADR-056):** Implementação de janelas BRT rígidas no modo `--turn` forçado do motor editorial. O Resumo do Dia foi gerado prematuramente às 11:17 BRT com o mercado aberto, publicando dados fictícios de fechamento. Correção bloqueia geração do Evening antes das 17:30 BRT, Morning após as 14:00 BRT e Coffee fora de 11:00–16:30 BRT, mesmo via `workflow_dispatch` manual. Artigo inválido expurgado do feed. **[CONCLUÍDO - 21/05/2026]**
140. **Bypass de Cloudflare com TLS Impersonation v76.1 (ADR-057):** Substituição completa do `requests` por `curl_cffi` no motor do Radar de Eventos, falsificando fingerprint de Chrome v120 para contornar bloqueio anti-bot do Investing.com contra IPs do GitHub Actions. Erradicada dependência e custos com API do Firecrawl. DeepSeek estabelecido como extrator soberano (Zero Custos). **[CONCLUÍDO - 25/05/2026]**
141. **Hardening de CDN e Dependências Python v76.1 (ADR-058):** Fixação cirúrgica (Pinning) das bibliotecas Chart.js (@4.4.2) e Phosphor Icons (@2.1.1) no front-end para evitar *breaking changes* surpresas. Atualização da OpenAI para v2.38.0 e unificação do setup-python para v5 no CI/CD. **[CONCLUÍDO - 25/05/2026]**

*Documentação atualizada em 25/05/2026 — Milestone: Bypass de Cloudflare e Hardening CDN v76.1 (ADR-057/058).*
