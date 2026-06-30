# Projeto Titanium Social Bot (Automação do Instagram)

Este documento detalha o planejamento arquitetural e a infraestrutura necessária para integrar a Trilha dos Juros ao Instagram de forma automatizada (sem intervenção manual).

## 1. Visão Geral da Arquitetura
O objetivo é pegar os mesmos editoriais de altíssima qualidade gerados pelo DeepSeek (que já estão salvos no nosso banco de dados AWS DynamoDB) e publicá-los no Instagram usando a **Instagram Graph API**.

### O Fluxo de Automação
1. **Gatilho de Tempo:** O Amazon EventBridge aciona o *Social Bot* minutos após o Morning Call ou Resumo do Dia estar pronto no DynamoDB.
2. **Design Visual:** O texto é processado e "carimbado" em um template visual (`.png` ou `.jpg`) elegante e premium.
3. **Efeito Ken Burns (Vídeo Dinâmico):** Como o algoritmo do Instagram (Reels) entrega muito mais vídeos do que fotos paradas, o bot converte a imagem estática em um vídeo de 5 segundos com um leve efeito de zoom in (100% para 110%) usando a biblioteca `moviepy`.
4. **Hospedagem Temporária:** O vídeo é feito upload para uma URL pública segura temporária.
5. **Postagem Graph API:** O bot contata os servidores do Facebook/Meta, cria o contêiner de mídia e publica o Reels com a legenda completa e as hashtags.

## 2. Requisitos de Negócio (O que você precisa fazer)
Para o robô conseguir postar na sua página, a Meta (Facebook/Instagram) exige um protocolo rígido de permissões. Você precisará:

- [ ] **Criar uma Página no Instagram:** Ela deve ser convertida para "Conta Profissional/Criador de Conteúdo" ou "Conta Comercial".
- [ ] **Vincular a uma Página do Facebook:** O Instagram Graph API exige que o Instagram comercial esteja atrelado a uma página (Fanpage) no Facebook.
- [ ] **Acesso ao Meta for Developers:** Teremos que criar um "App" no portal de desenvolvedores da Meta para gerar os tokens de acesso de longa duração.

## 3. Componentes Técnicos
- **`InstagramClient`**: Módulo em Python que vai assinar as requisições para a Graph API da Meta (`/media` e `/media_publish`).
- **`MediaProcessor`**: Responsável por pegar as imagens de fundo e aplicar o efeito *Ken Burns*.
- **AWS Lambda (`social_runner`)**: Novo robô na AWS que vai rodar essa lógica logo depois que o `editorial_runner` terminar o trabalho dele.

## 4. Cronograma de Disparo Sugerido
Para maximizar o engajamento no Instagram:
- **09h45:** Posta o Morning Call (como Reels com texto no fundo e legenda com os detalhes).
- **18h45:** Posta o Resumo do Dia (fechamento do mercado).

---
*Documento gerado automaticamente pelo orquestrador de IA da Trilha dos Juros.*
