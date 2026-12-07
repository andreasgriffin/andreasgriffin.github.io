---
title: "Comparació entre Bitcoin-Safe i Wasabi Wallet"
description: "Compareu Bitcoin-Safe i Wasabi Wallet pel que fa a la configuració de la cartera, la seguretat i les funcions admeses."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Funció | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| Configuració d'una sola signatura | ✅ [Assistent de configuració]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuració de la cartera i del maquinari |
| Configuració i proves multisignatura | ✅ [Proves de recepció i d'enviament a un mateix]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ Sense multisignatura nativa |
| Emmagatzematge de claus | ✅ [Dispositiu de signatura de maquinari]({{< ref-fallback "library/hardware-signer-only" >}}) és necessari a la xarxa principal | 🟡 Maquinari o claus en calent per a CoinJoin |
| Compatibilitat amb maquinari | ✅ [Diversos fabricants]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); només USB |
| PDF de còpia de seguretat multisignatura | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | — Sense multisignatura nativa |
| Sincronització privada | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}); sense consultes d'Electrum | ✅ [Filtres compactes](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| Sincronització privada per defecte | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ Filtres compactes |
| CoinJoin | ❌ No inclòs | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin amb clau de maquinari | — Sense CoinJoin | ❌ [Calen claus en calent](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Connectors | ✅ [Connectors]({{< ref-fallback "plugins" >}}) | ❓ No documentat |
| Codi obert | ✅ [Codi obert](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Codi obert |
| Versions signades | ✅ [Versions signades]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ No verificat |
| Compilacions reproduïbles | 🟡 [Linux; Windows (signatura eliminada); macOS no cobert]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [Instruccions de compilació](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| Verificació independent | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): resultats diversos |
{ .table .table-striped .align-middle }

</div>

[Mostra totes les comparacions de carteres]({{< ref-fallback "library/wallet-comparisons" >}})
