---
title: "Datenschutzerklärung"
description: "Datenschutzerklärung – Bitcoin-Safe-App, Website"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/de/code-signing-policy/"
  - "/de/bitcoin-safe-privacy-policy/"
---

# Datenschutzerklärung

## Bitcoin-Safe-App

Dieses Programm verwendet standardmäßig
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}), um Blockchain-Daten über Bitcoin-Peers abzurufen und lokal zu durchsuchen, ohne Wallet-Adressen bei einem Electrum-Server abzufragen
- ruft Mempool-Gebühreninformationen von [mempool.space](https://mempool.space/) ab

In den „Netzwerkeinstellungen“ können Sie einen eigenen Electrum-, Esplora- oder RPC-Server konfigurieren. Bestehende Wallets können ihre bisherigen Netzwerkeinstellungen behalten.

Beim Aktivieren der Sync&Chat-Funktion werden [Standard-Relays](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) verwendet, um verschlüsselte Daten an Ihre genehmigten, vertrauenswürdigen Geräte zu übertragen. Sie können in den Sync&Chat-Einstellungen eigene Relay(s) angeben.

Bitcoin-Peers und Netzwerkdienste können Verbindungsmetadaten wie Ihre IP-Adresse sehen. Auch angeforderte Blöcke sowie die gewählten Server oder Relays können die Privatsphäre beeinflussen.

### Wallet- und Finanzkonto-Metadaten

Bitcoin-Safe speichert den Wallet-Status und zugehörige Metadaten in einer lokalen Wallet-Datenbank auf Ihrem Gerät. Abhängig von den von Ihnen verwendeten Wallets und Funktionen kann dies Folgendes umfassen:

- Wallet- und Kontonamen sowie Kontostruktur.
- Ausgabedeskriptoren, erweiterte öffentliche Schlüssel (xpubs), Master-Fingerabdrücke, Ableitungspfade und Unterzeichnerkonfiguration.
- Empfangs- und Wechselgeldadressen, Transaktions-IDs und -verlauf, nicht ausgegebene Transaktionsausgänge (UTXOs), Guthaben und der zugehörige Blockchain-Status.
- Adress- und Transaktionslabels, Coin-Kategorien, Notizen oder Memos und andere Wallet-Metadaten.
- Metadaten öffentlicher Konten, die aus unterstützten Wallet-Anwendungen oder Wallet-Sicherungsdateien importiert wurden.

Diese Informationen können den Besitz von Wallets, Guthaben, finanzielle Aktivitäten oder Beziehungen zwischen Adressen offenlegen. Es kann sich um vertrauliche Finanzinformationen handeln, selbst wenn sie aus öffentlichen Schlüsseln oder öffentlichen Blockchain-Daten und nicht aus privaten Schlüsseln oder Wiederherstellungsphrasen bestehen.

### Lokale Wallet-Datenbank und Verschlüsselung

Die Wallet-Datenbank bleibt auf Ihrem Gerät. **Bitcoin-Safe lädt niemals die Wallet-Datenbank selbst auf eine Website hoch.** Die Datenbank wird nicht an die Website von Bitcoin-Safe gesendet oder als Datenbankdatei auf eine andere Website hochgeladen.

Wenn Sie ein Wallet-Passwort festlegen, werden die auf Ihrem Gerät gespeicherten Wallet-Daten mit diesem Passwort verschlüsselt. Wenn Sie kein Wallet-Passwort festlegen, ist diese passwortbasierte Verschlüsselung nicht aktiviert. Bewahren Sie Ihr Gerät und alle exportierten Wallet-Dateien oder Backups sicher auf.

Die Tatsache, dass die Datenbank nicht hochgeladen wird, bedeutet nicht, dass niemals individuelle Wallet-bezogene Informationen übermittelt werden. Einige Netzwerkverbindungen und optionale Funktionen senden spezifische Anfragen oder verschlüsselte Nachrichten, wie unten beschrieben. Diese Übertragungen erfolgen unabhängig vom Hochladen der lokalen Wallet-Datenbank.

### Netzwerkdienste und optionale Funktionen

- **Bitcoin-Peers und Gebühreninformationen:** Bitcoin-Safe verwendet Bitcoin-Peers, um Blockchain-Daten mit kompakten Blockfiltern abzurufen und zu scannen, ohne standardmäßig einen Electrum-Server nach Wallet-Adressen abzufragen. Außerdem werden Gebühreninformationen von [mempool.space](https://mempool.space/) angefordert. Diese Dienste können Verbindungsmetadaten wie Ihre IP-Adresse und die empfangenen Netzwerkanfragen beobachten.
- **Benutzerdefinierte Server:** Wenn Sie einen Electrum-, Esplora- oder RPC-Server konfigurieren, sendet Bitcoin-Safe diesem Server die Anforderungen, die für die von Ihnen verwendeten Wallet-Funktionen erforderlich sind. Je nach Server und Protokoll kann der Betreiber möglicherweise Wallet-bezogene Informationen wie Adressen, Skripte, Transaktions-IDs oder Aktivitäten im Zusammenhang mit Ihrer Verbindung sehen.
- **Sync & Chat:** Wenn Sie Sync & Chat aktivieren, sendet Bitcoin-Safe separate verschlüsselte Synchronisierungs- und Kollaborationsnachrichten an die konfigurierten Relay-Server, damit Ihre zugelassenen Geräte Informationen austauschen können. Dies ist kein Upload der Wallet-Datenbank. Relay-Betreiber beobachten möglicherweise weiterhin Verbindungsmetadaten wie IP-Adressen, Verbindungszeiten und Verkehrsmuster. Sie können Ihre eigenen Relais in den Einstellungen der Funktion konfigurieren.
- **Plugins von Drittanbietern:** Plugins können Zugriff auf Wallet-Informationen, einschließlich Labels, Adressen und Transaktionen, gewährt werden. Ein Plugin kann Informationen, auf die es zugreifen kann, entsprechend seiner Funktionalität und den Praktiken seines Herausgebers verarbeiten oder übertragen. Installieren Sie Plugins nur von Herausgebern, denen Sie vertrauen, und überprüfen Sie deren Datenschutzinformationen.
- **Importe und Exporte:** Dateien, die Sie importieren möchten, werden von Bitcoin-Safe für den angeforderten Import verarbeitet. Exportierte Wallet-Dateien und Backups sind separate Kopien und können vertrauliche Wallet- oder Konto-Metadaten enthalten; schützen Sie diese sorgfältig.

Das Bitcoin-Safe-Projekt kontrolliert nicht die Datenschutzpraktiken externer Knotenbetreiber, Serveranbieter, Relay-Betreiber oder Drittanbieter von Plugins. Wenn Sie deren Dienste nutzen, gelten deren eigene Richtlinien und Einstellungen.

## Website

Diese Website erhebt keine Daten und setzt keine Cookies.
