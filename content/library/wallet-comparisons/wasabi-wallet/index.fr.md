---
title: "Comparaison entre Bitcoin-Safe et Wasabi Wallet"
description: "Comparez Bitcoin-Safe et Wasabi Wallet en matière de configuration du portefeuille, de sécurité et de fonctionnalités prises en charge."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Fonctionnalité | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| Configuration à signature unique | ✅ [Assistant de configuration]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuration du portefeuille et du matériel |
| Configuration et tests multisignatures | ✅ [Tests de réception et d'envoi à soi-même]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ Pas de multisignature native |
| Stockage des clés | ✅ [Dispositif de signature matériel]({{< ref-fallback "library/hardware-signer-only" >}}) est requis sur le réseau principal | 🟡 Matériel ou clés à chaud pour CoinJoin |
| Prise en charge du matériel | ✅ [Plusieurs fabricants]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); USB uniquement |
| PDF de sauvegarde multisignature | ✅ [Descripteur imprimable]({{< ref-fallback "library/pdf-export" >}}) | — Pas de multisignature native |
| Synchronisation respectueuse de la confidentialité | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}); aucune requête Electrum | ✅ [Filtres compacts](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| Synchronisation privée par défaut | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ Filtres compacts |
| CoinJoin | ❌ Non inclus | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin avec clé matérielle | — Pas de CoinJoin | ❌ [Clés à chaud requises](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Extensions | ✅ [Extensions]({{< ref-fallback "plugins" >}}) | ❓ Non documenté |
| Code source ouvert | ✅ [Code source ouvert](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Code source ouvert |
| Versions signées | ✅ [Versions signées]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Non vérifié |
| Compilations reproductibles | 🟡 [Linux ; Windows (signature supprimée) ; macOS non couvert]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [Instructions de compilation](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| Vérification indépendante | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): résultats mitigés |
{ .table .table-striped .align-middle }

</div>

[Voir toutes les comparaisons de portefeuilles]({{< ref-fallback "library/wallet-comparisons" >}})
