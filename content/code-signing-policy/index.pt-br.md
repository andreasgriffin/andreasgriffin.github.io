---
title: "Política de assinatura de código e política de privacidade Bitcoin-Safe"
description: "Política de assinatura de código"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
---


## Política de assinatura de código


Assinatura de código gratuita fornecida por [SignPath.io](https://about.signpath.io/), certificado pela [SignPath Foundation](https://signpath.org/)


## Política de privacidade
Este programa usa por padrão
- [Filtros de bloco compacto]({{< ref-fallback "library/compact-block-filters" >}}) para buscar e escanear dados de blockchain por meio de pares Bitcoin, sem consultar um servidor Electrum para obter endereços de carteira
- busca informações sobre taxas do mempool em [mempool.space](https://mempool.space/)

Você pode configurar seu próprio servidor Electrum, Esplora ou RPC em “Configurações de rede”. As carteiras existentes podem manter as configurações de rede anteriores.

Ao ativar o recurso Sync&Chat [relés padrão](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) são usados para transmitir dados criptografados para seus dispositivos confiáveis aprovados. Você pode especificar seus próprios relés nas configurações do Sync&Chat.

Os pares Bitcoin e os serviços de rede podem ver metadados de conexão, como seu endereço IP. Os blocos solicitados e os servidores ou retransmissores escolhidos também podem afetar a privacidade.
