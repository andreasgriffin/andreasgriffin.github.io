---
title: "Comparació de Bitcoin-Safe i Nunchuk"
description: "Compareu Bitcoin-Safe i Nunchuk pel que fa a la configuració de la cartera, la seguretat i les funcions compatibles."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| Funció | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| Configuració d'una sola signatura | ✅ [Assistent de configuració]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuració de la cartera |
| Configuració multisignatura i proves | ✅ [Proves de recepció i d'enviament a un mateix]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuració multisignatura](https://resources.nunchuk.io/getting-started/multidevicemultisig/); proves no verificades |
| Emmagatzematge de claus | ✅ [Signador de maquinari]({{< ref-fallback "library/hardware-signer-only" >}}) necessari a la xarxa principal | 🟡 Claus de maquinari o de programari |
| Compatibilitat amb maquinari | ✅ [Diversos fabricants]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Diversos mètodes](https://nunchuk.io/learn/multi-vendor-multisig-guide); varia segons el dispositiu |
| PDF de còpia de seguretat multisignatura | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [Exportació de la configuració](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ Sense polítiques natives | 🟡 [Herència en cadena](https://nunchuk.io/en/faq) |
| Col·laboració entre cosignataris | ✅ [Sincronització i xat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [Xat integrat](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Sincronització privada | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}); sense consultes d'Electrum | 🟡 [Node propi mitjançant Electrum](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| Sincronització privada per defecte | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ No verificat |
| Multisignatura assistida | ❌ No hi ha servei d'assistència; [resum imprimible]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Plans d'assistència de pagament](https://nunchuk.io/en/faq); opció gratuïta autogestionada |
| Connectors | ✅ [Connectors]({{< ref-fallback "plugins" >}}) | ❓ No documentat |
| Codi obert | ✅ [Codi obert](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Codi obert](https://github.com/nunchuk-io/nunchuk-desktop) |
| Versions signades | ✅ [Versions signades]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Sumes de verificació signades](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Compilacions reproduïbles | 🟡 [Linux; Windows (signatura eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no està cobert | 🟡 [Instruccions per a Linux](https://github.com/nunchuk-io/nunchuk-desktop) |
| Verificació independent | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): resultats diversos |
{ .table .table-striped .align-middle }

</div>

[Mostra totes les comparacions de carteres]({{< ref-fallback "library/wallet-comparisons" >}})
