# Issue 002: Transição Segura da Poupança & Reformulação Estratégica do Banner do Blog (Aprenda) 🛡️📊

**Status:** Aberto / Backlog Prioritário (Agendado para execução amanhã cedo)  
**Módulo:** `3_Front_End/artigos.html` (Seção do Blog / Aprenda), Finanças Comportamentais & UX Copywriting  
**Prioridade:** Alta (Eliminação de redundância interna, alinhamento ético e conversão qualificada)  
**Autor:** Eric Macedo  
**Data de Criação:** 13 de Outubro de 2026  

---

## 1. Contexto e Diagnóstico Inicial

### 1.1. O Problema da Redundância Visual e de Conteúdo
Durante a revisão dos blocos da página `artigos.html`, identificou-se uma sobreposição direta entre o Banner Promocional (Seção 2) e a Grade de Artigos (Seção 4):
* **No Banner:** Falava-se de *"Do Vermelho ao Respiro: Como retomar o controle das suas contas / Ler Guia de Orçamento Gratuito"*.
* **Logo abaixo (Card 02):** Apresenta exatamente o mesmo tema: *"Gestão Pessoal: Orçamento Inteligente: A Regra 50/30/20 na Prática (Pare de fechar o mês no vermelho)"*.

> **Diagnóstico Sênior do Eric:** Ter o banner e o Card 02 tratando do mesmo tema (orçamento/dívidas) gera duplicidade cansativa, empobrece a experiência do usuário e desperdiça o espaço mais nobre da página.

### 1.2. A Pergunta Estratégica
> *"O que a pessoa que investe na poupança, mas lê sobre investimentos, realmente quer e procura?"*

---

## 2. Pesquisa de Finanças Comportamentais & Perfil do Leitor (ANBIMA / Kahneman)

Uma análise dos dados do **Raio X do Investidor Brasileiro (ANBIMA)** e da teoria econômica comportamental (*Prospect Theory / Loss Aversion* de Kahneman e Tversky) mapeia o perfil exato desse usuário:

### 2.1. Quem é esse investidor?
* **Ele não está falido:** Pelo contrário, tem o mérito raro de conseguir economizar em um país de renda apertada. Ele possui saldo na caderneta (R$ 5 mil, R$ 20 mil, R$ 50 mil ou mais).
* **Consumo de Conteúdo com Inércia:** Ele passa horas lendo sobre Tesouro Direto, CDBs, Selic e caixinhas digitais por sentir **FOMO** (*Fear of Missing Out* / medo de estar perdendo dinheiro), mas **não tem coragem de tirar o dinheiro da poupança**.

### 2.2. As 4 Travas Psicológicas que Paralisam o Poupador
1. **Aversão à Perda (*Loss Aversion*):** A dor psicológica de perder R$ 100 é 2,5 vezes superior ao prazer de ganhar R$ 100. Na poupança, o número nominal no extrato nunca diminui. O receio de ver o saldo menor amanhã em outro investimento ativa um alarme biológico de proteção.
2. **Paralisia por Escolha (*Choice Overload*):** Diante de dezenas de siglas (CDB, CDI, Selic, IPCA+, FGC, Come-cotas, Tabela Regressiva de IR), o cérebro satura e escolhe a inércia: deixa o dinheiro onde já está.
3. **Pânico da Liquidez:** Medo de que o dinheiro fique bloqueado por carência ou prazos longos e falte em uma emergência de saúde ou familiar num fim de semana.
4. **Fantasma do Leão / Burocracia:** Receio de que investir fora da poupança obrigue a declaração complexa de Imposto de Renda ou cause problemas com a Receita Federal.

---

## 3. A Solução Estratégica: A "Ponte da Transição Segura"

Em vez de repetir Orçamento Familiar, o Banner Superior do Blog assume o papel de **Ponte Psicológica de Transição**:

```
[ Banner Principal: A Ponte Segura da Poupança ]
                      │
                      ▼
[ Seção 3: Duelo Visual Interativo (Slider Poupança vs CDI Líquido) ]
                      │
                      ▼
┌─────────────────────┼─────────────────────┐
▼                     ▼                     ▼
[ Card 01 ]           [ Card 02 ]           [ Card 03 ]
Juros Compostos       Orçamento 50/30/20    O que é o CDI
(Longo Prazo)         (Organização Básica)  (Renda Fixa Básica)
```

### 3.1. Proposta Aprovada para o Banner
* **Tag / Badge:** `🛡️ TRANSIÇÃO SEGURA & SEM RISCO`
* **Título:** `O PRIMEIRO PASSO FORA DA POUPANÇA: COMO RENDER MAIS COM SEGURANÇA TOTAL`
* **Texto:**
  > *"Você já tem o mérito de poupar. Agora, entenda como fazer o seu dinheiro render até 40% a mais com a mesma segurança e liquidez da poupança — sem risco de ver seu saldo cair, sem fórmulas complexas e sem complicação com imposto."*
* **Ação do Botão (CTA):** `Ver Como Fazer a Transição Segura` 
  *(Com scroll suave guiando o usuário diretamente para o Duelo Interativo `#duelo-poupanca` ou abrindo o `artigo-cdi.html`).*

---

## 4. Plano de Ação para Execução (Amanhã Cedo)

- [ ] **1. Validação Final de Copy:** Confirmar com o Eric o texto exato do badge, título e descrição do banner.
- [ ] **2. Atualização no HTML:** Substituir o bloco `<section class="book-promo-banner">` em `3_Front_End/artigos.html`.
- [ ] **3. Conexão do Botão CTA:** Configurar o clique do botão para rolagem fluida até a âncora `#duelo-poupanca` (onde o usuário pode brincar com o slider e ver o ganho real de R$ 328+ a cada R$ 10.000).
- [ ] **4. Auditoria Visual e Mobile:** Validar via browser headless se o contraste, fontes e espaçamentos permanecem com nota 10 no desktop e no celular.
- [ ] **5. Sincronização de Cache e Deploy:**
  - Rodar `4_Automacao_IA/auto_versioning.py`.
  - Executar commit padronizado e push para `origin/main`.

---

## 5. Critérios de Sucesso
* **Zero redundância** com os cards de artigos da Seção 4.
* **Empatia e credibilidade máxima**, sem promessas milagrosas e sem linguagem agressiva de vendas.
* **Encaminhamento perfeito para o simulador interativo** já desenvolvido na página.
