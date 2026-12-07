---
title: "Bitcoin-Safe vs. Electrum"
description: "Vergleiche Bitcoin-Safe und Electrum hinsichtlich Wallet-Einrichtung, Sicherheit und unterstützter Funktionen."
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| Einrichtung mit Einzelsignatur | ✅ [Einrichtungsassistent]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Wallet-Assistent |
| Multisig-Einrichtung und Tests | ✅ [Empfangs- und Selbstsendetests]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [Manuelle Einrichtung](https://electrum.readthedocs.io/en/latest/multisig.html): eine Wallet pro Unterzeichner; öffentliche Schlüssel austauschen |
| Hardware und Multisig | ✅ [Hardware und Multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Hardware und Multisig |
| Schlüsselaufbewahrung | ✅ [Hardware-Signaturgerät]({{< ref-fallback "library/hardware-signer-only" >}}) im Mainnet erforderlich | 🟡 Hardware- oder Software-Schlüssel |
| Lightning-Zahlungen | ❌ Nur On-Chain | ✅ Lightning |
| Teilen mit Mitunterzeichnern | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Mitunterzeichner-Plugins |
| Label-Synchronisierung | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ LabelSync-Plugin |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ✅ [Plugins](https://plugins.electrum.org/) |
| Private Synchronisierung | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); keine Electrum-Abfragen | 🟡 Eigener Electrum-Server |
| Private Synchronisierung standardmäßig | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 Öffentlicher Server standardmäßig |
| Open Source | ✅ [Open Source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Open Source |
| Signierte Releases | ✅ [Signierte Releases]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Signiert](https://electrum.org/download.html) |
| Reproduzierbare Builds | 🟡 [Linux; Windows (Signatur entfernt)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nicht abgedeckt | ✅ [Release-Builds](https://electrum.org/download.html) |
| Unabhängige Überprüfung | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[Alle Wallet-Vergleiche ansehen]({{< ref-fallback "library/wallet-comparisons" >}})
