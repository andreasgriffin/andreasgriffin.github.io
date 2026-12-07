---
title: "Bitcoin-Safe a Casa — porównanie"
description: "Porównaj Bitcoin-Safe i Casa pod względem konfiguracji multisig, prywatności, odzyskiwania i kosztów."
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| Funkcja | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| Konfiguracja z jednym podpisem | ✅ [Kreator konfiguracji]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| Konfiguracja multisig i testy | ✅ [Testy odbierania i wysyłania do siebie]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Konfiguracja z instrukcjami; testy niezweryfikowane |
| Pomoc osobista | 🟡 Poradniki; pomoc trzeba zorganizować samodzielnie | ✅ W cenie; zależy od planu |
| Dostawca przechowuje klucz | ✅ Nie; samodzielnie wybierasz posiadaczy kluczy | 🟡 Tak; klucz odzyskiwania |
| Wydawanie bez dostawcy | ✅ Tak; wybrani sygnatariusze spełniają wymagany próg | ✅ Tak, w przypadku indywidualnych skarbców |
| Prywatna synchronizacja | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}); brak zapytań do Electrum | ❓ Dostawca obsługuje dane portfela |
| Prywatna synchronizacja domyślnie | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Metoda synchronizacji niezweryfikowana |
| Prywatność | ✅ Konto powiernicze nie jest wymagane | 🟡 Dane konta i portfela są udostępniane |
| Koszt | ✅ Bezpłatne oprogramowanie; sprzęt dodatkowo płatny | 🟡 Płatny skarbiec; Casa Pay bezpłatny |
| Dziedziczenie | 🟡 [Przegląd do wydruku]({{< ref-fallback "library/inheritance-export" >}}); brak usługi zarządzanej | ✅ [Usługa dziedziczenia](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv); zależy od planu |
| Informacje o odzyskiwaniu | ✅ [PDF deskryptora]({{< ref-fallback "library/pdf-export" >}}) i [przegląd dziedziczenia]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Suwerenne odzyskiwanie](https://casa.io/vault) |
| Otwarte oprogramowanie | ✅ [Otwarte oprogramowanie](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [Aplikacja o zamkniętym kodzie źródłowym](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| Podpisane wydania | ✅ [Podpisane wydania]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Niezweryfikowane |
| Odtwarzalne kompilacje | 🟡 [Linux; Windows (podpis usunięty)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nie jest objęty | ❓ Niezweryfikowane |
| Niezależna weryfikacja | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[Zobacz wszystkie porównania portfeli]({< ref "library/wallet-comparisons" >})
