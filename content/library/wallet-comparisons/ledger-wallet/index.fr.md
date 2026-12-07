---
title: "Comparaison entre Bitcoin-Safe et Ledger Wallet"
description: "Comparez Bitcoin-Safe et Ledger Wallet en matière de configuration du portefeuille, de sécurité et de fonctionnalités prises en charge."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| Fonctionnalité | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| Configuration à signature unique | ✅ [Assistant de configuration]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuration de l’appareil et du compte |
| Configuration et tests multisignatures | ✅ [Tests de réception et d’envoi vers soi-même]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Application tierce requise |
| Stockage des clés | ✅ [Dispositif de signature matériel]({{< ref-fallback "library/hardware-signer-only" >}}) requis sur le mainnet | ✅ Clés sur Ledger |
| Prise en charge matérielle | ✅ [Plusieurs fabricants]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Appareils Ledger |
| PDF de sauvegarde multisignature | ✅ [Descripteur imprimable]({{< ref-fallback "library/pdf-export" >}}) | — Application tierce requise |
| Synchronisation privée | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}); Aucune requête Electrum | ❌ [Explorateurs Ledger](https://support.ledger.com/article/360012207759-zd); [Nœud personnel non pris en charge](https://support.ledger.com/article/360017551659-zd) |
| Synchronisation privée par défaut | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Explorateurs Ledger](https://support.ledger.com/article/360012207759-zd) |
| Extensions | ✅ [Extensions]({{< ref-fallback "plugins" >}}) | ❓ Non documenté |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [Code source disponible](https://github.com/LedgerHQ/ledger-live); Licence non vérifiée |
| Versions signées | ✅ [Versions signées]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Non vérifié |
| Builds reproductibles | 🟡 [Linux ; Windows (signature supprimée)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS non couvert | ❓ Non vérifié |
| Vérification indépendante | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Non vérifié |
{ .table .table-striped .align-middle }

</div>

[Voir toutes les comparaisons de portefeuilles]({{< ref-fallback "library/wallet-comparisons" >}})
