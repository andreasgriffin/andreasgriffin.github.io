---
title: "Bitcoin-Safe vs Liana"
description: "Vergleichen Sie Bitcoin-Safe und Liana hinsichtlich Wallet-Einrichtung, Sicherheit und unterstützter Funktionen."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| Einzelsignatur-Einrichtung | ✅ [Einrichtungsassistent]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Wallet-Einrichtung |
| Multisig-Einrichtung und Tests | ✅ [Tests zum Empfangen und Senden an sich selbst]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Richtlinieneinrichtung; Tests nicht verifiziert |
| Schlüsselspeicherung | ✅ [Hardware-Signaturgerät]({{< ref-fallback "library/hardware-signer-only" >}}) im Mainnet erforderlich | 🟡 Hardware- oder Softwareschlüssel |
| Hardware-Unterstützung | ✅ [Mehrere Hersteller]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Miniscript-kompatible Geräte |
| Multisig-Backup-PDF | ✅ [Druckbarer Descriptor]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Verschlüsselte Descriptor-Datei |
| Miniscript | ❌ Keine nativen Richtlinien | ✅ [Ausgaberichtlinien](https://lianawallet.com/) |
| Zeitgesperrte Wiederherstellung | ❌ Nur Überblick zur Vererbung | ✅ Wiederherstellungspfade |
| Private Synchronisierung | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); keine Electrum-Abfragen | 🟡 Eigener Node; andere Backends optional |
| Private Synchronisierung standardmäßig | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Nicht verifiziert |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Nicht dokumentiert |
| Open Source | ✅ [Open Source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open Source](https://github.com/wizardsardine/liana) |
| Signierte Releases | ✅ [Signierte Releases]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Signierte Prüfsummen](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Reproduzierbare Builds | 🟡 [Linux; Windows (Signatur entfernt)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nicht abgedeckt | 🟡 [Linux-Builds](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Nicht signierte Windows- und macOS-Versionen |
| Unabhängige Verifizierung | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[Alle Wallet-Vergleiche anzeigen]({{< ref-fallback "library/wallet-comparisons" >}})
