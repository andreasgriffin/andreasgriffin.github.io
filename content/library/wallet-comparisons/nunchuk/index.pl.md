---
title: "Porównanie Bitcoin-Safe i Nunchuk"
description: "Porównaj Bitcoin-Safe i Nunchuk pod względem konfiguracji portfela, bezpieczeństwa i obsługiwanych funkcji."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| Funkcja | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| Konfiguracja z jednym podpisem | ✅ [Kreator konfiguracji]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Konfiguracja portfela |
| Konfiguracja multisig i testy | ✅ [Testy odbierania i wysyłania do siebie]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Konfiguracja multisig](https://resources.nunchuk.io/getting-started/multidevicemultisig/); testy niezweryfikowane |
| Przechowywanie kluczy | ✅ [Sprzętowy signer]({{< ref-fallback "library/hardware-signer-only" >}}) wymagany w sieci głównej | 🟡 Klucze sprzętowe lub programowe |
| Obsługa urządzeń sprzętowych | ✅ [Wielu producentów]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Wiele metod](https://nunchuk.io/learn/multi-vendor-multisig-guide); zależy od urządzenia |
| PDF kopii zapasowej multisig | ✅ [Drukowalny deskryptor]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [Eksport konfiguracji](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ Brak natywnych polityk | 🟡 [Dziedziczenie on-chain](https://nunchuk.io/en/faq) |
| Współpraca współpodpisujących | ✅ [Synchronizacja i czat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [Czat w aplikacji](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Prywatna synchronizacja | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}); brak zapytań Electrum | 🟡 [Własny węzeł przez Electrum](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| Domyślnie prywatna synchronizacja | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Niezweryfikowano |
| Wspomagany multisig | ❌ Brak usługi asystowanej; [drukowany przegląd]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Płatne plany asysty](https://nunchuk.io/en/faq); bezpłatna opcja samodzielnego zarządzania |
| Wtyczki | ✅ [Wtyczki]({{< ref-fallback "plugins" >}}) | ❓ Nieudokumentowane |
| Otwarte oprogramowanie | ✅ [Otwarte oprogramowanie](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Otwarte oprogramowanie](https://github.com/nunchuk-io/nunchuk-desktop) |
| Podpisane wydania | ✅ [Podpisane wydania]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Podpisane sumy kontrolne](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Powtarzalne kompilacje | 🟡 [Linux; Windows (podpis usunięty)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nieobjęty | 🟡 [Instrukcje dla systemu Linux](https://github.com/nunchuk-io/nunchuk-desktop) |
| Niezależna weryfikacja | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): niejednoznaczne wyniki |
{ .table .table-striped .align-middle }

</div>

[Zobacz wszystkie porównania portfeli]({{< ref-fallback "library/wallet-comparisons" >}})
