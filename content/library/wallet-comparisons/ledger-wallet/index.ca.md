---
title: "Comparació entre Bitcoin-Safe i Ledger Wallet"
description: "Compareu Bitcoin-Safe i Ledger Wallet pel que fa a la configuració de la cartera, la seguretat i les funcions compatibles."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| Funció | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| Configuració d'una sola signatura | ✅ [Assistent de configuració]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuració del dispositiu i del compte |
| Configuració i proves multisig | ✅ [Proves de recepció i d'enviament a un mateix]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Cal una aplicació de tercers |
| Emmagatzematge de claus | ✅ [Dispositiu de signatura de maquinari]({{< ref-fallback "library/hardware-signer-only" >}}) obligatori a la xarxa principal | ✅ Claus a Ledger |
| Compatibilitat amb maquinari | ✅ [Diversos fabricants]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Dispositius Ledger |
| PDF de còpia de seguretat multisig | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | — Cal una aplicació de tercers |
| Sincronització privada | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}); Sense consultes Electrum | ❌ [Exploradors de Ledger](https://support.ledger.com/article/360012207759-zd); [Node propi no compatible](https://support.ledger.com/article/360017551659-zd) |
| Sincronització privada per defecte | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Exploradors de Ledger](https://support.ledger.com/article/360012207759-zd) |
| Connectors | ✅ [Connectors]({{< ref-fallback "plugins" >}}) | ❓ No documentat |
| Codi obert | ✅ [Codi obert](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [Codi font disponible](https://github.com/LedgerHQ/ledger-live); Llicència no verificada |
| Versions signades | ✅ [Versions signades]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ No verificat |
| Construccions reproduïbles | 🟡 [Linux; Windows (signatura eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no inclòs | ❓ No verificat |
| Verificació independent | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ No verificat |
{ .table .table-striped .align-middle }

</div>

[Mostra totes les comparacions de carteres]({{< ref-fallback "library/wallet-comparisons" >}})
