---
title: "Bitcoin-Safe face à Casa"
description: "Comparez Bitcoin-Safe et Casa concernant la configuration multisignature, la confidentialité, la récupération et le coût."
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| Fonctionnalité | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| Configuration à signature unique | ✅ [Assistant de configuration]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| Configuration multisignature et tests | ✅ [Tests de réception et d’envoi à soi-même]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Configuration guidée ; tests non vérifiés |
| Assistance personnelle | 🟡 Guides ; organiser soi-même l’aide | ✅ Incluse ; varie selon l’offre |
| Le fournisseur détient une clé | ✅ Non ; vous choisissez les détenteurs de clés | 🟡 Oui ; clé de récupération |
| Dépenser sans le fournisseur | ✅ Oui ; les signataires choisis atteignent le seuil requis | ✅ Oui, pour les coffres individuels |
| Synchronisation privée | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}) ; aucune requête Electrum | ❓ Le fournisseur traite les données du portefeuille |
| Synchronisation privée par défaut | ✅ [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Méthode de synchronisation non vérifiée |
| Confidentialité | ✅ Aucun compte de conservation requis | 🟡 Compte et données du portefeuille partagés |
| Coût | ✅ Logiciel gratuit ; matériel en supplément | 🟡 Coffre payant ; Casa Pay gratuit |
| Succession | 🟡 [Aperçu imprimable]({{< ref-fallback "library/inheritance-export" >}}) ; aucun service géré | ✅ [Service de succession](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv) ; varie selon l’offre |
| Informations de récupération | ✅ [PDF du descripteur]({{< ref-fallback "library/pdf-export" >}}) et [aperçu de la succession]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Récupération souveraine](https://casa.io/vault) |
| Code source ouvert | ✅ [Code source ouvert](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [Application à code source fermé](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| Versions signées | ✅ [Versions signées]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Non vérifié |
| Compilations reproductibles | 🟡 [Linux ; Windows (signature supprimée)]({{< ref-fallback "library/reproducibility-and-security" >}}) ; macOS non couvert | ❓ Non vérifié |
| Vérification indépendante | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[Voir toutes les comparaisons de portefeuilles]({< ref "library/wallet-comparisons" >})
