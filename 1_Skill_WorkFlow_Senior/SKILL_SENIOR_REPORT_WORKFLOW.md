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
*   **Link de Exemplo:** `investimento-rayssa.html` (Caso Rayssa - Maio/2026).

---
**Documentado em:** 11/05/2026
**Responsável:** Eric Macedo - Trilha dos Juros

## 🚨 Log de Incidentes e Resiliência
### Caso: HG Brasil Sync Loop (11/05/2026)
*   **Sintoma:** Frontend travado em "Sincronizando ativos...".
*   **Causa Raiz:** API HG Brasil retornando valores nulos (`null`) em campos de preço (pré-abertura de mercado). O frontend não possuía tratamento de erro para valores não-numéricos em funções de formatação (`.toFixed`).
*   **Ação Sênior:** Implementação de "Blindagem de Nulos" (Null Safety) nos módulos `MarketGlobalService` e `ticker.js`. Atualização de segredos na Vercel e GitHub.
*   **Lição Aprendida:** Nunca confiar na integridade total de APIs externas; o frontend deve ser resiliente e possuir fallbacks visuais para cada campo de dado.
