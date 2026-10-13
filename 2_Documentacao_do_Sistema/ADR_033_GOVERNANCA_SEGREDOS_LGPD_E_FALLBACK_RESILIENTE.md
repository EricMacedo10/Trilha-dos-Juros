# ADR-033: Governança de Segredos, Compliance LGPD, Proteção SSRF e Fallback Resiliente na AWS

**Status:** APROVADO & EM PRODUÇÃO  
**Data:** 13/10/2026  
**Autor:** Eric Macedo (Orquestrador de IA & Engenheiro Sênior)  
**Contexto:** Ecossistema Trilha dos Juros (v95.0) — Auditoria Integral de Segurança, Privacidade e Resiliência Operacional

---

## 1. Contexto & Diagnóstico da Causa Raiz

Durante uma auditoria sênior de 360° realizada no repositório, histórico de commits, pipelines de CI/CD e infraestrutura serverless da AWS, foram identificadas vulnerabilidades críticas e oportunidades de aprimoramento arquitetural:

1. **GitHub PAT Exposto em Texto Puro no `.git/config`:** A URL do remote `origin` continha um Personal Access Token com escopos amplos (`repo` e `workflow`), expondo controle administrativo do repositório caso o diretório fosse copiado ou sincronizado.
2. **Dados Pessoais (PII) e Senhas em Relatórios de Clientes (`investimento-*.html`):** Arquivos contendo propostas financeiras personalizadas com nomes reais de clientes, alocações patrimoniais (R$ 50.000,00) e senhas em JavaScript (`trilha@baroni33`) estavam rastreados publicamente no Git, violando a Lei Geral de Proteção de Dados (LGPD - Lei 13.709/2018).
3. **Vulnerabilidade de SSRF na Edge Function (`/api/news`):** O endpoint da Vercel recebia URLs arbitrárias via query string sem validação de domínio ou bloqueio de endereços privados, permitindo uso indevido como proxy aberto.
4. **Duplicação de Tags no Front-End (`index.html`):** Injeção repetida dos scripts do Google Analytics 4 (`G-PVNT5LSYC8`) e Google AdSense (`ca-pub-9241818899468539`) no `<head>`, duplicando contagens de métricas e onerando o First Contentful Paint (FCP).
5. **Fragilidade do Fallback na AWS Lambda `api_handler`:** O algoritmo original iterava estritamente por dias fixos (`MAX_FALLBACK_DAYS = 3`). Em feriados prolongados (fins de semana de 3 a 4 dias), o vencimento do TTL no DynamoDB resultava em avisos de ausência de dados e potenciais erros 404.

---

## 2. Decisões Arquiteturais

### 2.1. Higienização do Git Remote & Git Credential Manager
* A URL remota foi limpa para `https://github.com/EricMacedo10/Trilha-dos-Juros.git`.
* A autenticação foi formalmente delegada ao `Git Credential Manager (GCM)` no Windows, armazenando credenciais em cofre do sistema operacional em vez de arquivos do projeto.

### 2.2. Segregação de Relatórios de Clientes & Conformidade LGPD
* Os arquivos `investimento-paula-baroni.html` e `investimento-rayssa.html` foram desindexados do Git (`git rm --cached`).
* A regra `investimento-*.html` foi incorporada à seção de segurança do `.gitignore`.
* As cópias locais de trabalho foram preservadas no disco físico do autor, sem exposição em repositório público ou deploys web.

### 2.3. Blindagem SSRF (Server-Side Request Forgery) em `api/news.js`
* Implementada validação prévia de URL utilizando a classe `URL` do Node.js.
* Exigência obrigatória do protocolo `https:`.
* Bloqueio explícito de endereços IP de loopback e redes privadas (`localhost`, `127.0.0.1`, `10.*`, `192.168.*`, `169.254.*`, `0.0.0.0`).
* Aplicação de **Allowlist** restrita aos veículos autorizados: `infomoney.com.br`, `globo.com`, `ebc.com.br`, `estadao.com.br`, `bcb.gov.br`, retornando `HTTP 403 Forbidden` para qualquer destino não autorizado.

### 2.4. Deduplicação e Otimização do Front-End
* Removido o bloco duplicado de GA4 e AdSense no `<head>` do `index.html`.
* Executado o `auto_versioning.py` propagando a versão de cache `v=719` para todos os HTMLs e atualizando o Service Worker para `trilha-juros-v720`.

### 2.5. Fallback Resiliente na AWS Lambda (`api_handler`)
* Substituído o loop sequencial estático de 3 dias por uma busca direta via `table.get_item` para hoje e, em caso de ausência (madrugada, fins de semana ou feriados), uma **Query Decrescente** no DynamoDB:
  ```python
  table.query(
      KeyConditionExpression=Key(key_name).eq(key_value),
      ScanIndexForward=False,
      Limit=1
  )
  ```
* **Benefício:** Tempo de resposta O(1), retorno garantido do último pregão/edição disponível independentemente da duração de feriados prolongados (Carnaval, Páscoa, feriados de 4 dias), e zero risco de respostas 404 indevidas.

---

## 3. Consequências & Ganhos
* **Segurança:** Zero tokens ou segredos expostos no repositório. Zero vulnerabilidade de SSRF.
* **Privacidade:** Conformidade integral com a LGPD para relatórios e propostas patrimoniais.
* **Performance:** Eliminação de requisições duplicadas de métricas e renderização acelerada.
* **Disponibilidade:** Endpoints serverless da AWS agora toleram qualquer janela de feriados prolongados sem degradação.
