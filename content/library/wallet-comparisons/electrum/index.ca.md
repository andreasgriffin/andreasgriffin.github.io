---
title: "Bitcoin-Safe vs. Electrum"
description: "Compareu Bitcoin-Safe i Electrum pel que fa a la configuració de la cartera, la seguretat i les funcions admeses."
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| Funció | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| Configuració d'una sola signatura | ✅ [Assistent de configuració]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Assistent de cartera |
| Configuració multifirma i proves | ✅ [Proves de recepció i d'enviament a un mateix]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [Configuració manual](https://electrum.readthedocs.io/en/latest/multisig.html): una cartera per signant; intercanvieu les claus públiques |
| Maquinari i multifirma | ✅ [Maquinari i multifirma]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Maquinari i multifirma |
| Emmagatzematge de claus | ✅ [Dispositiu de signatura de maquinari]({{< ref-fallback "library/hardware-signer-only" >}}) obligatori a la xarxa principal | 🟡 Claus de maquinari o de programari |
| Pagaments Lightning | ❌ Només en cadena | ✅ Lightning |
| Compartició entre cosignataris | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Connectors per a cosignataris |
| Sincronització d'etiquetes | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Connector LabelSync |
| Connectors | ✅ [Connectors]({{< ref-fallback "plugins" >}}) | ✅ [Connectors](https://plugins.electrum.org/) |
| Sincronització privada | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}); sense consultes a Electrum | 🟡 Servidor Electrum propi |
| Sincronització privada per defecte | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 Servidor públic per defecte |
| Codi obert | ✅ [Codi obert](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Codi obert |
| Versions signades | ✅ [Versions signades]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Signat](https://electrum.org/download.html) |
| Compilacions reproduïbles | 🟡 [Linux; Windows (signatura eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no està cobert | ✅ [Compilacions de llançament](https://electrum.org/download.html) |
| Verificació independent | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[Consulta totes les comparacions de carteres]({{< ref-fallback "library/wallet-comparisons" >}})
