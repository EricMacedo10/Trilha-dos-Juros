# ADR 029: Redundância Multi-Fonte (Failover Inteligente)

## Status
Aprovado (v57.0)

## Contexto
Durante a janela de pré-abertura do mercado (08h - 10h), a API principal (HG Brasil) entra em manutenção/limpeza de dados, retornando valores nulos (`null`) para pontos de índices e cotações de moedas. Isso causava falhas visuais (valores zerados ou status de sincronismo infinito) na interface do usuário.

## Decisão
Implementar uma camada de **Failover Inteligente** no Frontend (`MarketGlobalService.js` e `ticker.js`):
1. **Índices de Ações:** Se HG retornar null, o sistema busca automaticamente no **Yahoo Finance**.
2. **Moedas/Câmbio:** Se HG retornar null, o sistema aciona a **AwesomeAPI** em tempo real.
3. **Persistência Visual:** Exibir traços (`---`) e variações percentuais imediatas em vez de textos de carregamento, simulando o comportamento de terminais profissionais (Bloomberg).

## Consequências
- **Positivas:** O site torna-se imune a falhas individuais de APIs; fim dos valores "zerados"; experiência de usuário profissional e estável 24/7.
- **Custos:** Pequeno aumento na latência de rede no primeiro carregamento em janelas de manutenção, mitigado pelo cache local.
