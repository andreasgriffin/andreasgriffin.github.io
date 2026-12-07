---
title: "Vergleich von Bitcoin-Safe und Nunchuk"
description: "Vergleiche Bitcoin-Safe und Nunchuk hinsichtlich Wallet-Einrichtung, Sicherheit und unterstützter Funktionen."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| Einrichtung mit Einzelsignatur | ✅ [Einrichtungsassistent]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Wallet-Einrichtung |
| Multisig-Einrichtung und Tests | ✅ [Tests zum Empfangen und Senden an sich selbst]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Multisig-Einrichtung](https://resources.nunchuk.io/getting-started/multidevicemultisig/); Tests nicht verifiziert |
| Schlüsselaufbewahrung | ✅ [Hardware-Signer]({{< ref-fallback "library/hardware-signer-only" >}}) im Mainnet erforderlich | 🟡 Hardware- oder Software-Schlüssel |
| Hardware-Unterstützung | ✅ [Mehrere Hersteller]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Mehrere Methoden](https://nunchuk.io/learn/multi-vendor-multisig-guide); abhängig vom Gerät |
| Multisig-Backup-PDF | ✅ [Druckbarer Deskriptor]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [Konfiguration exportieren](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ Keine nativen Richtlinien | 🟡 [On-Chain-Vererbung](https://nunchuk.io/en/faq) |
| Zusammenarbeit von Mitunterzeichnern | ✅ [Synchronisierung und Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [In-App-Chat](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Private Synchronisierung | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); keine Electrum-Abfragen | 🟡 [Eigener Node über Electrum](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| Private Synchronisierung standardmäßig | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Nicht verifiziert |
| Unterstützte Multisig | ❌ Kein Assistenzdienst; [druckbare Übersicht]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Kostenpflichtige Assistenzpläne](https://nunchuk.io/en/faq); kostenlose selbstverwaltete Option |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Nicht dokumentiert |
| Open Source | ✅ [Open Source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open Source](https://github.com/nunchuk-io/nunchuk-desktop) |
| Signierte Releases | ✅ [Signierte Releases]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Signierte Prüfsummen](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Reproduzierbare Builds | 🟡 [Linux; Windows (Signatur entfernt)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nicht abgedeckt | 🟡 [Linux-Anleitungen](https://github.com/nunchuk-io/nunchuk-desktop) |
| Unabhängige Überprüfung | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): gemischte Ergebnisse |
{ .table .table-striped .align-middle }

</div>

[Alle Wallet-Vergleiche ansehen]({{< ref-fallback "library/wallet-comparisons" >}})
