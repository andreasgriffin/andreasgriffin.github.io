---
title: "Code-Signing-Richtlinie und Datenschutzrichtlinie von Bitcoin-Safe"
description: "Richtlinie zur Code-Signierung"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
---


## Richtlinie zur Code-Signierung


Kostenlose Code-Signierung, bereitgestellt von [SignPath.io](https://about.signpath.io/), Zertifikat von der [SignPath Foundation](https://signpath.org/)


## Datenschutzrichtlinie
Dieses Programm verwendet standardmäßig
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}), um Blockchain-Daten über Bitcoin-Peers abzurufen und lokal zu durchsuchen, ohne Wallet-Adressen bei einem Electrum-Server abzufragen
- ruft Mempool-Gebühreninformationen von [mempool.space](https://mempool.space/) ab

In den „Netzwerkeinstellungen“ können Sie einen eigenen Electrum-, Esplora- oder RPC-Server konfigurieren. Bestehende Wallets können ihre bisherigen Netzwerkeinstellungen behalten.

Beim Aktivieren der Sync&Chat-Funktion werden [Standard-Relays](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) verwendet, um verschlüsselte Daten an Ihre genehmigten, vertrauenswürdigen Geräte zu übertragen. Sie können in den Sync&Chat-Einstellungen eigene Relay(s) angeben.

Bitcoin-Peers und Netzwerkdienste können Verbindungsmetadaten wie Ihre IP-Adresse sehen. Auch angeforderte Blöcke sowie die gewählten Server oder Relays können die Privatsphäre beeinflussen.
