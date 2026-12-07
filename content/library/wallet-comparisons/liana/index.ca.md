---
title: "Bitcoin-Safe vs Liana"
description: "Compareu Bitcoin-Safe i Liana pel que fa a la configuració de la cartera, la seguretat i les funcions compatibles."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| Funció | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| Configuració d'una sola signatura | ✅ [Assistent de configuració]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuració de la cartera |
| Configuració multisignatura i proves | ✅ [Proves de recepció i d'enviament a un mateix]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Configuració de polítiques; proves no verificades |
| Emmagatzematge de claus | ✅ [Dispositiu de signatura de maquinari]({{< ref-fallback "library/hardware-signer-only" >}}) obligatori a la xarxa principal | 🟡 Claus de maquinari o de programari |
| Compatibilitat amb maquinari | ✅ [Diversos fabricants]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Dispositius compatibles amb Miniscript |
| PDF de còpia de seguretat multisignatura | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Fitxer de descriptor xifrat |
| Miniscript | ❌ Sense polítiques natives | ✅ [Polítiques de despesa](https://lianawallet.com/) |
| Recuperació amb bloqueig temporal | ❌ Només una visió general de l'herència | ✅ Vies de recuperació |
| Sincronització privada | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}); sense consultes d'Electrum | 🟡 Node propi; altres backends opcionals |
| Sincronització privada per defecte | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ No verificat |
| Connectors | ✅ [Connectors]({{< ref-fallback "plugins" >}}) | ❓ No documentat |
| Codi obert | ✅ [Codi obert](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Codi obert](https://github.com/wizardsardine/liana) |
| Versions signades | ✅ [Versions signades]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Sumes de verificació signades](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Construccions reproduïbles | 🟡 [Linux; Windows (signatura eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no inclòs | 🟡 [Construccions per a Linux](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Windows i macOS sense signar |
| Verificació independent | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[Mostra totes les comparacions de carteres]({{< ref-fallback "library/wallet-comparisons" >}})
