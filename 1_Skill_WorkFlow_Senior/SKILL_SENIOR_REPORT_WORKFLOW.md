# 🧠 Skill Workflow: Consultoria de Investimentos Sênior

## 📝 Visão Geral
Este workflow define o padrão de excelência para a criação de relatórios de investimentos personalizados para clientes de alta renda (High Net Worth). A metodologia foca em **Blindagem Patrimonial**, **Proteção Inflacionária** e **Geração de Renda Passiva**.

## 🏗️ Pilares da Alocação (Estratégia Rayssa)
Para carteiras equilibradas (Moderado Estratégico), seguimos a divisão:
1.  **Liquidez e Oportunidade (30-35%):** CDB 100% CDI e LCI/LCA (Isentos).
2.  **Proteção de Ganho Real (25-30%):** Tesouro IPCA+ e Debêntures de Infraestrutura.
3.  **Seguro Global (20-25%):** Ouro (Reserva de Valor) e Câmbio (Dólar/Moeda Forte).
4.  **Motor de Renda (15-20%):** Ações pagadoras de dividendos (Setores Perenes: Energia, Bancos, Commodities).

## 🖋️ Tom de Voz e Persona
*   **Persona:** Consultor Private Bank / Estrategista Sênior.
*   **Linguagem:** Executiva, técnica mas acessível, em português (evitar anglicismos desnecessários).
*   **Diferenciais:** Focar sempre no "porquê" (tese) e não apenas no "quê" (ativo).

## 🎨 Diretrizes Visuais (Padrão A4)
*   **Estrutura:** 5 páginas bem definidas.
*   **Gráficos:** 
    *   *Doughnut* para Alocação Inicial.
    *   *Stacked Bars* (Barras Empilhadas) para Projeção Patrimonial, mostrando Capital Base vs. Lucro Acumulado.
*   **Compliance:** Inclusão obrigatória de avisos legais, fontes de pesquisa e perfil do investidor.

## 🔐 Segurança e Entrega Digital
*   **Gate de Segurança:** Implementação opcional de proteção por senha (JavaScript Gate) para URLs públicas.
*   **Deploy:** Hospedagem via GitHub Pages com certificado SSL (HTTPS) para acesso mobile e desktop 24/7.
*   **Privacidade:** Uso de links ofuscados ou proteção por senha para dados sensíveis.

## 📁 Ativos de Referência
*   **Template:** `TEMPLATE_RELATORIO_SENIOR.html`
*   **Exemplos Reais:**
    *   `investimento-rayssa.html` (Alocação Moderada - Maio/2026).
    *   `investimento-paula-baroni.html` (Alocação Blindada - Maio/2026).

---
**Documentado em:** 11/05/2026
**Responsável:** Eric Macedo - Trilha dos Juros

### Caso: Redundância Multi-Fonte v57.0 (11/05/2026)
*   **Sintoma:** Valores exibindo `0 pts` durante a pré-abertura (08h-10h).
*   **Causa Raiz:** HG Brasil reseta dados matinais. A blindagem anterior exibia o fallback seguro (0), mas o usuário percebia como erro.
*   **Ação Sênior:** Implementação de Failover Dinâmico. Agora o sistema aciona Yahoo Finance e AwesomeAPI automaticamente se a HG falhar.
*   **Status:** Resolvido / Arquitetura Bulletproof.

---
**Documentado em:** 11/05/2026
**Responsável:** Eric Macedo - Trilha dos Juros (Antigravity AI)

### Caso: Sincronização Tática e Contingência de Cron v70.3 (18/05/2026)
*   **Sintoma:** Morning Call e Coffee Break ausentes do site no horário habitual devido a atrasos de fila de cron no GitHub Actions.
*   **Causa Raiz:** Tráfego intenso nas filas compartilhadas do GitHub em horário comercial atrasou o disparo agendado (09:47 BRT). Divergência de 89 commits remotos do robô de mercado impedia push direto local.
*   **Ação Sênior:** Execução de reset completo local (`git reset --hard origin/main`), execução e validação local bem-sucedida do motor (`editorial_engine.py`), e realização de commit/push manual direto para forçar deploy imediato via CDN Edge da Vercel.
*   **Status:** Resolvido / Site atualizado e base de dados de mercado e editorial totalmente integradas.
