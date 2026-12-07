---
title: "Politique de signature du code et politique de confidentialité de Bitcoin-Safe"
description: "Politique de signature du code"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
---


## Politique de signature du code


La signature de code gratuite est fournie par [SignPath.io](https://about.signpath.io/), certificat par [SignPath Foundation](https://signpath.org/)


## Politique de confidentialité
Ce programme utilise par défaut
- les [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) pour récupérer et analyser les données de la chaîne auprès de pairs Bitcoin, sans interroger un serveur Electrum sur les adresses du portefeuille
- récupère les informations de frais du mempool depuis [mempool.space](https://mempool.space/)

Vous pouvez configurer votre propre serveur Electrum, Esplora ou RPC dans les paramètres réseau. Les portefeuilles existants peuvent conserver leurs paramètres réseau précédents.

Lors de l'activation de la fonctionnalité Sync&Chat, les [relais par défaut](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) sont utilisés pour transmettre des données chiffrées à vos appareils approuvés et de confiance. Vous pouvez spécifier votre(s) propre(s) relais dans les paramètres de Sync&Chat.

Les pairs Bitcoin et les services réseau peuvent voir des métadonnées de connexion comme votre adresse IP. Les blocs demandés et les serveurs ou relais choisis peuvent aussi affecter la confidentialité.
