---
title: "Porównanie Bitcoin-Safe i Sparrow Wallet"
description: "Porównaj Bitcoin-Safe i Sparrow Wallet pod względem konfiguracji portfela, bezpieczeństwa i obsługiwanych funkcji."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Funkcja | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| Konfiguracja z jednym podpisem | ✅ [Kreator konfiguracji]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Konfiguracja portfela](https://sparrowwallet.com/docs/quick-start.html) |
| Konfiguracja i testy multisig | ✅ [Testy odbierania i wysyłania do siebie]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Konfiguracja portfela](https://sparrowwallet.com/features/); testy niezweryfikowane |
| Sprzęt i multisig | ✅ [Sprzęt i multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Sprzęt i multisig |
| Przechowywanie kluczy | ✅ [Sprzętowy sygnatariusz]({{< ref-fallback "library/hardware-signer-only" >}}) W sieci głównej wymagany jest sprzętowy sygnatariusz | 🟡 Klucze sprzętowe lub programowe |
| PDF kopii zapasowej multisig | ✅ [Deskryptor do wydrukowania]({{< ref-fallback "library/pdf-export" >}}) | ✅ Deskryptor do wydrukowania |
| Udostępnianie współsygnatariuszom | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 Udostępniaj pliki PSBT osobno |
| Wyszukiwanie otwartych portfeli | ✅ [Wyszukiwanie otwartych portfeli]({{< ref-fallback "library/search" >}}) | ✅ [Wyszukiwanie otwartych portfeli](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| Analiza transakcji | ✅ Kontrola monet, [Przepływ środków]({{< ref-fallback "library/money-flow-diagram" >}}) i [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ Kontrola monet i Edytor transakcji |
| Wtyczki | ✅ [Wtyczki]({{< ref-fallback "plugins" >}}) | ❌ Tylko wbudowane funkcje |
| Prywatna synchronizacja | ✅ [Kompaktowe filtry]({{< ref-fallback "library/compact-block-filters" >}}); Brak zapytań Electrum | 🟡 Własny Bitcoin Core lub Electrum |
| Prywatna synchronizacja domyślnie | ✅ [Kompaktowe filtry]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [Serwer publiczny](https://sparrowwallet.com/docs/quick-start.html); Własny węzeł opcjonalny |
| Obsługa własnego węzła | 🟡 [Własny peer lub serwer]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core lub Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| Walidacja pełnego węzła | 🟡 Własny węzeł weryfikuje; filtry nie | ✅ Za pośrednictwem własnego węzła Bitcoin Core |
| Otwarte oprogramowanie | ✅ [Otwarte oprogramowanie](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Otwarte oprogramowanie |
| Podpisane wydania | ✅ [Podpisane wydania]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Podpisany manifest](https://sparrowwallet.com/download/) |
| Odtwarzalne kompilacje | 🟡 [Linux; Windows (podpis usunięty)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nie jest objęty | 🟡 [Pliki binarne](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); przed pakowaniem |
| Niezależna weryfikacja | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ Zobacz wszystkie porównania portfeli]({{< ref-fallback "library/wallet-comparisons" >}})
