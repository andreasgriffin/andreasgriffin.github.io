---
title: "Bitcoin-Safe vs Unchained"
description: "Comparez Bitcoin-Safe et Unchained en matière de configuration multisignature, de confidentialité, de récupération et de coût."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| Fonctionnalité | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| Configuration à signature unique | [Assistant de configuration]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | Parcours d’accueil axé sur le multisig |
| Configuration et tests multisig | [Tests de réception et d’envoi à soi-même]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [Guide de configuration](https://diy.unchained.com/build-a-vault) ; tests non vérifiés |
| Assistance personnalisée | Guides ; organisez vous-même l’aide | Assistance de conciergerie disponible |
| Le fournisseur détient une clé | Non ; vous choisissez les détenteurs de clés | Oui ; une clé du coffre |
| Dépenser sans le fournisseur | Oui ; les signataires choisis atteignent le seuil | Oui ; le client détient deux clés |
| Synchronisation privée | [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}) ; aucune requête Electrum | Le fournisseur reçoit les clés publiques |
| Synchronisation privée par défaut | [Filtres compacts]({{< ref-fallback "library/compact-block-filters" >}}) | Méthode de synchronisation non vérifiée |
| Confidentialité | Aucun compte de conservation requis | Compte, pièce d’identité et clés publiques |
| Coût | Logiciel gratuit ; matériel en supplément | Coffre payant ; conciergerie en supplément |
| Héritage | [Aperçu imprimable]({{< ref-fallback "library/inheritance-export" >}}) ; aucun service géré | [Protocole d’héritage](https://help.unchained.com/unchained-inheritance-materials) |
| Informations de récupération | [PDF du descripteur]({{< ref-fallback "library/pdf-export" >}}) et [aperçu de l’héritage]({{< ref-fallback "library/inheritance-export" >}}) | Fichier de configuration et [Caravan](https://help.unchained.com/what-is-caravan) |
| Open source | [Open source](https://github.com/andreasgriffin/bitcoin-safe) | Plateforme hébergée ; [Caravan](https://help.unchained.com/what-is-caravan) est open source |
| Versions signées | [Versions signées]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Service hébergé |
| Builds reproductibles | [Linux ; Windows (signature supprimée)]({{< ref-fallback "library/reproducibility-and-security" >}}) ; macOS non couvert | — Service hébergé |
| Vérification indépendante | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Service hébergé |
{ .table .table-striped .align-middle }

</div>

[Voir toutes les comparaisons de portefeuilles]({{< ref-fallback "library/wallet-comparisons" >}})
