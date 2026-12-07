---
title: "Comparaison de Bitcoin-Safe et Sparrow Wallet"
description: "Comparez Bitcoin-Safe et Sparrow Wallet en matière de configuration du portefeuille, de sécurité et de fonctionnalités prises en charge."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Fonctionnalité | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| Configuration à signature unique | ✅ [Assistant de configuration]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Configuration du portefeuille](https://sparrowwallet.com/docs/quick-start.html) |
| Configuration multisignature et tests | ✅ [Tests de réception et d’envoi à soi-même]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuration du portefeuille](https://sparrowwallet.com/features/); tests non vérifiés |
| Matériel et multisignature | ✅ [Matériel et multisignature]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Matériel et multisignature |
| Stockage des clés | ✅ [Signataire matériel]({{< ref-fallback "library/hardware-signer-only" >}}) un signataire matériel est requis sur le réseau principal | 🟡 Clés matérielles ou logicielles |
| PDF de sauvegarde multisignature | ✅ [Descripteur imprimable]({{< ref-fallback "library/pdf-export" >}}) | ✅ Descripteur imprimable |
| Partage entre cosignataires | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 Partager les fichiers PSBT séparément |
| Rechercher dans les portefeuilles ouverts | ✅ [Rechercher dans les portefeuilles ouverts]({{< ref-fallback "library/search" >}}) | ✅ [Rechercher dans les portefeuilles ouverts](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| Analyse des transactions | ✅ Contrôle des pièces, [Flux financier]({{< ref-fallback "library/money-flow-diagram" >}}) et [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ Contrôle des pièces et Éditeur de transactions |
| Extensions | ✅ [Extensions]({{< ref-fallback "plugins" >}}) | ❌ Fonctionnalités intégrées uniquement |
| Synchronisation privée | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}); Aucune requête Electrum | 🟡 Votre propre Bitcoin Core ou Electrum |
| Synchronisation privée par défaut | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [Serveur public](https://sparrowwallet.com/docs/quick-start.html); Nœud personnel facultatif |
| Prise en charge d’un nœud personnel | 🟡 [Votre propre pair ou serveur]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core ou Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| Validation par nœud complet | 🟡 Le nœud personnel valide ; les filtres ne le font pas | ✅ Via votre propre nœud Bitcoin Core |
| Code source ouvert | ✅ [Code source ouvert](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Code source ouvert |
| Versions signées | ✅ [Versions signées]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Manifeste signé](https://sparrowwallet.com/download/) |
| Compilations reproductibles | 🟡 [Linux ; Windows (signature supprimée)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS non pris en charge | 🟡 [Binaires](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); avant l’empaquetage |
| Vérification indépendante | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ Voir toutes les comparaisons de portefeuilles]({{< ref-fallback "library/wallet-comparisons" >}})
