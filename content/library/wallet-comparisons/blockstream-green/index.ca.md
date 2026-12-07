---
title: "Bitcoin-Safe vs. Blockstream Green"
description: "Compareu Bitcoin-Safe i Blockstream Green pel que fa a la configuració de la cartera, la seguretat i les funcions compatibles."
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| Funció | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} aplicació Blockstream |
| --- | --- | --- |
| Configuració d'una sola signatura | ✅ [Auxiliar de configuració]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuració de la cartera i Jade |
| Configuració multifirma i proves | ✅ [Proves de recepció i d'enviament a un mateix]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuració de 2FA](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account); proves no verificades |
| Emmagatzematge de claus | ✅ [dispositiu de signatura de maquinari]({{< ref-fallback "library/hardware-signer-only" >}}) obligatori a la xarxa principal | 🟡 claus Jade o de programari |
| Compatibilitat amb maquinari | ✅ [Diversos fabricants]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade; varia segons la plataforma |
| PDF de còpia de seguretat multifirma | ✅ [descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Depèn del tipus de compte |
| Sincronització privada | ✅ [filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}); sense consultes Electrum | 🟡 [servidor Electrum propi](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) per a signatures individuals |
| Sincronització privada per defecte | ✅ [filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ Cal configuració |
| Connectors | ✅ [Connectors]({{< ref-fallback "plugins" >}}) | ❓ No documentat |
| Codi obert | ✅ [Codi obert](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Codi obert](https://github.com/Blockstream/green_qt) |
| Llançaments signats | ✅ [Llançaments signats]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ No verificat |
| Construccions reproduïbles | 🟡 [Linux; Windows (signatura eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no està cobert | ❌ Algunes compilacions de Linux són diferents |
| Verificació independent | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[Consulta totes les comparacions de carteres]({{< ref-fallback "library/wallet-comparisons" >}})
