# Guia do Motor Editorial IA-Driven (Trilha dos Juros - v82.0)

Este guia descreve o funcionamento do sistema automatizado de geração de conteúdo para o **Editorial Hub**, atualizado para a arquitetura **Pausa Estratégica Coffee Break** em 10/06/2026. Última revisão técnica: 10/06/2026 (v82.0 — ADR-073).

## 🏁 Visão Geral
O sistema utiliza Inteligência Artificial de ponta para coletar notícias de fontes financeiras reais (RSS), processá-las sob a ótica de compliance CVM e gerar um feed JSON que alimenta o front-end automaticamente em três turnos diários.

## 🛰️ Arquitetura de Dados
1.  **Fontes**: InfoMoney, Valor Econômico, MoneyTimes, Bloomberg Línea, InvestNews, Forbes Brasil, Investing.com, Yahoo Finance.
2.  **Motor (Python)**: `4_Automacao_IA/editorial_engine.py` (v2.6 - Maio/26).
3.  **Inteligência**: **DeepSeek API** (`deepseek-reasoner`).
4.  **Entrega**: Gerador de arquivo `3_Front_End/editorial_feed.json`.
5.  **Apresentação**: `3_Front_End/js/editorial-service.js`.

## 🤖 Regras de Automação (GitHub Actions — Turnos Isolados v72.0)
Cada turno editorial agora possui um **workflow independente**, garantindo isolamento total de falhas:

| Workflow | Arquivo | Cron UTC | BRT | Separação | Comando |
|---|---|---|---|---|---|
| **🌅 Morning Call** | `editorial-morning.yml` | `47 12 * * 1-5` (+ 3 HA crons) | 09:47 — 11:17 | — | `--turn morning` |
| **☕ Coffee Break** | `editorial-coffee.yml` | ~~`7 18 * * 1-5`~~ | ~~15:07 — 16:37~~ | **⏸️ PAUSADO (ADR-073)** | `workflow_dispatch` apenas |
| **🏆 Resumo do Dia** | `editorial-evening.yml` | `22 22 * * 1-5` (+ 3 HA crons) | 19:22 — 20:52 | +4h15m | `--turn evening` |
| **🔍 Watchdog** | `editorial-watchdog.yml` | `0,30 12-23 * * 1-5` | Cada 30 min | — | Auto-detecção (Morning + Evening) |

*   **Isolamento Nuclear**: Se o Morning Call falhar, o Coffee Break e o Resumo do Dia rodam normalmente (e vice-versa).
*   **Concurrency Group**: Todos os 4 workflows compartilham o grupo `editorial-deploy`, garantindo que nunca façam `git push` simultaneamente.
*   **Seg-Sex Apenas**: Workflows rodam apenas em dias de mercado (`1-5`). Para finais de semana, usar `workflow_dispatch` manual.
*   **Motor Argparse**: Cada workflow invoca `python editorial_engine.py --turn {morning|coffee|evening}`, forçando a geração exclusiva do turno solicitado.

## 🔍 Funcionalidades Especiais
### 🕵️ IA Detetive (Extração de Dados Reais)
Diferente de agendas econômicas estáticas, o motor editorial agora possui uma lógica de **extração ativa**. Se o resultado de um indicador (ex: inflação CPI) for citado nas notícias de última hora, a IA extrai o número e preenche automaticamente a coluna **ATUAL** do Radar de Eventos, eliminando o delay de APIs de terceiros.

### 📅 Agenda Econômica Inteligente
O radar prioriza automaticamente eventos de "Hoje em diante", filtrando o lixo de dados passados e focando apenas no que impacta a sessão de mercado atual.

### 🏛️ Macro Context (A Verdade Suprema)
Para evitar "alucinações" em dias de decisão do Copom ou feriados (onde as APIs podem demorar a atualizar), o motor editorial consulta obrigatoriamente o arquivo `4_Automacao_IA/macro_context.json`. 
*   **Override de Taxas**: Se a Selic/CDI estiver definida ali, a IA ignora qualquer dado conflitante vindo de fontes externas.
*   **Fatos Obrigatórios**: Injeção de notícias que a IA *precisa* mencionar (ex: feriados da B3 ou eventos geopolíticos específicos).

### 🔄 Modo Catch-up (Zero Buracos)
Se o robô atrasar ou falhar, a próxima execução verificará quais turnos do dia (Morning Call, Coffee Break) estão faltando e irá gerá-los retroativamente. Isso garante que o usuário sempre encontre o histórico completo do dia, independente de falhas na nuvem.

### 🧪 Fórmula de Verificação Temporal (Anti-Zumbi)
Implementação de lógica no prompt que força a IA a comparar a data da notícia com a data do sistema. Notícias antigas (como feriados passados ou decisões de dias atrás) são marcadas como "Históricas" e não podem ser noticiadas como se estivessem acontecendo hoje. O sistema também limpa automaticamente notícias de dias anteriores ao iniciar o ciclo diário.

### 🛡️ Trava Zero-Hallucination (Métricas e Tempos)
O motor possui uma diretiva rígida que proíbe a invenção de períodos temporais (ex: "maior em 27 anos") ou porcentagens que não estejam explicitamente citadas nas fontes de notícias. Na ausência de dados exatos, a IA é instruída a usar termos qualitativos como "alta expressiva" para preservar a autoridade técnica do portal.

### 🕰️ Escudo Temporal Dinâmico (v52)
O motor sanitiza automaticamente o `macro_context.json` via Regex, substituindo datas e dias da semana obsoletos pela data real do sistema (`datetime.now()`). Isso elimina a necessidade de manutenção manual da cronologia e garante que a IA opere sempre no tempo presente.

### 🔧 Hotfix v53: Centralização da Variável Temporal
Em 06/05/2026 foi identificado um bug fatal (`NameError: name 'now' is not defined`) na função `generate_editorial()`. A variável `now` era usada para construir o contexto anti-alucinação (dia da semana e data), mas nunca foi declarada no escopo. A correção centraliza `now = datetime.now()` no início da função, reutilizando-a para `current_time`, `weekday_pt` e `date_full`.

### 🕰️ Autonomia Temporal Definitiva (v54)
Em 07/05/2026, foi detectado o "Efeito Zumbi Temporal". O uso de `datetime.now()` nos servidores em nuvem do GitHub (UTC) fazia o dia virar às 21:00 BRT, corrompendo a lógica de sanitização. A correção definitiva injetou a biblioteca `timezone(timedelta(hours=-3))` para forçar o fuso horário de Brasília (BRT) nativamente no script, além de aplicar Case-Insensitive (`IGNORECASE`) no regex do Escudo Temporal, garantindo 100% de precisão de datas.

### 💎 Motor Editorial Faria Lima (v54.1)
Upgrade no prompt da IA para o papel de "Editor Chefe Sênior (Padrão Bloomberg)". A IA agora é instruída a realizar Storytelling Financeiro, estruturar obrigatoriamente os textos em (Macro -> Brasil -> Corporativo) e aplicar formatação dinâmica com `<strong>`, eliminando o tom robótico e priorizando a retenção do leitor.

### 🛡️ Reality Check e Filtro Anti-Viés (v54.2)
Implementação de regras de **Ceticismo Analítico**. O robô agora compara o Ibovespa com o exterior: se houver divergência (Brasil cai / Mundo sobe), o texto é obrigado a abrir com o conceito de **Descolamento (Decoupling)**. Proibido o uso de termos de otimismo genérico quando o índice local está negativo. Inserida também a **Regra de Peso do Índice**, que vincula quedas de commodities (Petróleo) diretamente ao arraste do Ibovespa.

### 💎 Sabedoria Premium e Extração de PDFs (v75.0 - Pipeline In-House)
A maior evolução analítica do motor. O sistema agora integra links institucionais da **Ágora Investimentos** (Morning Call e Fechamento) de forma totalmente integrada e gratuita.
*   **Protocolo de Extração**: O motor utiliza uma requisição nativa (`requests`) para rastrear o wrapper do portal Sabedoria Premium da Ágora, aplica expressões regulares para extrair o link dinâmico do arquivo `.pdf` mais recente e baixa-o. Em seguida, processa o arquivo localmente usando a biblioteca de alta performance **PyMuPDF** (`fitz`), extraindo o conteúdo de texto instantaneamente e sem taxas de serviços externos.
*   **Prioridade Narrativa**: O contexto extraído do PDF é injetado no prompt com peso superior às notícias de RSS, garantindo que a tese do dia seja guiada por analistas sêniores reais.
*   **Compliance Sênior**: A IA utiliza essa sabedoria para enriquecer os destaques corporativos, trazendo dados de balanços e projeções que não estão presentes em feeds comuns.

## 🛠️ Resolução de Problemas (FAQ)

### ❓ Erro 429 ou Falha de IA?
Como migramos exclusivamente para a API paga do **DeepSeek**, o erro de cota gratuita foi definitivamente erradicado. Se houver falha, verifique o saldo da conta DeepSeek no dashboard oficial.

### ❓ O site não atualizou mesmo após o robô rodar?
O site utiliza um **Service Worker (PWA)** para alta performance. Se você não vir a atualização, faça um **Hard Reload (Ctrl + F5)**. Isso forçará o navegador a ler o novo `editorial_feed.json`.

### ❓ Como rodar manualmente para teste?
```bash
cd 4_Automacao_IA
# Certifique-se de ter a DEEPSEEK_API_KEY no .env

# Gerar um turno específico (modo isolado):
python editorial_engine.py --turn morning
python editorial_engine.py --turn coffee
python editorial_engine.py --turn evening

# Sem argumento = modo legado (detecção automática por hora BRT):
python editorial_engine.py
```

## 🔒 Segurança e Compliance (CVM 178)
O motor editorial segue travas de segurança rígidas:
*   Proibido o uso de termos de recomendação (Compre/Venda).
*   Proibido adjetivos de pânico ou euforia.
*   Obrigatória a citação de fontes (Bloomberg, Yahoo, etc).

### 🕰️ Particionamento de Janelas e Blindagem Concorrente (v56.0)
- **Janelas Decimais Estritas:** Implementação de controle temporal em float (`current_brt_hour_float = hour + minute / 60.0`), isolando os turnos de forma exata e blindando o motor contra disparos atrasados de cron (Morning Call: `5.0 <= hour < 11.5`, Coffee Break: `11.5 <= hour < 16.5`, Resumo do Dia: `hour >= 17.5`).
- **Blindagem Concorrente de CI/CD:** Integração mandatória de `git pull --rebase` antes do `git push` nos workflows `dividend-automation.yml` e `radar-automation.yml`, eliminando falhas de concorrência (`non-fast-forward`) decorrentes de execuções paralelas.

### 🔀 Isolamento Nuclear de Turnos (v72.0)
- **Arquitetura 1:1:** Cada turno editorial agora possui seu próprio workflow GitHub Actions (`editorial-morning.yml`, `editorial-coffee.yml`, `editorial-evening.yml`), eliminando o monolítico `editorial-automation.yml`.
- **Motor Argparse:** O `editorial_engine.py` aceita `--turn {morning|coffee|evening}` via linha de comando. Quando recebe o argumento, gera **exclusivamente** o turno solicitado. Sem argumento, mantém o comportamento legado para execução local.
- **Concurrency Group `editorial-deploy`:** Os 3 workflows compartilham o mesmo grupo de concorrência, impedindo `git push` simultâneos entre turnos.
- **Pílula de Conhecimento:** Gerada junto com o Morning Call (primeiro turno do dia) para economizar chamadas de API.

### 🛡️ Trava Temporal de Segurança no Modo Isolado (v76.0 — ADR-056)
Em 21/05/2026, foi detectado que o Resumo do Dia havia sido gerado às **11:17 BRT** — com o mercado B3 ainda aberto —, publicando dados de "fechamento" fictícios (ex: "Ibovespa fechou em queda de 0,78%"). A causa raiz: o modo `--turn evening` não possuía verificação de horário, gerando incondicionalmente se o turno não existisse no dia.

- **Janelas BRT Rígidas (Modo Isolado):** Mesmo com `--turn` forçado via GitHub Actions ou `workflow_dispatch`, cada turno agora respeita janelas temporais obrigatórias:

| Turno | Janela BRT Permitida | Fora da Janela |
|---|---|---|
| **Morning Call** | `≥ 5:00` | Bloqueado com log de aviso |
| **Coffee Break** | `≥ 11:00` | Bloqueado com log de aviso |
| **Resumo do Dia** | `≥ 17:30` | Bloqueado: *"O mercado B3 ainda está ABERTO. Abortando."* |

- **Validações Independentes:** A checagem de existência (`should_generate()`) e a checagem temporal foram desacopladas, com mensagens de log distintas para diagnóstico preciso (turno já existente vs. fora da janela).
- **Imunidade a Disparos Prematuros:** Mesmo que um `workflow_dispatch` manual ou atraso de cron dispare o workflow do Evening às 10h da manhã, o motor recusa a geração e encerra silenciosamente.

### ⏱️ Separação Temporal Anti-Colisão de Crons (v77.0 — ADR-060)
Em 26/05/2026, o Coffee Break não foi gerado automaticamente. A causa raiz: o Morning Call (cron 09:47 BRT) sofria **atrasos crônicos de fila** no GitHub Actions (até 4h), executando frequentemente às ~13:30 BRT — colidindo com o Coffee Break (cron 13:37 BRT) no grupo de concorrência `editorial-deploy`. O Coffee ficava enfileirado, expirando sem gerar conteúdo.

- **Separação Temporal Definitiva:** O cron do Coffee Break foi movido de `16:37 UTC` (13:37 BRT) para **`18:07 UTC` (15:07 BRT)**, criando **+5h20m de separação** do Morning Call. Mesmo com atrasos de até 4 horas na fila, os workflows nunca mais colidirão.
- **Grade Anti-Colisão Definitiva:**

| Turno | Cron BRT | Pior Caso (+4h) | Separação Mínima |
|---|---|---|---|
| **Morning Call** | 09:47 | ~13:47 | — |
| **Coffee Break** | **15:07** | ~19:07 | +1h20m |
| **Resumo do Dia** | 19:22 | ~23:22 | +0h15m |

- **Protocolo de Contingência (ADR-051 | atualizado ADR-061):** Em caso de ausência de turno por falha de nuvem, o operador executa localmente:
  ```bash
  cd 4_Automacao_IA
  python update_market_data.py
  python editorial_engine.py --turn {morning|coffee|evening}
  cd ..
  git pull --rebase origin main
  git add 3_Front_End/editorial_feed.json
  git commit -m "☕ Manual: {Turno} (Contingência ADR-051)"
  git push
  ```
  > **Nota ADR-061:** O `auto_versioning.py` foi **removido** do protocolo de contingência. O robô de mercado cuida do cache-busting automaticamente a cada 15 min.

---

### 🔧 Blindagem Anti-Conflito de Rebase (v78.0 — ADR-061)
Em 27/05/2026, foi identificada a causa raiz real das falhas crônicas do Coffee Break e do Resumo do Dia.

**Sintoma:** Site exibindo "Carregando Coffee Break..." mesmo após a cron disparar com sucesso.

**Causa Raiz:** O `auto_versioning.py` era executado tanto nos 3 workflows editoriais quanto no `atualizar_mercado_hg.yml` (a cada 15 min). Ambos incrementavam o parâmetro `?v=XX` na **mesma linha** do `index.html`, gerando um **conflito de rebase silencioso**. O `editorial_feed.json` era gerado corretamente, mas o `git push` falhava — o conteúdo era descartado junto com o runner efêmero do GitHub Actions.

- **Remoção do `auto_versioning.py`:** Expurgado dos 3 workflows editoriais. O `atualizar_mercado_hg.yml` já cuida do cache-busting a cada 15 min — redundância desnecessária e perigosa.
- **`git pull --rebase` movido para ANTES do commit:** O runner sincroniza com o remoto primeiro; depois adiciona o editorial limpo por cima, sem possibilidade de conflito.
- **`git add` estreitado:** De `*.json *.html sw.js` para **somente `editorial_feed.json`** — único arquivo que cada turno editorial produz.
- **Janela legado extendida:** Coffee Break modo legado (sem `--turn`): de `< 16:30 BRT` para `< 20:00 BRT`, absorvendo atrasos extremos de fila.

---

### 🚀 Solução Definitiva Anti-Conflito + Watchdog (v79.0 — ADR-070.5)
Em 29/05/2026, foi implementada a solução definitiva que elimina 100% dos conflitos de git e das falhas por cron não confiável.

**Problema dual:**
1. **Race Condition de Git:** Quando o bot de mercado (`atualizar_mercado_hg.yml`) commitava entre o checkout e o push do workflow editorial, o `git pull --rebase` falhava com conflito ou `unstaged changes`.
2. **GitHub Cron Não Confiável:** No plano gratuito, crons são frequentemente atrasados ou suprimidos durante pico de fila, deixando turnos sem ser gerados.

**Solução — Dois Pilares:**

**Pilar 1 — Novo Fluxo Git (Anti-Conflict Definitivo):**
- `git fetch && git reset --hard origin/main` é executado **ANTES** dos scripts Python.
- O `editorial_engine.py` lê sempre o feed mais atual do remoto.
- O push usa um **loop de retry (3 tentativas)**: salva o conteúdo em `/tmp`, faz `reset --hard origin/main`, restaura o conteúdo, e tenta o push. Impossível conflitar.

| Antes | Depois |
|---|---|
| Checkout → Scripts → Commit → `git clean -fd` → `git pull --rebase` → Push | Checkout → **`git reset --hard origin/main`** → Scripts → Commit → **Retry Loop com reset antes de cada push** |

**Pilar 2 — Watchdog Editorial (`editorial-watchdog.yml`):**
- Roda a cada 30 minutos de Seg-Sex, das 09:30 às 20:30 BRT.
- **Fase 1 (Leve):** Lê o `editorial_feed.json` via GitHub API sem checkout. Se todos os turnos estão presentes, encerra em segundos.
- **Fase 2 (Completa, Condicional):** Só executa se detectou turno ausente. Faz checkout, instala deps, roda DeepSeek, publica.
- Janelas de verificação conservadoras (após os HA Crons): Morning ≥ 12:00 BRT, Coffee ≥ 17:00 BRT, Evening ≥ 21:00 BRT.

**Protocolo de Contingência (ADR-070.5 — Atualizado):**
O Watchdog elimina a necessidade de intervenção manual. Em caso de emergência extrema:
```bash
cd 4_Automacao_IA
python editorial_engine.py --turn {morning|coffee|evening}
cd ..
git add 3_Front_End/editorial_feed.json
git commit -m "☕ Manual: {Turno} (Contingência ADR-070.5)"
git pull --rebase origin main
git push
```

---

### 🛡️ Arquitetura Motor Triplo de Extração (Triple Engine) (v80.0 — ADR-064)
Em 29/05/2026, foi implementada uma arquitetura de extração com redundância extrema para os módulos de Sabedoria Premium e Radar de Eventos, garantindo imunidade contra bloqueios da Cloudflare e falhas de bibliotecas.

**O Motor Triplo (Fallback Cascade):**
1. **Motor Primário (Custo Zero):** `curl_cffi` (falsificação TLS de Chrome) ou `requests` nativo. Resolve 98% das extrações com máxima velocidade e 0 custo.
2. **Motor Secundário (Custo Zero):** `Jina Reader API`. Acionado automaticamente se o motor 1 receber erro de timeout ou bloqueio (403/Captcha). A infraestrutura de nuvem do Jina AI lê a página bloqueada, extrai o Markdown e nos devolve via Bearer token de graça.
3. **Motor Terciário (Redundância Gratuita Limitada):** `Firecrawl API`. Funciona como "Lifeboat". Só é disparado caso os métodos 1 e 2 falhem catastroficamente. Utiliza a chave da conta free de forma conservadora.

O sistema se torna **100% autônomo** (Zero Downtime) para coleta de dados brutos.

---

### 🌙 UX de Mercado Fechado e Badge Último Pregão (v81.0 — ADR-072)
Em 30/05/2026, foi identificado que o painel "Calls do Mercado" exibia o placeholder HTML estático "Carregando Morning Call..." durante fins de semana e feriados, mesmo havendo conteúdo válido no `editorial_feed.json` do último pregão.

**Causa Raiz:** O `editorial-service.js` não possuía qualquer lógica para distinguir entre: (a) dado inexistente vs. (b) dado de dia anterior. Falhas de cache do Service Worker também impediam o fetch e não havia fallback visual adequado.

**Solução — Três Camadas no `editorial-service.js`:**

1. **`checkMarketStatus(data)`** — Detecta se o dia é sábado ou domingo via fuso BRT nativo. Se sim, injeta um banner âmbar no painel:
   > 🌙 **Mercado B3 Fechado • Análise de 29/05/2026** — Próximos Calls: Segunda-feira

2. **Badge Dinâmico `Último Pregão`** — Adicionado na função `renderFeed()`. Quando a data do conteúdo não corresponde ao dia atual (BRT), um badge âmbar aparece ao lado da data em cada aba (Morning, Coffee, Evening).

3. **`renderMarketClosedState()`** — Fallback de emergência para falhas de rede ou cache corrompido. Substitui os placeholders "Carregando..." por uma mensagem clara e informativa, sem tela em branco ou loader infinito.

**Estrutura HTML/CSS adicionada ao `index.html`:**
- `div#market-status-banner` — container injetado entre o header de abas e o wrapper de conteúdo dos calls.
- `.market-status.weekend` — estilo glassmorphism âmbar (`rgba(251, 191, 36, 0.07)`).
- `.last-trading-badge` — badge inline nos elementos de data dos turnos editoriais.

**Resposta definitiva sobre comportamento esperado no fim de semana:**

| Cenário | Comportamento Esperado |
|---|---|
| Fim de semana / Feriado | Banner "Mercado Fechado" + conteúdo de sexta-feira com badge "Último Pregão" |
| Dia útil com conteúdo do dia | Nenhum banner, conteúdo exibido normalmente |
| Falha de rede / cache | Mensagem explicativa limpa, sem loading infinito |
| Dia útil sem conteúdo ainda | Placeholder original até o robô gerar o turno |

### ⏸️ Pausa Estratégica do Coffee Break (v82.0 — ADR-073)
**Data:** 10/06/2026

**Problema:** O Morning Call atrasava cronicamente até ~13:30 BRT (pela fila do GitHub Actions gratuito), colidindo com o Coffee Break (15:07 BRT) mesmo após separação de 5h20m. Resultado: falhas crônicas de publicação e consumo desnecessário de créditos DeepSeek sem entrega de valor.

**Arquivos alterados:**
- `editorial-coffee.yml` — crons comentadas (`# schedule:`), `workflow_dispatch` ativo para testes
- `editorial-watchdog.yml` — bloco de verificação Coffee break comentado (Fase 1 e 2)
- `3_Front_End/index.html` — aba `btn-tab-coffee` e article `#call-coffee` comentados via HTML
- `3_Front_End/js/editorial-service.js` — delay check removido, `if (turn === 'coffee') return;` em `triggerSelfHealing()`, `call-coffee` removido de `renderMarketClosedState()`, guard em `switchCallTab()`

**Para reativar:**
1. `editorial-coffee.yml` — descomente o bloco `schedule:`
2. `editorial-watchdog.yml` — descomente o bloco `# if [$BRT_HOUR -ge 16]...`
3. `index.html` — descomente o botão e o article do Coffee Break
4. `editorial-service.js` — reverta o guard e restaure os blocos comentados

---
*Documentação atualizada em 10/06/2026 — Milestone: Pausa Estratégica Coffee Break v82.0 (ADR-073).*
