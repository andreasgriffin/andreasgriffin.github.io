---
title: "Bitcoin-Safe et Blockstream Green : comparaison"
description: "Comparez Bitcoin-Safe et Blockstream Green en matière de configuration du portefeuille, de sécurité et de fonctionnalités prises en charge."
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| Fonctionnalité | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} application Blockstream |
| --- | --- | --- |
| Configuration à signature unique | ✅ [Assistant de configuration]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuration du portefeuille et de Jade |
| Configuration multisignature et tests | ✅ [Tests de réception et d’envoi à soi-même]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuration 2FA](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account); tests non vérifiés |
| Stockage des clés | ✅ [dispositif de signature matériel]({{< ref-fallback "library/hardware-signer-only" >}}) requis sur le mainnet | 🟡 clés Jade ou logicielles |
| Prise en charge du matériel | ✅ [Plusieurs fabricants]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade ; varie selon la plateforme |
| PDF de sauvegarde multisignature | ✅ [descripteur imprimable]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Dépend du type de compte |
| Synchronisation privée | ✅ [filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}); aucune requête Electrum | 🟡 [votre propre serveur Electrum](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) pour les portefeuilles à signature unique |
| Synchronisation privée par défaut | ✅ [filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ Configuration requise |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Non documenté |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open source](https://github.com/Blockstream/green_qt) |
| Versions signées | ✅ [Versions signées]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Non vérifié |
| Builds reproductibles | 🟡 [Linux ; Windows (signature supprimée)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS non couvert | ❌ Certaines versions Linux diffèrent |
| Vérification indépendante | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[Voir toutes les comparaisons de portefeuilles]({{< ref-fallback "library/wallet-comparisons" >}})
