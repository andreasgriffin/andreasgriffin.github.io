---
title: "Vergleich von Bitcoin-Safe und Sparrow Wallet"
description: "Vergleiche Bitcoin-Safe und Sparrow Wallet hinsichtlich Wallet-Einrichtung, Sicherheit und unterstützter Funktionen."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| Einzelsignatur-Einrichtung | ✅ [Einrichtungsassistent]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Wallet-Einrichtung](https://sparrowwallet.com/docs/quick-start.html) |
| Multisig-Einrichtung und -Tests | ✅ [Tests zum Empfangen und Senden an sich selbst]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Wallet-Einrichtung](https://sparrowwallet.com/features/); Tests nicht verifiziert |
| Hardware und Multisig | ✅ [Hardware und Multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Hardware und Multisig |
| Schlüsselspeicherung | ✅ [Hardware-Signer]({{< ref-fallback "library/hardware-signer-only" >}}) Im Mainnet ist ein Hardware-Signer erforderlich | 🟡 Hardware- oder Software-Schlüssel |
| Multisig-Backup-PDF | ✅ [Druckbarer Deskriptor]({{< ref-fallback "library/pdf-export" >}}) | ✅ Druckbarer Deskriptor |
| Austausch mit Mitunterzeichnern | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 PSBT-Dateien separat teilen |
| Offene Wallets durchsuchen | ✅ [Offene Wallets durchsuchen]({{< ref-fallback "library/search" >}}) | ✅ [Offene Wallets durchsuchen](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| Transaktionsanalyse | ✅ Coin Control, [Geldfluss]({{< ref-fallback "library/money-flow-diagram" >}}) und [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ Coin Control und Transaktionseditor |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❌ Nur integrierte Funktionen |
| Private Synchronisierung | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); Keine Electrum-Abfragen | 🟡 Eigenes Bitcoin Core oder Electrum |
| Private Synchronisierung standardmäßig | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [Öffentlicher Server](https://sparrowwallet.com/docs/quick-start.html); Eigener Node optional |
| Unterstützung eigener Nodes | 🟡 [Eigener Peer oder Server]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core oder Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| Validierung durch Full Node | 🟡 Der eigene Node validiert; Filter nicht | ✅ Über eigenen Bitcoin-Core-Node |
| Open Source | ✅ [Open Source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Open Source |
| Signierte Releases | ✅ [Signierte Releases]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Signiertes Manifest](https://sparrowwallet.com/download/) |
| Reproduzierbare Builds | 🟡 [Linux; Windows (Signatur entfernt)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nicht abgedeckt | 🟡 [Binärdateien](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); vor der Paketierung |
| Unabhängige Überprüfung | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ Alle Wallet-Vergleiche ansehen]({{< ref-fallback "library/wallet-comparisons" >}})
