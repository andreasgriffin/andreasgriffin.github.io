---
title: "Bitcoin-Safe vs BlueWallet"
description: "Comparez Bitcoin-Safe et BlueWallet en matière de configuration du portefeuille, de sécurité et de fonctionnalités prises en charge."
draft: false
logo_url: "https://bluewallet.io/uploads/favicon.png"
logo_name: "BlueWallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Fonctionnalité | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BlueWallet |
| --- | --- | --- |
| Configuration à signature unique | ✅ [Assistant de configuration]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuration du portefeuille |
| Configuration multisignature et tests | ✅ [Tests de réception et d’envoi à soi-même]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuration du Vault](https://bluewallet.io/docs/multisig-wallet/); tests non vérifiés |
| Stockage des clés | ✅ [Dispositif de signature matériel]({{< ref-fallback "library/hardware-signer-only" >}}) requis sur le mainnet | 🟡 Clés logicielles ou matérielles |
| Prise en charge du matériel | ✅ [Plusieurs fabricants]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Signataires PSBT](https://bluewallet.io/docs/multisig-wallet/) |
| PDF de sauvegarde multisignature | ✅ [Descripteur imprimable]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Sauvegardes du Vault et en consultation seule |
| Synchronisation privée | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}); aucune requête Electrum | 🟡 [Votre propre serveur Electrum](https://bluewallet.io/desktop-bitcoin-wallet/) |
| Synchronisation privée par défaut | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Non vérifié |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Non documenté |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open source](https://github.com/BlueWallet/BlueWallet) |
| Versions signées | ✅ [Versions signées]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Non vérifié |
| Builds reproductibles | 🟡 [Linux ; Windows (signature supprimée)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS non couvert | 🟡 Android : varie selon la source |
| Vérification indépendante | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/mobile/io.bluewallet.bluewallet/): Résultats mitigés |
{ .table .table-striped .align-middle }

</div>

[Voir toutes les comparaisons de portefeuilles]({{< ref-fallback "library/wallet-comparisons" >}})

