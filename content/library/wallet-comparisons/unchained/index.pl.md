---
title: "Porównanie Bitcoin-Safe i Unchained"
description: "Porównaj Bitcoin-Safe i Unchained pod względem konfiguracji multisig, prywatności, odzyskiwania i kosztów."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| Funkcja | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| Konfiguracja z jednym podpisem | [Kreator konfiguracji]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | Wprowadzenie skoncentrowane na multisig |
| Konfiguracja i testy multisig | [Testy odbierania i wysyłania do siebie]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [Instrukcja konfiguracji](https://diy.unchained.com/build-a-vault); testy niezweryfikowane |
| Pomoc osobista | Poradniki; pomoc zorganizuj samodzielnie | Dostępne wsparcie concierge |
| Dostawca przechowuje klucz | Nie; sam wybierasz posiadaczy kluczy | Tak; jeden klucz skarbca |
| Wydawanie bez dostawcy | Tak; wybrani podpisujący spełniają wymagany próg | Tak; klient przechowuje dwa klucze |
| Prywatna synchronizacja | [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}); brak zapytań Electrum | Dostawca otrzymuje klucze publiczne |
| Prywatna synchronizacja domyślnie | [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}) | Metoda synchronizacji niezweryfikowana |
| Prywatność | Konto powiernicze nie jest wymagane | Konto, dokument tożsamości i klucze publiczne |
| Koszt | Bezpłatne oprogramowanie; sprzęt dodatkowo płatny | Płatny skarbiec; concierge dodatkowo płatny |
| Dziedziczenie | [Przegląd do wydruku]({{< ref-fallback "library/inheritance-export" >}}); brak zarządzanej usługi | [Protokół dziedziczenia](https://help.unchained.com/unchained-inheritance-materials) |
| Informacje o odzyskiwaniu | [PDF deskryptora]({{< ref-fallback "library/pdf-export" >}}) i [przegląd dziedziczenia]({{< ref-fallback "library/inheritance-export" >}}) | Plik konfiguracyjny i [Caravan](https://help.unchained.com/what-is-caravan) |
| Otwarte oprogramowanie | [Otwarte oprogramowanie](https://github.com/andreasgriffin/bitcoin-safe) | Platforma hostowana; [Caravan](https://help.unchained.com/what-is-caravan) jest otwartym oprogramowaniem |
| Podpisane wydania | [Podpisane wydania]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Usługa hostowana |
| Odtwarzalne kompilacje | [Linux; Windows (podpis usunięty)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nie jest objęty | — Usługa hostowana |
| Niezależna weryfikacja | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Usługa hostowana |
{ .table .table-striped .align-middle }

</div>

[Zobacz wszystkie porównania portfeli]({{< ref-fallback "library/wallet-comparisons" >}})
