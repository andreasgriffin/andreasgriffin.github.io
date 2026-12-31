---
title: "Bitcoin-Safe 2.5.0 : la version Proof-of-Keys"
date: "2026-12-30"
draft: false
description: "Un tableau de bord plus clair, des paiements simplifiés, de nouvelles façons de prendre soin de vos clés et une vision de l'autoconservation du Bitcoin en 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Annonce de version</p>
    <h2 class="display-6 mb-3">Une vue plus claire de vos bitcoins. Une vision plus large de l’autoconservation.</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0 rend les opérations quotidiennes de votre portefeuille plus naturelles. Cette version nous rapproche aussi d’un espace où particuliers, familles et entreprises peuvent gérer leur stockage à froid en toute confiance.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Télécharger Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Découvrir cette version</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Un nouveau regard sur votre portefeuille</h2><p class="mb-0">Un tableau de bord repensé et un processus d’envoi simplifié mettent l’essentiel en avant.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Des outils qui évoluent avec vous</h2><p class="mb-0">Des extensions gratuites pour l’autoconservation et des outils payants pour les entreprises accompagnent différents usages du Bitcoin.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Cap sur 2027</h2><p class="mb-0">Un espace durable pour le stockage à froid, développé ouvertement et soutenu par sa communauté.</p></div></div></a></div>
</div>

## Un portefeuille où vous vous sentez chez vous {#dashboard}

Le stockage à froid est conçu pour le long terme, mais vous devez aussi vous sentir à l’aise chaque fois que vous ouvrez votre portefeuille. Le tableau de bord repensé réunit votre solde, votre historique et vos adresses de réception dans une vue plus claire. Les catégories permettent de donner un contexte à ces chiffres : un objectif d’épargne familial et une réserve d’entreprise peuvent chacun trouver leur place.

![Le tableau de bord repensé de Bitcoin-Safe, avec un graphique du solde, des catégories, des adresses de réception et l’historique des transactions](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

L’envoi est lui aussi plus simple. Choisissez les catégories de dépenses directement sur l’écran d’envoi et laissez le panneau des entrées replié pour effectuer un paiement sans encombrement. Pour choisir des pièces précises, dépliez-le afin de sélectionner les UTXO en détail. Les listes de portefeuilles, la recherche d’adresses et les commandes des catégories sont également plus rapides.

## Les petits détails comptent

Un scan plus fluide ou une sauvegarde plus claire peuvent sembler modestes, mais ces améliorations rendent l’autoconservation plus confortable au quotidien.

- **Une meilleure lecture des codes QR :** lors des tests, le taux de détection est passé de 25 % à 46 %, tandis que l’utilisation du processeur a diminué de 44 %.
- **Davantage de choix de matériel :** [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) et [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}) sont désormais pris en charge. Vous pouvez également vérifier le micrologiciel du dispositif de signature et les mises à jour disponibles depuis son menu.
- **Une [fiche de sauvegarde PDF]({{< ref-fallback "library/pdf-export" >}}) repensée :** elle rassemble les informations dont vous pourriez avoir besoin pour restaurer un portefeuille. Elle complète l’[export pour succession]({{< ref-fallback "library/inheritance-export" >}}), qui aide vos héritiers à comprendre vos portefeuilles, et le [relevé de solde]({{< ref-fallback "library/balance-statement" >}}), qui fournit un aperçu PDF de votre solde.
- **Une installation plus facile sur macOS :** [Homebrew]({{< ref-fallback "download" >}}#macos) permet d’installer facilement Bitcoin-Safe en une seule commande, en complément des options de téléchargement existantes.

## Une boîte à outils adaptée à votre usage du Bitcoin {#plugins}

Avec la [version 2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}), nous avons posé les bases des extensions. Ces bases deviennent une boîte à outils : conservez les fonctions qui vous sont utiles et laissez Bitcoin-Safe s’adapter à l’évolution de vos besoins.

Pour l’autoconservation au quotidien, les extensions gratuites comprennent [Key Health]({{< ref-fallback "plugins/key-health" >}}), qui permet de suivre l’activité des dispositifs de signature et de vérifier qu’un appareil peut signer, et [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), qui aide des appareils de confiance à partager des étiquettes, des messages et des transactions pour la signature collaborative. [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) offre une autre façon d’explorer l’historique de vos pièces.

Les entreprises et les personnes ayant des processus plus complexes peuvent également choisir des extensions payantes. [Schedule]({{< ref-fallback "plugins/schedule" >}}) aide à organiser les paiements ponctuels ou récurrents ; lorsqu’un paiement arrive à échéance, vous le vérifiez, le signez et le diffusez vous-même. [Notifications]({{< ref-fallback "plugins/notifications" >}}) peut envoyer les alertes choisies du portefeuille et de l’application vers des canaux comme les e-mails, les calendriers, Nostr ou les webhooks. Ensemble, ces outils facilitent l’intégration du Bitcoin dans les activités quotidiennes tout en vous laissant le contrôle.

## Un échange humain quand vous en avez besoin

L’autoconservation peut soulever des questions qui méritent davantage qu’un nouvel onglet dans le navigateur. Nous proposons désormais un service de [conseil]({{< ref-fallback "consulting" >}}) individuel sur le Bitcoin, la sécurité des portefeuilles et Bitcoin-Safe, que vous débutiez ou que vous envisagiez une configuration multisignature plus avancée.

## La suite : 2027 et au-delà {#vision}

Notre vision est de faire de Bitcoin-Safe un espace central pour gérer le stockage à froid : un outil qu’une personne peut comprendre, qu’une famille peut utiliser ensemble et qu’une entreprise peut intégrer à ses processus. Il doit aider chacun à voir ce qu’il possède, à se coordonner lorsqu’il faut agir et à prendre soin des clés et des sauvegardes qui rendent l’autoconservation possible.

En 2027, nous souhaitons continuer dans cette direction en clarifiant les tâches quotidiennes, en renforçant les outils de gestion des clés à long terme et de collaboration, et en développant des processus pratiques pour les organisations. Nous voulons aussi que Bitcoin-Safe touche davantage de personnes dans leur propre langue. Il s’agit de pistes pour l’avenir, et non de promesses de fonctionnalités ou de dates précises ; votre expérience et vos retours aideront à définir la suite.

## Développé ouvertement, soutenu ensemble

Pour durer, un logiciel libre et open source a besoin de plus que de bonnes intentions. Il faut du temps pour le développement, la revue, la maintenance, les traductions et le travail patient d’accompagnement. Les extensions payantes et le conseil participent à notre effort pour rendre ce travail durable tout en gardant Bitcoin-Safe et ses outils essentiels d’autoconservation accessibles.

Il existe de nombreuses façons d’y contribuer : aider quelqu’un à démarrer, [nous dire ce qui pourrait être amélioré](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [signaler un problème](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [améliorer une traduction](https://hosted.weblate.org/engage/bitcoin-safe/) ou [soutenir le projet]({{< ref-fallback "donate" >}}). Chaque contribution aide à rendre la suite possible.

Merci à toutes les personnes qui ont testé, traduit, contribué, fait un don et partagé Bitcoin-Safe. Ensemble, rendons l’autoconservation un peu plus accessible.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Prêt à découvrir Bitcoin-Safe 2.5.0 ?</h2>
  <p class="mb-3">Essayez le nouveau tableau de bord et découvrez les outils adaptés à votre parcours de stockage à froid.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Télécharger Bitcoin-Safe</a>
</div>
