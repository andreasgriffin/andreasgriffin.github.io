---
title: "Sekretesspolicy"
description: "Sekretesspolicy – Bitcoin-Safe-appen, Webbplats"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/sv/code-signing-policy/"
  - "/sv/bitcoin-safe-privacy-policy/"
---

# Sekretesspolicy

## Bitcoin-Safe-appen

Detta program använder som standard
- [Kompakta blockfilter]({{< ref-fallback "library/compact-block-filters" >}}) att hämta och skanna blockchain-data genom Bitcoin-peers, utan att fråga en Electrum-server efter plånboksadresser
- hämtar information om mempoolavgift från [mempool.space](https://mempool.space/)

Du kan konfigurera din egen Electrum-, Esplora- eller RPC-server i "Nätverksinställningar". Befintliga plånböcker kan behålla sina tidigare nätverksinställningar.

När du aktiverar funktionen Sync&Chat [standardreläer](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) används för att överföra krypterad data till dina godkända betrodda enheter. Du kan ange dina egna relä(er) i Sync&Chat-inställningarna.

Bitcoin-kamrater och nätverkstjänster kan se anslutningsmetadata som din IP-adress. Begärda blockeringar och de servrar eller reläer du väljer kan också påverka integriteten.

## Webbplats

Den här webbplatsen samlar inte in några uppgifter och sparar inga kakor.
