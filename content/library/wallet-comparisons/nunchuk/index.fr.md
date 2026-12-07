---
title: "Comparaison entre Bitcoin-Safe et Nunchuk"
description: "Comparez Bitcoin-Safe et Nunchuk en matière de configuration du portefeuille, de sécurité et de fonctionnalités prises en charge."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| Fonctionnalité | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| Configuration à signature unique | ✅ [Assistant de configuration]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuration du portefeuille |
| Configuration multisignature et tests | ✅ [Tests de réception et d’envoi vers soi-même]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuration multisignature](https://resources.nunchuk.io/getting-started/multidevicemultisig/); tests non vérifiés |
| Stockage des clés | ✅ [Signataire matériel]({{< ref-fallback "library/hardware-signer-only" >}}) requis sur le réseau principal | 🟡 Clés matérielles ou logicielles |
| Prise en charge du matériel | ✅ [Plusieurs fabricants]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Plusieurs méthodes](https://nunchuk.io/learn/multi-vendor-multisig-guide); varie selon l’appareil |
| PDF de sauvegarde multisignature | ✅ [Descripteur imprimable]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [Export de configuration](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ Pas de politiques natives | 🟡 [Héritage sur la chaîne](https://nunchuk.io/en/faq) |
| Collaboration entre cosignataires | ✅ [Synchronisation et chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [Chat intégré à l’application](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Synchronisation privée | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}); aucune requête Electrum | 🟡 [Nœud propre via Electrum](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| Synchronisation privée par défaut | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Non vérifié |
| Multisignature assistée | ❌ Aucun service assisté; [aperçu imprimable]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Offres d’assistance payantes](https://nunchuk.io/en/faq); option gratuite en autogestion |
| Extensions | ✅ [Extensions]({{< ref-fallback "plugins" >}}) | ❓ Non documenté |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open source](https://github.com/nunchuk-io/nunchuk-desktop) |
| Versions signées | ✅ [Versions signées]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Sommes de contrôle signées](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Builds reproductibles | 🟡 [Linux ; Windows (signature supprimée)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS non couvert | 🟡 [Instructions Linux](https://github.com/nunchuk-io/nunchuk-desktop) |
| Vérification indépendante | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): WalletScrutiny : résultats mitigés |
{ .table .table-striped .align-middle }

</div>

[Voir toutes les comparaisons de portefeuilles]({{< ref-fallback "library/wallet-comparisons" >}})
