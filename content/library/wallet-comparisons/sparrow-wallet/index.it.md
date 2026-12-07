---
title: "Confronto tra Bitcoin-Safe e Sparrow Wallet"
description: "Confronta Bitcoin-Safe e Sparrow Wallet per configurazione del portafoglio, sicurezza e funzionalità supportate."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Funzionalità | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| Configurazione a firma singola | ✅ [Procedura guidata di configurazione]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Configurazione del portafoglio](https://sparrowwallet.com/docs/quick-start.html) |
| Configurazione e test multisig | ✅ [Test di ricezione e invio a sé stessi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configurazione del portafoglio](https://sparrowwallet.com/features/); test non verificati |
| Hardware e multisig | ✅ [Hardware e multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Hardware e multisig |
| Archiviazione delle chiavi | ✅ [Firmatario hardware]({{< ref-fallback "library/hardware-signer-only" >}}) è richiesto un firmatario hardware sulla mainnet | 🟡 Chiavi hardware o software |
| PDF di backup multisig | ✅ [Descrittore stampabile]({{< ref-fallback "library/pdf-export" >}}) | ✅ Descrittore stampabile |
| Condivisione tra co-firmatari | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 Condividi i file PSBT separatamente |
| Cerca tra i portafogli aperti | ✅ [Cerca tra i portafogli aperti]({{< ref-fallback "library/search" >}}) | ✅ [Cerca tra i portafogli aperti](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| Analisi delle transazioni | ✅ Controllo delle monete, [Flusso di denaro]({{< ref-fallback "library/money-flow-diagram" >}}) e [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ Controllo delle monete e Editor delle transazioni |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ❌ Solo funzionalità integrate |
| Sincronizzazione privata | ✅ [Filtri compatti]({{< ref-fallback "library/compact-block-filters" >}}); Nessuna richiesta a Electrum | 🟡 Bitcoin Core o Electrum propri |
| Sincronizzazione privata per impostazione predefinita | ✅ [Filtri compatti]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [Server pubblico](https://sparrowwallet.com/docs/quick-start.html); Nodo proprio facoltativo |
| Supporto per nodo proprio | 🟡 [Peer o server proprio]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core o Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| Convalida tramite nodo completo | 🟡 Il nodo proprio convalida; i filtri no | ✅ Tramite il proprio nodo Bitcoin Core |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Open source |
| Release firmate | ✅ [Release firmate]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Manifesto firmato](https://sparrowwallet.com/download/) |
| Build riproducibili | 🟡 [Linux; Windows (firma rimossa)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS non incluso | 🟡 [Binari](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); prima del confezionamento |
| Verifica indipendente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ Vedi tutti i confronti tra portafogli]({{< ref-fallback "library/wallet-comparisons" >}})
