---
title: "Bitcoin-Safe und Ledger Wallet im Vergleich"
description: "Vergleiche Bitcoin-Safe und Ledger Wallet hinsichtlich Wallet-Einrichtung, Sicherheit und unterstützter Funktionen."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| Einrichtung mit einer Signatur | ✅ [Einrichtungsassistent]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Geräte- und Kontoeinrichtung |
| Multisig-Einrichtung und Tests | ✅ [Tests zum Empfangen und Senden an sich selbst]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Drittanbieter-App erforderlich |
| Schlüsselaufbewahrung | ✅ [Hardware-Signaturgerät]({{< ref-fallback "library/hardware-signer-only" >}}) im Mainnet erforderlich | ✅ Schlüssel auf Ledger |
| Hardware-Unterstützung | ✅ [Mehrere Hersteller]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Ledger-Geräte |
| Multisig-Backup-PDF | ✅ [Druckbarer Deskriptor]({{< ref-fallback "library/pdf-export" >}}) | — Drittanbieter-App erforderlich |
| Private Synchronisierung | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); Keine Electrum-Abfragen | ❌ [Ledger-Explorer](https://support.ledger.com/article/360012207759-zd); [Eigener Node nicht unterstützt](https://support.ledger.com/article/360017551659-zd) |
| Private Synchronisierung standardmäßig | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Ledger-Explorer](https://support.ledger.com/article/360012207759-zd) |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Nicht dokumentiert |
| Open Source | ✅ [Open Source](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [Quellcode verfügbar](https://github.com/LedgerHQ/ledger-live); Lizenz nicht geprüft |
| Signierte Releases | ✅ [Signierte Releases]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Nicht verifiziert |
| Reproduzierbare Builds | 🟡 [Linux; Windows (Signatur entfernt)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nicht abgedeckt | ❓ Nicht verifiziert |
| Unabhängige Überprüfung | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Nicht verifiziert |
{ .table .table-striped .align-middle }

</div>

[Alle Wallet-Vergleiche ansehen]({{< ref-fallback "library/wallet-comparisons" >}})
