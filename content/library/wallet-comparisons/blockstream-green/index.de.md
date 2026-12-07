---
title: "Bitcoin-Safe vs. Blockstream Green"
description: "Vergleiche Bitcoin-Safe und Blockstream Green hinsichtlich Wallet-Einrichtung, Sicherheit und unterstützter Funktionen."
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Blockstream-App |
| --- | --- | --- |
| Einrichtung mit Einzelsignatur | ✅ [Einrichtungsassistent]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Einrichtung des Wallets und von Jade |
| Multisig-Einrichtung und Tests | ✅ [Tests zum Empfangen und Senden an sich selbst]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [2FA-Einrichtung](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account); Tests nicht verifiziert |
| Schlüsselaufbewahrung | ✅ [Hardware-Signer]({{< ref-fallback "library/hardware-signer-only" >}}) im Mainnet erforderlich | 🟡 Jade- oder Softwareschlüssel |
| Hardware-Unterstützung | ✅ [Mehrere Hersteller]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade; je nach Plattform unterschiedlich |
| Multisig-Backup-PDF | ✅ [Druckbarer Deskriptor]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Abhängig vom Kontotyp |
| Private Synchronisierung | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); keine Electrum-Abfragen | 🟡 [eigener Electrum-Server](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) für Einzelsignaturen |
| Private Synchronisierung standardmäßig aktiviert | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ Konfiguration erforderlich |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Nicht dokumentiert |
| Open Source | ✅ [Open Source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open Source](https://github.com/Blockstream/green_qt) |
| Signierte Releases | ✅ [Signierte Releases]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Nicht verifiziert |
| Reproduzierbare Builds | 🟡 [Linux; Windows (Signatur entfernt)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nicht abgedeckt | ❌ Einige Linux-Builds unterscheiden sich |
| Unabhängige Überprüfung | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[Alle Wallet-Vergleiche ansehen]({{< ref-fallback "library/wallet-comparisons" >}})
