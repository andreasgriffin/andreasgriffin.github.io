---
title: "Bitcoin-Safe contre Electrum"
description: "Comparez Bitcoin-Safe et Electrum en matière de configuration du portefeuille, de sécurité et de fonctionnalités prises en charge."
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| Fonctionnalité | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| Configuration à signature unique | ✅ [Assistant de configuration]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Assistant du portefeuille |
| Configuration multisignature et tests | ✅ [Tests de réception et d'envoi à soi-même]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [Configuration manuelle](https://electrum.readthedocs.io/en/latest/multisig.html): un portefeuille par signataire ; échangez les clés publiques |
| Matériel et multisignature | ✅ [Matériel et multisignature]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Matériel et multisignature |
| Stockage des clés | ✅ [Dispositif de signature matériel]({{< ref-fallback "library/hardware-signer-only" >}}) requis sur le réseau principal | 🟡 Clés matérielles ou logicielles |
| Paiements Lightning | ❌ Sur la chaîne uniquement | ✅ Lightning |
| Partage entre cosignataires | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Plugins de cosignataires |
| Synchronisation des libellés | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Plugin LabelSync |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ✅ [Plugins](https://plugins.electrum.org/) |
| Synchronisation privée | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}); aucune requête à Electrum | 🟡 Votre propre serveur Electrum |
| Synchronisation privée par défaut | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 Serveur public par défaut |
| Code source ouvert | ✅ [Code source ouvert](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Code source ouvert |
| Versions signées | ✅ [Versions signées]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Signé](https://electrum.org/download.html) |
| Builds reproductibles | 🟡 [Linux ; Windows (signature supprimée)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS non couvert | ✅ [Builds de version](https://electrum.org/download.html) |
| Vérification indépendante | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[Voir toutes les comparaisons de portefeuilles]({{< ref-fallback "library/wallet-comparisons" >}})
