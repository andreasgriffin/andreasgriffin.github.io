---
title: "Comparació entre Bitcoin-Safe i BitBoxApp"
description: "Compareu Bitcoin-Safe i BitBoxApp pel que fa a la configuració de la cartera, la seguretat i les funcions compatibles."
draft: false
logo_url: "https://bitbox.swiss/assets/favicons/favicon-196-be2bf1dec26f852b949102c2bac31743.png"
logo_name: "BitBox"
---

# {{< page-title >}}

<div class="table-responsive">

| Funció | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BitBoxApp |
| --- | --- | --- |
| Configuració d'una sola signatura | ✅ [Auxiliar de configuració]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Guia dins de l'aplicació |
| Configuració i proves multisignatura | ✅ [Proves de recepció i d'enviament a un mateix]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Cal una aplicació de tercers |
| Emmagatzematge de claus | ✅ [Signador de maquinari]({{< ref-fallback "library/hardware-signer-only" >}}) necessari a la xarxa principal | ✅ Claus a BitBox |
| Compatibilitat amb maquinari | ✅ [Diversos fabricants]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Dispositius BitBox |
| PDF de còpia de seguretat multisignatura | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | — Cal una aplicació de tercers |
| Sincronització privada | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}); sense consultes d'Electrum | 🟡 [Servidor Electrum propi](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing); elimineu els altres servidors |
| Sincronització privada per defecte | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Servidors de BitBox](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing) |
| Connectors | ✅ [Connectors]({{< ref-fallback "plugins" >}}) | ❓ No documentat |
| Codi obert | ✅ [Codi obert](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Codi obert](https://bitbox.swiss/bitbox02/security-features/) |
| Versions signades | ✅ [Versions signades]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ No verificat |
| Compilacions reproduïbles | 🟡 [Linux; Windows (signatura eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no inclòs | ❓ No verificat |
| Verificació independent | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ No verificat |
{ .table .table-striped .align-middle }

</div>

[Vegeu totes les comparacions de carteres]({{< ref-fallback "library/wallet-comparisons" >}})
