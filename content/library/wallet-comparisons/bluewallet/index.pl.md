---
title: "Bitcoin-Safe vs BlueWallet"
description: "Porównaj Bitcoin-Safe i BlueWallet pod względem konfiguracji portfela, bezpieczeństwa i obsługiwanych funkcji."
draft: false
logo_url: "https://bluewallet.io/uploads/favicon.png"
logo_name: "BlueWallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Funkcja | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BlueWallet |
| --- | --- | --- |
| Konfiguracja z jednym podpisem | ✅ [Kreator konfiguracji]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Konfiguracja portfela |
| Konfiguracja multisig i testy | ✅ [Testy odbierania i wysyłania do siebie]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Konfiguracja Vault](https://bluewallet.io/docs/multisig-wallet/); testy niezweryfikowane |
| Przechowywanie kluczy | ✅ [Sprzętowe urządzenie podpisujące]({{< ref-fallback "library/hardware-signer-only" >}}) wymagane w sieci głównej | 🟡 Klucze programowe lub sprzętowe |
| Obsługa sprzętu | ✅ [Wielu producentów]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Podpisy PSBT](https://bluewallet.io/docs/multisig-wallet/) |
| PDF kopii zapasowej multisig | ✅ [Deskryptor do wydruku]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Kopie zapasowe Vault i watch-only |
| Prywatna synchronizacja | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}); brak zapytań Electrum | 🟡 [Własny serwer Electrum](https://bluewallet.io/desktop-bitcoin-wallet/) |
| Prywatna synchronizacja domyślnie | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Niezweryfikowano |
| Wtyczki | ✅ [Wtyczki]({{< ref-fallback "plugins" >}}) | ❓ Nieudokumentowane |
| Otwarte oprogramowanie | ✅ [Otwarte oprogramowanie](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Otwarte oprogramowanie](https://github.com/BlueWallet/BlueWallet) |
| Podpisane wydania | ✅ [Podpisane wydania]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Niezweryfikowano |
| Powtarzalne kompilacje | 🟡 [Linux; Windows (podpis usunięty)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nieobjęty | 🟡 Android: zależy od źródła |
| Niezależna weryfikacja | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/mobile/io.bluewallet.bluewallet/): Niejednoznaczne wyniki |
{ .table .table-striped .align-middle }

</div>

[Zobacz wszystkie porównania portfeli]({{< ref-fallback "library/wallet-comparisons" >}})

