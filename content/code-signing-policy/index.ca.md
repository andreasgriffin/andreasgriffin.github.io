---
title: "Política de signatura de codi i política de privadesa de Bitcoin-Safe"
description: "Política de signatura de codi"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
---


## Política de signatura de codi


La signatura de codi gratuïta és proporcionada per [SignPath.io](https://about.signpath.io/), i el certificat és emès per la [SignPath Foundation](https://signpath.org/)


## Política de privadesa
Aquest programa utilitza per defecte
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) per obtenir i analitzar dades de la cadena mitjançant nodes Bitcoin, sense consultar les adreces de la cartera a un servidor Electrum
- recupera informació sobre les comissions del mempool de [mempool.space](https://mempool.space/)

Podeu configurar el vostre servidor Electrum, Esplora o RPC a la configuració de xarxa. Les carteres existents poden conservar la configuració de xarxa anterior.

Quan s'activa la funció Sync&Chat, s'utilitzen [relays per defecte](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) per transmetre dades xifrades als vostres dispositius de confiança aprovats. Podeu especificar el vostre(s) relay(s) a la "Configuració de Sync&Chat".

Els nodes Bitcoin i els serveis de xarxa poden veure metadades de connexió com la vostra adreça IP. Els blocs sol·licitats i els servidors o relés escollits també poden afectar la privadesa.
