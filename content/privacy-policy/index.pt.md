---
title: "Política de Privacidade"
description: "Política de Privacidade – Aplicação Bitcoin-Safe, Site"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/pt/code-signing-policy/"
  - "/pt/bitcoin-safe-privacy-policy/"
---

# Política de Privacidade

## Aplicação Bitcoin-Safe

Este programa utiliza por omissão
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) para obter e analisar dados da blockchain através de pares Bitcoin, sem consultar um servidor Electrum sobre os endereços da carteira
- obtém informações sobre as taxas do mempool de [mempool.space](https://mempool.space/)

Pode configurar o seu próprio servidor Electrum, Esplora ou RPC nas definições de rede. As carteiras existentes podem manter as suas definições de rede anteriores.

Ao ativar a funcionalidade Sync&Chat, são usados os [relés predefinidos](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) para transmitir dados encriptados para os seus dispositivos confiáveis aprovados. Pode especificar o(s) seu(s) próprio(s) relé(s) nas Definições do Sync&Chat.

Os pares Bitcoin e os serviços de rede podem ver metadados de ligação, como o seu endereço IP. Os blocos pedidos e os servidores ou relays escolhidos também podem afetar a privacidade.

## Site

Este site não recolhe dados nem instala cookies.
