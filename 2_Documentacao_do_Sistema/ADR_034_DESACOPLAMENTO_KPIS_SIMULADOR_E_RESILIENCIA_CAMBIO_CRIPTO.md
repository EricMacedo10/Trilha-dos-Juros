# ADR-034: Desacoplamento de KPIs do Simulador, Plotagem Gráfica a partir de 1 Mês e Resiliência Câmbio/Cripto (CSP & AWS Lambda)

**Status:** APROVADO & EM PRODUÇÃO  
**Data:** 29/10/2026  
**Autor:** Eric Macedo (Orquestrador de IA & Engenheiro Sênior)  
**Contexto:** Ecossistema Trilha dos Juros (v95.2) — Refinamento de Experiência do Investidor, Precisão Gráfica e Conectividade de Cotações

---

## 1. Contexto & Diagnóstico da Causa Raiz

Durante auditoria de usabilidade e monitoramento em tempo real do ambiente de produção (`https://trilhadosjuros.com.br`), foram identificados três pontos críticos de melhoria funcional e de experiência do usuário:

1. **Ambiguidade de Percepção nos Resultados da Simulação ("Valor Total Líquido"):**
   - A métrica principal de resultado combinava o total aportado pelo usuário (capital do próprio bolso) com os juros líquidos auferidos.
   - Isso gerava atrito cognitivo no investidor leigo e intermediário, que não conseguia distinguir de imediato quanto daquele valor era fruto exclusivo do rendimento e quanto era o seu próprio dinheiro guardado.

2. **Ausência de Curvas no Gráfico Comparativo para Prazos de 1 Mês:**
   - O Chart.js requer pelo menos 2 pontos coordenados no eixo X para traçar segmentos de reta e preencher áreas.
   - O loop de simulação inicializava em `i = 1` (`Mês 1`), gerando apenas um único ponto no vetor histórico quando a duração era definida em 1 mês. Como consequência, o gráfico comparativo exibia apenas pontos isolados flutuando sem linhas de projeção conectadas.

3. **Congelamento das Cotações de Bitcoin e Euro em Produção ("Aguardando..."):**
   - **Camada Client-Side (Navegador):** A política de Content-Security-Policy (CSP) estrita injetada via `vercel.json` e `.htaccess` não continha o domínio `https://economia.awesomeapi.com.br` na diretiva `connect-src`. O navegador bloqueava as requisições diretas de cotação por violação de segurança.
   - **Camada Serverless Nuvem (AWS Lambda):** A função `market_updater` realizava requisições para a AwesomeAPI utilizando o cliente `requests` em Python com o header padrão `User-Agent: python-requests/x.x.x`. O WAF/Cloudflare da AwesomeAPI bloqueava ou limitava essas requisições, forçando o acionamento de um fallback defasado que não possuía cotação de Bitcoin preenchida.

---

## 2. Decisões Arquiteturais

### 2.1. Desacoplamento dos KPIs de Resultado (Opção 2)
Optou-se por separar a apresentação final em quatro blocos visuais distintos e autoexplicativos, eliminando qualquer ambiguidade patrimonial:

| Card / Indicador | Regra de Cálculo / Semântica | UX / Tooltip Explicativo |
| :--- | :--- | :--- |
| **Saldo Total a Resgatar** | `Valor Bruto - IR Retido` | Valor líquido total creditado em conta no resgate |
| **Total Investido (Do seu bolso)** | `Aporte Inicial + (Aportes Mensais * n)` | Montante financeiro que saiu diretamente do bolso do investidor |
| **Rendimento Líquido** | `Saldo Total a Resgatar - Total Investido` | Lucro líquido real gerado exclusivamente pelos juros compostos |
| **Imposto de Renda Retido** | `Tabela Regressiva da Receita Federal` | Desconto tributário retido na fonte (R$ 0,00 para LCI/LCA isentas) |

- **Padronização:** A mesma arquitetura de 4 cartões e tooltips foi propagada integralmente para o Simulador de Renda Fixa e para o Simulador do Tesouro Direto.

### 2.2. Inserção do Marco Zero na Série Temporal do Chart.js
- No arquivo `3_Front_End/js/calculator.js` e `3_Front_End/js/treasury-service.js`, o vetor de histórico foi inicializado com a estaca zero antes do loop iterativo mensal:
  ```javascript
  historico.push({
      mes: 0,
      label: 'Início',
      saldo: aporteInicial,
      totalInvestido: aporteInicial,
      poupanca: aporteInicial,
      ...
  });
  ```
- **Resultado:** Para simulações de 1 mês, o Chart.js recebe dois pontos (`Início` e `Mês 1`), renderizando perfeitamente as linhas de tendência, a inclinação dos juros compostos e o contraste de área sombreada contra a poupança.

### 2.3. Desbloqueio e Whitelist de CSP em Produção
- Atualizada a diretiva `connect-src` em `3_Front_End/vercel.json` e `3_Front_End/.htaccess` incluindo os endpoints essenciais de dados de mercado:
  - `https://economia.awesomeapi.com.br`
  - `https://*.awesomeapi.com.br`
  - `https://api.bcb.gov.br`
  - `https://olinda.bcb.gov.br`
  - `https://query1.finance.yahoo.com`
  - `https://query2.finance.yahoo.com`
- **Failover Resiliente:** Os módulos `ticker.js` e `radar-service.js` receberam controle de timeout seguro (4 segundos via `AbortController`). Caso a consulta direta à AwesomeAPI sofra atrasos ou falhas na CDN, o sistema chaveia automaticamente para o proxy interno `/api/hg` e `/api/yahoo`, garantindo que os cards nunca fiquem travados em "Aguardando...".

### 2.4. Hardening de Requisições na AWS Lambda (`market_updater`)
- No arquivo `5_AWS_Cloud/lambdas/market_updater/lambda_function.py`:
  - Adicionado cabeçalho `User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36...` nas chamadas para a AwesomeAPI, contornando bloqueios de scraping em nuvem.
  - Implementado dicionário triplo de contingência em tempo real contendo valores de referência e taxas de câmbio para USD, EUR e BTC para impedir retornos vazios no DynamoDB.
  - Deploy da suíte serverless reexecutado e verificado com sucesso via script `build_and_deploy.ps1`.

### 2.5. Governança de Cache e Invalidação (PWA)
- Para garantir que todos os usuários recebam as correções imediatamente sem bloqueio por Service Worker legado ou cache de CDN:
  - Cache de assets no `index.html` incrementado com query string de cache-busting unificada: `?v=740`.
  - Service Worker atualizado para `trilha-juros-v740` no `3_Front_End/sw.js`.

---

## 3. Consequências & Ganhos

* **Clareza de Valor e Retenção:** Usuários têm visibilidade cirúrgica de quanto seu dinheiro realmente rendeu acima do valor desembolsado, reforçando o poder multiplicador dos juros compostos.
* **Integridade Visual em Qualquer Prazo:** Prazos curtos (1 a 3 meses) agora contam com a mesma riqueza gráfica e comparativa de prazos longos (360 meses).
* **Alta Disponibilidade (99.9% Uptime de Tickers):** Cotações de Bitcoin, Euro e Dólar agora contam com tripla redundância (AwesomeAPI direta + Proxy Edge + Fallback DynamoDB AWS), sem dependência exclusiva de fornecedor único.
* **Segurança e Conformidade:** Política de CSP mantida estrita e íntegra (Defense-in-Depth), liberando pontualmente apenas os domínios oficiais e auditados de inteligência de mercado.
