# ADR 028: Blindagem Sênior de Frontend (Null Safety Hardening)

## Status
Aceito

## Contexto
O sistema depende de APIs externas (HG Brasil, Yahoo Finance, AwesomeAPI) para exibir cotações em tempo real. Em cenários de instabilidade na fonte de dados, feriados ou janelas de abertura de mercado, essas APIs podem retornar campos como `null` ou `undefined`, mesmo mantendo a estrutura do JSON válida.

Anteriormente, o código frontend tentava realizar operações de formatação (como `.toFixed(2)` ou `.toLocaleString()`) diretamente nesses valores. Isso resultava em erros fatais de JavaScript (`TypeError: Cannot read properties of null`), que interrompiam a execução do script `init()`. Como consequência, os loaders de "Sincronizando..." nunca eram removidos, travando a interface do usuário.

## Decisão
Implementar uma camada de **Null Safety** (Blindagem de Nulos) em todos os métodos de renderização do `MarketGlobalService.js` e `ticker.js`.

1.  **Verificação de Tipo Obrigatória:** Antes de qualquer formatação numérica, o sistema deve validar se o dado é do tipo `number`.
2.  **Fallback Visual Elegante:** Caso o dado seja nulo ou inválido, o sistema deve exibir valores padrão (`0.00`, `0 pts` ou `---`) em vez de lançar uma exceção.
3.  **Resiliência de Execução:** O uso de operadores lógicos (`||`) e verificações explícitas garante que a falha em um único ativo não "contamine" o restante da renderização da página.

## Consequências
*   **Positivas:** O site torna-se imune a instabilidades ruidosas das APIs de mercado. A percepção de erro para o usuário final é minimizada (verá um valor zerado temporariamente em vez de uma tela travada).
*   **Negativas:** Requer uma disciplina maior no desenvolvimento de novos módulos de visualização para manter o padrão de blindagem.

---
**Data:** 11/05/2026
**Responsável:** Antigravity AI (Senior Mode)
