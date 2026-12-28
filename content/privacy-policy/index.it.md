---
title: "Informativa sulla privacy"
description: "Informativa sulla privacy – App Bitcoin-Safe, Website"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/it/code-signing-policy/"
  - "/it/bitcoin-safe-privacy-policy/"
---

# Informativa sulla privacy

## App Bitcoin-Safe

Questo programma utilizza per impostazione predefinita
- i [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) per ottenere e analizzare i dati della blockchain dai peer Bitcoin, senza interrogare un server Electrum sugli indirizzi del wallet
- ottiene le informazioni sulle commissioni del mempool da [mempool.space](https://mempool.space/)

Nelle impostazioni di rete puoi configurare un tuo server Electrum, Esplora o RPC. I wallet esistenti possono mantenere le precedenti impostazioni di rete.

Quando si abilita la funzione Sync&Chat vengono utilizzati i [default relays](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) per trasmettere dati crittografati ai tuoi dispositivi fidati approvati. Puoi specificare i tuoi relay nelle impostazioni di Sync&Chat.

I peer Bitcoin e i servizi di rete possono vedere metadati di connessione come il tuo indirizzo IP. Anche i blocchi richiesti e i server o relay scelti possono influire sulla privacy.

## Website

Questo sito non raccoglie dati e non installa cookie.
