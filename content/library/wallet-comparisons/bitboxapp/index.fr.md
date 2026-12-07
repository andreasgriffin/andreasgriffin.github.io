---
title: "Comparaison entre Bitcoin-Safe et BitBoxApp"
description: "Comparez Bitcoin-Safe et BitBoxApp concernant la configuration du portefeuille, la sécurité et les fonctionnalités prises en charge."
draft: false
logo_url: "https://bitbox.swiss/assets/favicons/favicon-196-be2bf1dec26f852b949102c2bac31743.png"
logo_name: "BitBox"
---

# {{< page-title >}}

<div class="table-responsive">

| Fonctionnalité | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BitBoxApp |
| --- | --- | --- |
| Configuration à signature unique | ✅ [Assistant de configuration]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Guide intégré à l'application |
| Configuration et tests multisignatures | ✅ [Tests de réception et d'envoi à soi-même]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Application tierce requise |
| Stockage des clés | ✅ [Signataire matériel]({{< ref-fallback "library/hardware-signer-only" >}}) requis sur le réseau principal | ✅ Clés stockées sur BitBox |
| Prise en charge du matériel | ✅ [Plusieurs fabricants]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Appareils BitBox |
| PDF de sauvegarde multisignature | ✅ [Descripteur imprimable]({{< ref-fallback "library/pdf-export" >}}) | — Application tierce requise |
| Synchronisation privée | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}); aucune requête Electrum | 🟡 [Votre propre serveur Electrum](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing); supprimez les autres serveurs |
| Synchronisation privée par défaut | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Serveurs BitBox](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing) |
| Extensions | ✅ [Extensions]({{< ref-fallback "plugins" >}}) | ❓ Non documenté |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open source](https://bitbox.swiss/bitbox02/security-features/) |
| Versions signées | ✅ [Versions signées]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Non vérifié |
| Builds reproductibles | 🟡 [Linux ; Windows (signature supprimée)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS non pris en charge | ❓ Non vérifié |
| Vérification indépendante | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Non vérifié |
{ .table .table-striped .align-middle }

</div>

[Voir toutes les comparaisons de portefeuilles]({{< ref-fallback "library/wallet-comparisons" >}})
