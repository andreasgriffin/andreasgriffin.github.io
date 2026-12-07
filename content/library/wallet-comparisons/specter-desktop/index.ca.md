---
title: "Bitcoin-Safe vs. Specter Desktop"
description: "Compareu Bitcoin-Safe i Specter Desktop pel que fa a la configuració de la cartera, la seguretat i les funcions compatibles."
draft: false
logo_url: "https://specter.solutions/assets/Specter_logo_1756046218246-Cuyd3_u2.png"
logo_name: "Specter Desktop"
---

# {{< page-title >}}

<div class="table-responsive">

| Funció | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Specter Desktop |
| --- | --- | --- |
| Configuració d'una sola signatura | ✅ [Auxiliar de configuració]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuració del dispositiu i de la cartera |
| Configuració i proves multisignatura | ✅ [Proves de recepció i d'enviament a un mateix]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Configuració de la cartera i de la còpia de seguretat; proves no verificades |
| Maquinari i multisignatura | ✅ [Maquinari i multisignatura]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Maquinari i multisignatura |
| PDF de còpia de seguretat multisignatura | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | ✅ Còpia de seguretat imprimible |
| Compartició amb cosignataris | ✅ [Sincronització i xat]({{< ref-fallback "plugins/sync-chat" >}}) | ❓ Xat no documentat |
| Connectors | ✅ [Connectors]({{< ref-fallback "plugins" >}}) | ✅ [Extensions](https://specter-desktop-docs.netlify.app/extensions/intro/) |
| Sincronització privada | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}); sense consultes Electrum | 🟡 Node propi o servidor Electrum |
| Sincronització privada per defecte | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Depèn del backend; Spectrum utilitza un servidor públic |
| Compatibilitat amb un node propi | 🟡 [Node o servidor propi]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core o Electrum](https://github.com/cryptoadvance/specter-desktop) |
| Validació amb node complet | 🟡 El node propi valida; els filtres no | ✅ Mitjançant el node propi de Bitcoin Core |
| Codi obert | ✅ [Codi obert](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Codi obert |
| Versions signades | ✅ [Versions signades]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ No verificat |
| Compilacions reproduïbles | 🟡 [Linux; Windows (signatura eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no està cobert | ❌ Algunes compilacions de Linux són diferents |
| Verificació independent | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/specter/) |
{ .table .table-striped .align-middle }

</div>

[Vegeu totes les comparacions de carteres]({{< ref-fallback "library/wallet-comparisons" >}})

