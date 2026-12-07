---
title: "Confronto tra Bitcoin-Safe e Nunchuk"
description: "Confronta Bitcoin-Safe e Nunchuk in termini di configurazione del wallet, sicurezza e funzionalità supportate."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| Funzionalità | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| Configurazione a firma singola | ✅ [Procedura guidata di configurazione]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configurazione del wallet |
| Configurazione multisig e test | ✅ [Test di ricezione e invio a sé stessi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configurazione multisig](https://resources.nunchuk.io/getting-started/multidevicemultisig/); test non verificati |
| Archiviazione delle chiavi | ✅ [Dispositivo di firma hardware]({{< ref-fallback "library/hardware-signer-only" >}}) richiesto sulla mainnet | 🟡 Chiavi hardware o software |
| Supporto hardware | ✅ [Diversi produttori]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Diversi metodi](https://nunchuk.io/learn/multi-vendor-multisig-guide); varia in base al dispositivo |
| PDF di backup multisig | ✅ [Descrittore stampabile]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [Esportazione della configurazione](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ Nessuna policy nativa | 🟡 [Eredità on-chain](https://nunchuk.io/en/faq) |
| Collaborazione tra cofirmatari | ✅ [Sincronizzazione e chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [Chat nell'app](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Sincronizzazione privata | ✅ [Filtri compatti]({{< ref-fallback "library/compact-block-filters" >}}); nessuna query Electrum | 🟡 [Nodo proprio tramite Electrum](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| Sincronizzazione privata per impostazione predefinita | ✅ [Filtri compatti]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Non verificato |
| Multisig assistita | ❌ Nessun servizio assistito; [panoramica stampabile]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Piani di assistenza a pagamento](https://nunchuk.io/en/faq); opzione gratuita autogestita |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ❓ Non documentato |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open source](https://github.com/nunchuk-io/nunchuk-desktop) |
| Release firmate | ✅ [Release firmate]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Checksum firmati](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Build riproducibili | 🟡 [Linux; Windows (firma rimossa)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS non coperto | 🟡 [Istruzioni per Linux](https://github.com/nunchuk-io/nunchuk-desktop) |
| Verifica indipendente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): risultati contrastanti |
{ .table .table-striped .align-middle }

</div>

[Vedi tutti i confronti tra wallet]({{< ref-fallback "library/wallet-comparisons" >}})
