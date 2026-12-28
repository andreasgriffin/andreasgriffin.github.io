---
title: "Polityka prywatności"
description: "Polityka prywatności – Aplikacja Bitcoin-Safe, Strona internetowa"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/pl/code-signing-policy/"
  - "/pl/bitcoin-safe-privacy-policy/"
---

# Polityka prywatności

## Aplikacja Bitcoin-Safe

Program domyślnie korzysta z:
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) do pobierania i lokalnego skanowania danych od węzłów Bitcoin bez wysyłania zapytań o adresy portfela do serwera Electrum
- pobiera informacje o opłatach w mempool z [mempool.space](https://mempool.space/)

W ustawieniach sieci można skonfigurować własny serwer Electrum, Esplora lub RPC. Istniejące portfele mogą zachować wcześniejsze ustawienia sieci.

Po włączeniu funkcji Sync&Chat używane są [domyślne przekaźniki](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) do przesyłania zaszyfrowanych danych na Twoje zatwierdzone, zaufane urządzenia. Możesz określić własny(-e) przekaźnik(i) w ustawieniach Sync&Chat.

Węzły Bitcoin i usługi sieciowe mogą widzieć metadane połączenia, takie jak adres IP. Żądane bloki oraz wybrane serwery i przekaźniki również mogą wpływać na prywatność.

## Strona internetowa

Ta strona nie zbiera danych ani nie zapisuje plików cookie.
