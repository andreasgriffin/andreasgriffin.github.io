---
title: "Bitcoin-Safe vs Liana"
description: "Comparez Bitcoin-Safe et Liana concernant la configuration du portefeuille, la sécurité et les fonctionnalités prises en charge."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| Fonctionnalité | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| Configuration à signature unique | ✅ [Assistant de configuration]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuration du portefeuille |
| Configuration multisignature et tests | ✅ [Tests de réception et d’envoi à soi-même]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Configuration de la politique ; tests non vérifiés |
| Stockage des clés | ✅ [Appareil de signature matériel]({{< ref-fallback "library/hardware-signer-only" >}}) requis sur le mainnet | 🟡 Clés matérielles ou logicielles |
| Prise en charge du matériel | ✅ [Plusieurs fabricants]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Appareils compatibles avec Miniscript |
| PDF de sauvegarde multisignature | ✅ [Descripteur imprimable]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Fichier de descripteur chiffré |
| Miniscript | ❌ Aucune politique native | ✅ [Politiques de dépense](https://lianawallet.com/) |
| Récupération à verrouillage temporel | ❌ Vue d’ensemble de l’héritage uniquement | ✅ Voies de récupération |
| Synchronisation privée | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}); aucune requête Electrum | 🟡 Nœud propre ; autres backends facultatifs |
| Synchronisation privée par défaut | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Non vérifié |
| Extensions | ✅ [Extensions]({{< ref-fallback "plugins" >}}) | ❓ Non documenté |
| Code source ouvert | ✅ [Code source ouvert](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Code source ouvert](https://github.com/wizardsardine/liana) |
| Versions signées | ✅ [Versions signées]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Sommes de contrôle signées](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Constructions reproductibles | 🟡 [Linux ; Windows (signature supprimée)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS non couvert | 🟡 [Constructions Linux](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Windows et macOS non signés |
| Vérification indépendante | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[Voir toutes les comparaisons de portefeuilles]({{< ref-fallback "library/wallet-comparisons" >}})
