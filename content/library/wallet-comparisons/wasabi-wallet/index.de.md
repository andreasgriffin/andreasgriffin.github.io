---
title: "Vergleich von Bitcoin-Safe und Wasabi Wallet"
description: "Vergleiche Bitcoin-Safe und Wasabi Wallet hinsichtlich Wallet-Einrichtung, Sicherheit und unterstützter Funktionen."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| Einzelsignatur-Einrichtung | ✅ [Einrichtungsassistent]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Wallet- und Hardware-Einrichtung |
| Multisignatur-Einrichtung und -Tests | ✅ [Tests zum Empfangen und Senden an sich selbst]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ Keine native Multisignatur |
| Schlüsselaufbewahrung | ✅ [Hardware-Signaturgerät]({{< ref-fallback "library/hardware-signer-only" >}}) ist auf dem Mainnet erforderlich | 🟡 Hardware oder Hot Keys für CoinJoin |
| Hardware-Unterstützung | ✅ [Mehrere Hersteller]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); nur USB |
| Multisignatur-Backup-PDF | ✅ [Druckbarer Deskriptor]({{< ref-fallback "library/pdf-export" >}}) | — Keine native Multisignatur |
| Private Synchronisierung | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); keine Electrum-Abfragen | ✅ [Kompaktfilter](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| Private Synchronisierung standardmäßig | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ Kompaktfilter |
| CoinJoin | ❌ Nicht enthalten | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin mit Hardwareschlüssel | — Kein CoinJoin | ❌ [Hot Keys erforderlich](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Nicht dokumentiert |
| Open Source | ✅ [Open Source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Open Source |
| Signierte Releases | ✅ [Signierte Releases]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Nicht verifiziert |
| Reproduzierbare Builds | 🟡 [Linux; Windows (Signatur entfernt); macOS nicht abgedeckt]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [Build-Anleitungen](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| Unabhängige Überprüfung | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): gemischte Ergebnisse |
{ .table .table-striped .align-middle }

</div>

[Alle Wallet-Vergleiche ansehen]({{< ref-fallback "library/wallet-comparisons" >}})
