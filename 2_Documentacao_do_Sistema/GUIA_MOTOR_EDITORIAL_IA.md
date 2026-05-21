# Guia do Motor Editorial IA-Driven (Trilha dos Juros - v76.0)

Este guia descreve o funcionamento do sistema automatizado de geração de conteúdo para o **Editorial Hub**, atualizado para a arquitetura de **Trava Temporal de Segurança** em 21/05/2026. Última revisão técnica: 21/05/2026 (v76.0 - Blindagem de Turnos Isolados).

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

| Workflow | Arquivo | Cron UTC | BRT | Comando |
|---|---|---|---|---|
| **🌅 Morning Call** | `editorial-morning.yml` | `47 12 * * 1-5` | 09:47 | `--turn morning` |
| **☕ Coffee Break** | `editorial-coffee.yml` | `37 16 * * 1-5` | 13:37 | `--turn coffee` |
| **🌆 Resumo do Dia** | `editorial-evening.yml` | `22 22 * * 1-5` | 19:22 | `--turn evening` |

*   **Isolamento Nuclear**: Se o Morning Call falhar, o Coffee Break e o Resumo do Dia rodam normalmente (e vice-versa).
*   **Concurrency Group**: Todos os 3 compartilham o grupo `editorial-deploy`, garantindo que nunca façam `git push` simultaneamente.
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
| **Morning Call** | `< 14:00` | Bloqueado com log de aviso |
| **Coffee Break** | `11:00 – 16:30` | Bloqueado com log de aviso |
| **Resumo do Dia** | `≥ 17:30` | Bloqueado: *"O mercado B3 ainda está ABERTO. Abortando."* |

- **Validações Independentes:** A checagem de existência (`should_generate()`) e a checagem temporal foram desacopladas, com mensagens de log distintas para diagnóstico preciso (turno já existente vs. fora da janela).
- **Imunidade a Disparos Prematuros:** Mesmo que um `workflow_dispatch` manual ou atraso de cron dispare o workflow do Evening às 10h da manhã, o motor recusa a geração e encerra silenciosamente.

---
*Documentação atualizada em 21/05/2026 - Milestone: Trava Temporal de Segurança Editorial (v76.0 — ADR-056).*
