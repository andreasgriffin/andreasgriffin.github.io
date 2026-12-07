---
title: "Bitcoin-Safe a Electrum — porównanie"
description: "Porównaj Bitcoin-Safe i Electrum pod względem konfiguracji portfela, bezpieczeństwa i obsługiwanych funkcji."
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| Funkcja | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| Konfiguracja z jednym podpisem | ✅ [Kreator konfiguracji]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Kreator portfela |
| Konfiguracja multisig i testy | ✅ [Testy odbierania i wysyłania do siebie]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [Konfiguracja ręczna](https://electrum.readthedocs.io/en/latest/multisig.html): jeden portfel na sygnatariusza; wymień klucze publiczne |
| Sprzęt i multisig | ✅ [Sprzęt i multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Sprzęt i multisig |
| Przechowywanie kluczy | ✅ [Sprzętowy moduł podpisujący]({{< ref-fallback "library/hardware-signer-only" >}}) wymagany w sieci głównej | 🟡 Klucze sprzętowe lub programowe |
| Płatności Lightning | ❌ Tylko transakcje on-chain | ✅ Lightning |
| Udostępnianie między współpodpisującymi | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Wtyczki dla współpodpisujących |
| Synchronizacja etykiet | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Wtyczka LabelSync |
| Wtyczki | ✅ [Wtyczki]({{< ref-fallback "plugins" >}}) | ✅ [Wtyczki](https://plugins.electrum.org/) |
| Prywatna synchronizacja | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}); brak zapytań do Electrum | 🟡 Własny serwer Electrum |
| Prywatna synchronizacja domyślnie | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 Domyślnie serwer publiczny |
| Otwarte oprogramowanie | ✅ [Otwarte oprogramowanie](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Otwarte oprogramowanie |
| Podpisane wydania | ✅ [Podpisane wydania]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Podpisane](https://electrum.org/download.html) |
| Powtarzalne kompilacje | 🟡 [Linux; Windows (podpis usunięty)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nieobjęty | ✅ [Kompilacje wydania](https://electrum.org/download.html) |
| Niezależna weryfikacja | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[Zobacz wszystkie porównania portfeli]({{< ref-fallback "library/wallet-comparisons" >}})
