---
title: "Bitcoin-Safe face à Specter Desktop"
description: "Comparez Bitcoin-Safe et Specter Desktop concernant la configuration du portefeuille, la sécurité et les fonctionnalités prises en charge."
draft: false
logo_url: "https://specter.solutions/assets/Specter_logo_1756046218246-Cuyd3_u2.png"
logo_name: "Specter Desktop"
---

# {{< page-title >}}

<div class="table-responsive">

| Fonctionnalité | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Specter Desktop |
| --- | --- | --- |
| Configuration à signature unique | ✅ [Assistant de configuration]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuration de l'appareil et du portefeuille |
| Configuration multisignature et tests | ✅ [Tests de réception et d'envoi à soi-même]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Configuration du portefeuille et de la sauvegarde ; tests non vérifiés |
| Matériel et multisignature | ✅ [Matériel et multisignature]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Matériel et multisignature |
| PDF de sauvegarde multisignature | ✅ [Descripteur imprimable]({{< ref-fallback "library/pdf-export" >}}) | ✅ Sauvegarde imprimable |
| Partage entre cosignataires | ✅ [Synchronisation et discussion]({{< ref-fallback "plugins/sync-chat" >}}) | ❓ Discussion non documentée |
| Extensions | ✅ [Extensions]({{< ref-fallback "plugins" >}}) | ✅ [Extensions](https://specter-desktop-docs.netlify.app/extensions/intro/) |
| Synchronisation privée | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}); aucune requête Electrum | 🟡 Nœud personnel ou serveur Electrum |
| Synchronisation privée par défaut | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Dépend du backend ; Spectrum utilise un serveur public |
| Prise en charge d'un nœud personnel | 🟡 [Pair ou serveur personnel]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core ou Electrum](https://github.com/cryptoadvance/specter-desktop) |
| Validation par nœud complet | 🟡 Le nœud personnel valide ; les filtres ne valident pas | ✅ Via son propre nœud Bitcoin Core |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Open source |
| Versions signées | ✅ [Versions signées]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Non vérifié |
| Compilations reproductibles | 🟡 [Linux ; Windows (signature supprimée)]({{< ref-fallback "library/reproducibility-and-security" >}}) ; macOS non couvert | ❌ Certaines compilations Linux diffèrent |
| Vérification indépendante | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/specter/) |
{ .table .table-striped .align-middle }

</div>

[Voir toutes les comparaisons de portefeuilles]({{< ref-fallback "library/wallet-comparisons" >}})

