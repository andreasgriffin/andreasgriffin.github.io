---
title: "Política de Privacidade"
description: "Política de Privacidade – Aplicativo Bitcoin-Safe, Site"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/pt-br/code-signing-policy/"
  - "/pt-br/bitcoin-safe-privacy-policy/"
---

# Política de Privacidade

## Aplicativo Bitcoin-Safe

Este programa usa por padrão
- [Filtros de bloco compacto]({{< ref-fallback "library/compact-block-filters" >}}) para buscar e escanear dados de blockchain por meio de pares Bitcoin, sem consultar um servidor Electrum para obter endereços de carteira
- busca informações sobre taxas do mempool em [mempool.space](https://mempool.space/)

Você pode configurar seu próprio servidor Electrum, Esplora ou RPC em “Configurações de rede”. As carteiras existentes podem manter as configurações de rede anteriores.

Ao ativar o recurso Sync&Chat [relés padrão](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) são usados para transmitir dados criptografados para seus dispositivos confiáveis aprovados. Você pode especificar seus próprios relés nas configurações do Sync&Chat.

Os pares Bitcoin e os serviços de rede podem ver metadados de conexão, como seu endereço IP. Os blocos solicitados e os servidores ou retransmissores escolhidos também podem afetar a privacidade.

### Metadados de carteira e contas financeiras

Bitcoin-Safe armazena o estado da carteira e metadados relacionados em um banco de dados de carteira local no seu dispositivo. Dependendo das carteiras e dos recursos que você usa, isso pode incluir:

- Carteira e nomes de contas e estrutura de contas.
- Descritores de saída, chaves públicas estendidas (xpubs), impressões digitais mestres, caminhos de derivação e configuração de signatários.
- Receber e alterar endereços, IDs e histórico de transações, saídas de transações não gastas (UTXOs), saldos e estado de blockchain relacionado.
- Etiquetas de endereço e transação, categorias de moedas, notas ou memorandos e outros metadados da carteira.
- Metadados de contas públicas importados de aplicativos de carteira suportados ou arquivos de backup de carteira.

Essas informações podem revelar propriedade de carteiras, saldos, atividades financeiras ou relações entre endereços. Podem ser informações financeiras confidenciais, mesmo quando consistem em chaves públicas ou dados públicos de blockchain, em vez de chaves privadas ou frases de recuperação.

### Banco de dados de carteira local e criptografia

O banco de dados da carteira permanece no seu dispositivo. **O Bitcoin-Safe nunca carrega o próprio banco de dados da carteira para um site.** O banco de dados não é enviado para o site do Bitcoin-Safe ou carregado como um arquivo de banco de dados para outro site.

Se você definir uma senha de carteira, os dados da carteira armazenados em seu dispositivo serão criptografados usando essa senha. Se você não definir uma senha de carteira, esta criptografia baseada em senha não será habilitada. Mantenha seu dispositivo e todos os arquivos de carteira exportados ou backups seguros.

O facto de a base de dados não ser carregada não significa que nenhuma informação individual relacionada com a carteira seja transmitida. Algumas conexões de rede e recursos opcionais enviam solicitações específicas ou mensagens criptografadas, conforme descrito abaixo. Essas transmissões são separadas do upload do banco de dados da carteira local.

### Serviços de rede e recursos opcionais

- **Peers Bitcoin e informações sobre taxas:** Bitcoin-Safe usa peers Bitcoin para recuperar e digitalizar dados de blockchain com Filtros de Bloco Compacto, sem consultar um servidor Electrum para endereços de carteira por padrão. Ele também solicita informações sobre taxas de [mempool.space](https://mempool.space/). Esses serviços podem observar metadados de conexão, como seu endereço IP e as solicitações de rede que recebem.
- **Servidores personalizados:** Se você configurar um servidor Electrum, Esplora ou RPC, o Bitcoin-Safe envia a esse servidor as solicitações necessárias para as funções de carteira que você usa. Dependendo do servidor e do protocolo, a operadora poderá ver informações relacionadas à carteira, como endereços, scripts, IDs de transação ou atividades associadas à sua conexão.
- **Sincronização e Bate-papo:** Se você ativar Sincronização e Bate-papo, o Bitcoin-Safe envia mensagens criptografadas separadas de sincronização e colaboração para os servidores de retransmissão configurados para que seus dispositivos aprovados possam trocar informações. Este não é um upload do banco de dados da carteira. Os operadores de retransmissão ainda podem observar metadados de conexão, como endereços IP, tempos de conexão e padrões de tráfego. Você pode configurar seus próprios relés nas configurações do recurso.
- **Plugins de terceiros:** Os plug-ins podem ter acesso às informações da carteira, incluindo rótulos, endereços e transações. Um plugin pode processar ou transmitir informações que pode acessar de acordo com sua funcionalidade e as práticas de seu editor. Instale plug-ins apenas de editores em que você confia e revise suas informações de privacidade.
- **Importações e exportações:** Os arquivos que você escolhe importar são processados ​​pelo Bitcoin-Safe para a importação solicitada. Os arquivos e backups de carteira exportados são cópias separadas e podem conter metadados confidenciais de carteira ou conta; proteja-os cuidadosamente.

O projeto Bitcoin-Safe não controla as práticas de privacidade de operadores de nós externos, provedores de servidores, operadores de retransmissão ou editores de plug-ins terceirizados. Suas próprias políticas e configurações se aplicam quando você usa seus serviços.

## Site

Este site não coleta dados nem define cookies.
