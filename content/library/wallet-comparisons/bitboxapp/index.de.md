---
title: "Vergleich von Bitcoin-Safe und BitBoxApp"
description: "Vergleiche Bitcoin-Safe und BitBoxApp hinsichtlich Wallet-Einrichtung, Sicherheit und unterstützter Funktionen."
draft: false
logo_url: "https://bitbox.swiss/assets/favicons/favicon-196-be2bf1dec26f852b949102c2bac31743.png"
logo_name: "BitBox"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BitBoxApp |
| --- | --- | --- |
| Einzel-Signatur-Einrichtung | ✅ [Einrichtungsassistent]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Anleitung in der App |
| Multisig-Einrichtung und Tests | ✅ [Empfangs- und Selbstsendetests]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Drittanbieter-App erforderlich |
| Schlüsselspeicherung | ✅ [Hardware-Signer]({{< ref-fallback "library/hardware-signer-only" >}}) im Mainnet erforderlich | ✅ Schlüssel auf BitBox |
| Hardware-Unterstützung | ✅ [Mehrere Hersteller]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 BitBox-Geräte |
| Multisig-Backup-PDF | ✅ [Druckbarer Deskriptor]({{< ref-fallback "library/pdf-export" >}}) | — Drittanbieter-App erforderlich |
| Private Synchronisierung | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); keine Electrum-Abfragen | 🟡 [Eigener Electrum-Server](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing); andere Server entfernen |
| Private Synchronisierung standardmäßig | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [BitBox-Server](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing) |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Nicht dokumentiert |
| Open Source | ✅ [Open Source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open Source](https://bitbox.swiss/bitbox02/security-features/) |
| Signierte Releases | ✅ [Signierte Releases]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Nicht verifiziert |
| Reproduzierbare Builds | 🟡 [Linux; Windows (Signatur entfernt)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nicht abgedeckt | ❓ Nicht verifiziert |
| Unabhängige Verifizierung | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Nicht verifiziert |
{ .table .table-striped .align-middle }

</div>

[Alle Wallet-Vergleiche ansehen]({{< ref-fallback "library/wallet-comparisons" >}})
