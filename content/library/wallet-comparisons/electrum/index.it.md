---
title: "Bitcoin-Safe vs Electrum"
description: "Confronta Bitcoin-Safe ed Electrum per configurazione del wallet, sicurezza e funzionalità supportate."
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| Funzionalità | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| Configurazione a firma singola | ✅ [Procedura guidata di configurazione]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Procedura guidata del wallet |
| Configurazione multisig e test | ✅ [Test di ricezione e invio a sé stessi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [Configurazione manuale](https://electrum.readthedocs.io/en/latest/multisig.html): un wallet per firmatario; scambiare le chiavi pubbliche |
| Hardware e multisig | ✅ [Hardware e multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Hardware e multisig |
| Archiviazione delle chiavi | ✅ [Dispositivo di firma hardware]({{< ref-fallback "library/hardware-signer-only" >}}) richiesto sulla mainnet | 🟡 Chiavi hardware o software |
| Pagamenti Lightning | ❌ Solo on-chain | ✅ Lightning |
| Condivisione tra cofirmatari | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Plugin per cofirmatari |
| Sincronizzazione delle etichette | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Plugin LabelSync |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ✅ [Plugin](https://plugins.electrum.org/) |
| Sincronizzazione privata | ✅ [Filtri compatti]({{< ref-fallback "library/compact-block-filters" >}}); nessuna query a Electrum | 🟡 Server Electrum personale |
| Sincronizzazione privata predefinita | ✅ [Filtri compatti]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 Server pubblico predefinito |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Open source |
| Release firmate | ✅ [Release firmate]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Firmato](https://electrum.org/download.html) |
| Build riproducibili | 🟡 [Linux; Windows (firma rimossa)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS non coperto | ✅ [Build di rilascio](https://electrum.org/download.html) |
| Verifica indipendente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[Vedi tutti i confronti tra wallet]({{< ref-fallback "library/wallet-comparisons" >}})
