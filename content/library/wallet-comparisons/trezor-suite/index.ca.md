---
title: "Comparació entre Bitcoin-Safe i Trezor Suite"
description: "Compareu Bitcoin-Safe i Trezor Suite pel que fa a la configuració de la cartera, la seguretat i les funcions compatibles."
draft: false
logo_url: "https://trezor.io/favicon/android-chrome-512x512.png"
logo_name: "Trezor"
---

# {{< page-title >}}

<div class="table-responsive">

| Funció | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Trezor Suite |
| --- | --- | --- |
| Configuració d'una sola signatura | ✅ [Assistent de configuració]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuració del dispositiu i del compte |
| Configuració i proves multisignatura | ✅ [Proves de recepció i d'enviament a un mateix]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Cal una aplicació de tercers |
| Emmagatzematge de claus | ✅ [Dispositiu de signatura de maquinari]({{< ref-fallback "library/hardware-signer-only" >}}) obligatori a la xarxa principal | ✅ Claus a Trezor |
| Compatibilitat amb maquinari | ✅ [Diversos fabricants]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Dispositius Trezor |
| PDF de còpia de seguretat multisignatura | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | — Cal una aplicació de tercers |
| Sincronització privada | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}); sense consultes d'Electrum | 🟡 [El vostre Electrum o Blockbook](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) |
| Sincronització privada per defecte | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Servidors de Trezor](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) |
| Connectors | ✅ [Connectors]({{< ref-fallback "plugins" >}}) | ❓ No documentat |
| Codi obert | ✅ [Codi obert](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Codi font disponible](https://github.com/trezor/trezor-suite) |
| Versions signades | ✅ [Versions signades]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ No verificat |
| Compilacions reproduïbles | 🟡 [Linux; Windows (signatura eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no està cobert | ❓ No verificat |
| Verificació independent | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ No verificat |
{ .table .table-striped .align-middle }

</div>

[Vegeu totes les comparacions de carteres]({{< ref-fallback "library/wallet-comparisons" >}})
