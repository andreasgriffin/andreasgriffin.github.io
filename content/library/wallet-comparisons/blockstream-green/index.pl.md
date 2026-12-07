---
title: "Bitcoin-Safe a Blockstream Green — porównanie"
description: "Porównaj Bitcoin-Safe i Blockstream Green pod względem konfiguracji portfela, bezpieczeństwa i obsługiwanych funkcji."
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| Funkcja | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} aplikacja Blockstream |
| --- | --- | --- |
| Konfiguracja z jednym podpisem | ✅ [Kreator konfiguracji]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Konfiguracja portfela i Jade |
| Konfiguracja multisig i testy | ✅ [Testy odbierania i wysyłania do siebie]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Konfiguracja 2FA](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account); testy niezweryfikowane |
| Przechowywanie kluczy | ✅ [sprzętowe urządzenie do podpisywania]({{< ref-fallback "library/hardware-signer-only" >}}) wymagane w sieci głównej | 🟡 klucze Jade lub programowe |
| Obsługa sprzętu | ✅ [Wielu producentów]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade; zależy od platformy |
| PDF kopii zapasowej multisig | ✅ [Deskryptor do wydruku]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Zależy od typu konta |
| Prywatna synchronizacja | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}); bez zapytań Electrum | 🟡 [Własny serwer Electrum](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) dla pojedynczego podpisu |
| Prywatna synchronizacja domyślnie | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ Wymagana konfiguracja |
| Wtyczki | ✅ [Wtyczki]({{< ref-fallback "plugins" >}}) | ❓ Nieudokumentowane |
| Otwarte oprogramowanie | ✅ [Otwarte oprogramowanie](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Otwarte oprogramowanie](https://github.com/Blockstream/green_qt) |
| Podpisane wydania | ✅ [Podpisane wydania]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Niezweryfikowane |
| Powtarzalne kompilacje | 🟡 [Linux; Windows (podpis usunięty)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nie jest objęty | ❌ Niektóre kompilacje Linuksa różnią się |
| Niezależna weryfikacja | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[Zobacz wszystkie porównania portfeli]({{< ref-fallback "library/wallet-comparisons" >}})
