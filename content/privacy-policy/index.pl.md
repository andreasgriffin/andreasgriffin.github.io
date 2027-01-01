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

### Metadane portfela i konta finansowego

Bitcoin-Safe przechowuje stan portfela i powiązane metadane w lokalnej bazie danych portfela na Twoim urządzeniu. W zależności od portfeli i funkcji, z których korzystasz, może to obejmować:

- Nazwy portfeli i kont oraz struktura konta.
- Deskryptory wyjściowe, rozszerzone klucze publiczne (xpubs), główne odciski palców, ścieżki wyprowadzania i konfiguracja osoby podpisującej.
- Otrzymuj i zmieniaj adresy, identyfikatory i historię transakcji, niewydane dane wyjściowe transakcji (UTXO), salda i powiązany stan łańcucha bloków.
- Etykiety adresowe i transakcyjne, kategorie monet, notatki lub notatki oraz inne metadane portfela.
- Metadane konta publicznego zaimportowane z obsługiwanych aplikacji portfela lub plików kopii zapasowych portfela.

Informacje te mogą ujawnić własność portfela, salda, działalność finansową lub relacje między adresami. Mogą to być wrażliwe informacje finansowe, nawet jeśli składają się z kluczy publicznych lub publicznych danych typu blockchain, a nie z kluczy prywatnych lub fraz odzyskiwania.

### Lokalna baza danych portfela i szyfrowanie

Baza danych portfela pozostaje na Twoim urządzeniu. **Bitcoin-Safe nigdy nie przesyła samej bazy danych portfela na stronę internetową.** Baza danych nie jest wysyłana na stronę Bitcoin-Safe ani przesyłana jako plik bazy danych na inną stronę internetową.

Jeśli ustawisz hasło do portfela, dane portfela przechowywane na Twoim urządzeniu będą szyfrowane przy użyciu tego hasła. Jeśli nie ustawisz hasła do portfela, szyfrowanie oparte na hasłach nie będzie włączone. Chroń swoje urządzenie oraz wszelkie wyeksportowane pliki portfela i kopie zapasowe.

To, że baza danych nie została przesłana, nie oznacza, że ​​nie są przesyłane żadne informacje dotyczące poszczególnych portfeli. Niektóre połączenia sieciowe i funkcje opcjonalne wysyłają określone żądania lub zaszyfrowane wiadomości, jak opisano poniżej. Transmisje te są niezależne od przesyłania lokalnej bazy danych portfela.

### Usługi sieciowe i funkcje opcjonalne

- **Informacje o partnerach Bitcoin i opłatach:** Bitcoin-Safe wykorzystuje peery Bitcoin do pobierania i skanowania danych blockchain za pomocą Compact Block Filters, bez domyślnego wysyłania zapytań do serwera Electrum o adresy portfeli. Żąda także informacji o opłatach od [mempool.space](https://mempool.space/). Usługi te mogą obserwować metadane połączenia, takie jak adres IP użytkownika i otrzymywane żądania sieciowe.
- **Serwery niestandardowe:** Jeśli skonfigurujesz serwer Electrum, Esplora lub RPC, Bitcoin-Safe wysyła do tego serwera żądania potrzebne do funkcji portfela, z których korzystasz. W zależności od serwera i protokołu operator może zobaczyć informacje związane z portfelem, takie jak adresy, skrypty, identyfikatory transakcji lub aktywność powiązana z Twoim połączeniem.
- **Synchronizacja i czat:** Jeśli włączysz Synchronizację i czat, Bitcoin-Safe wysyła oddzielne zaszyfrowane wiadomości dotyczące synchronizacji i współpracy do skonfigurowanych serwerów przekazujących, aby Twoje zatwierdzone urządzenia mogły wymieniać informacje. To nie jest przesyłanie bazy danych portfela. Operatorzy przekazujący mogą nadal obserwować metadane połączenia, takie jak adresy IP, czasy połączeń i wzorce ruchu. Możesz skonfigurować własne przekaźniki w ustawieniach tej funkcji.
- **Wtyczki innych firm:** Wtyczki mogą mieć dostęp do informacji o portfelu, w tym etykiet, adresów i transakcji. Wtyczka może przetwarzać lub przesyłać informacje, do których ma dostęp zgodnie ze swoją funkcjonalnością i praktykami wydawcy. Instaluj wtyczki tylko od zaufanych wydawców i zapoznaj się z ich informacjami dotyczącymi prywatności.
- **Import i eksport:** Pliki, które zdecydujesz się zaimportować, są przetwarzane przez Bitcoin-Safe dla żądanego importu. Wyeksportowane pliki portfela i kopie zapasowe są oddzielnymi kopiami i mogą zawierać wrażliwe metadane portfela lub konta; chroń je ostrożnie.

Projekt Bitcoin-Safe nie kontroluje praktyk prywatności operatorów zewnętrznych węzłów, dostawców serwerów, operatorów przekazujących ani zewnętrznych wydawców wtyczek. Podczas korzystania z ich usług obowiązują ich własne zasady i ustawienia.

## Strona internetowa

Ta strona nie zbiera danych ani nie zapisuje plików cookie.
