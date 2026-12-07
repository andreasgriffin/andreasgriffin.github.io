---
title: "Comparació entre Bitcoin-Safe i Sparrow Wallet"
description: "Compareu Bitcoin-Safe i Sparrow Wallet pel que fa a la configuració de la cartera, la seguretat i les funcions admeses."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Funció | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| Configuració d'una sola signatura | ✅ [Auxiliar de configuració]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Configuració de la cartera](https://sparrowwallet.com/docs/quick-start.html) |
| Configuració i proves multisig | ✅ [Proves de recepció i d'enviament a un mateix]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuració de la cartera](https://sparrowwallet.com/features/); proves no verificades |
| Maquinari i multisig | ✅ [Maquinari i multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Maquinari i multisig |
| Emmagatzematge de claus | ✅ [Signador de maquinari]({{< ref-fallback "library/hardware-signer-only" >}}) cal un signador de maquinari a la xarxa principal | 🟡 Claus de maquinari o de programari |
| PDF de còpia de seguretat multisig | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | ✅ Descriptor imprimible |
| Compartició entre co-signataris | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 Compartiu els fitxers PSBT per separat |
| Cerca de carteres obertes | ✅ [Cerca de carteres obertes]({{< ref-fallback "library/search" >}}) | ✅ [Cerca de carteres obertes](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| Anàlisi de transaccions | ✅ Control de monedes, [Flux de diners]({{< ref-fallback "library/money-flow-diagram" >}}) i [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ Control de monedes i Editor de transaccions |
| Connectors | ✅ [Connectors]({{< ref-fallback "plugins" >}}) | ❌ Només funcions integrades |
| Sincronització privada | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}); Sense consultes d'Electrum | 🟡 Bitcoin Core o Electrum propis |
| Sincronització privada per defecte | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [Servidor públic](https://sparrowwallet.com/docs/quick-start.html); Node propi opcional |
| Compatibilitat amb node propi | 🟡 [Peer o servidor propi]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core o Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| Validació amb node complet | 🟡 El node propi valida; els filtres no | ✅ Mitjançant el node Bitcoin Core propi |
| Codi obert | ✅ [Codi obert](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Codi obert |
| Versions signades | ✅ [Versions signades]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Manifest signat](https://sparrowwallet.com/download/) |
| Construccions reproduïbles | 🟡 [Linux; Windows (signatura eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no inclòs | 🟡 [Binaris](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); abans de l'empaquetatge |
| Verificació independent | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ Vegeu totes les comparacions de carteres]({{< ref-fallback "library/wallet-comparisons" >}})
