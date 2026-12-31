---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0 : la version Proof-of-Keys"
date: "2026-12-30"
draft: false
description: "Un tableau de bord de portefeuille plus clair, des paiements simplifiés, de nouvelles façons de prendre soin de vos clés et une vision de l'autogarde du Bitcoin en 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Annonce de version</p>
    <h2 class="display-6 mb-3">Une vision plus claire de vos bitcoins. Une ambition plus grande pour l'autogarde.</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0 rend les opérations quotidiennes du portefeuille un peu plus naturelles. Cette version nous rapproche également d'un avenir où les particuliers, les familles et les entreprises pourront gérer leur stockage à froid en toute confiance.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Télécharger Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Découvrir cette version</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Un nouveau regard sur votre portefeuille</h2><p class="mb-0">Un tableau de bord repensé et un envoi simplifié mettent en avant les informations dont vous avez besoin.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Des outils qui évoluent avec vous</h2><p class="mb-0">Des extensions gratuites pour l'autogarde et des outils professionnels payants répondent à différentes façons d'utiliser Bitcoin.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Cap sur 2027</h2><p class="mb-0">Un espace durable pour le stockage à froid, développé ouvertement et soutenu par sa communauté.</p></div></div></a></div>
</div>

## Un portefeuille où l'on se sent chez soi {#dashboard}

Le stockage à froid est conçu pour durer, mais vous devriez tout de même vous sentir chez vous chaque fois que vous ouvrez votre portefeuille. Le tableau de bord repensé rassemble votre solde, votre historique et vos adresses de réception dans une vue plus claire. Les catégories donnent du contexte à ces chiffres : un objectif d'épargne familial et une réserve d'entreprise peuvent chacun avoir leur propre place.

![Tableau de bord repensé du portefeuille Bitcoin-Safe affichant un graphique de solde, des catégories, des adresses de réception et l'historique des transactions](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

L'envoi est également devenu plus simple. Choisissez vos catégories de dépenses directement dans l'écran Envoyer et laissez le panneau des entrées réduit lorsque vous souhaitez un parcours de paiement épuré. Pour sélectionner des coins individuellement, développez-le afin d'accéder à la sélection détaillée des UTXO. Les listes de portefeuilles, la recherche d'adresses et les commandes de catégories sont également plus rapides.

## Les petits détails font la différence

Un scan plus fluide ou une sauvegarde plus claire ne semble peut-être pas spectaculaire, mais ce sont ces petits moments qui rendent l'autogarde plus confortable au quotidien.

- **Meilleur scan des QR codes :** lors des tests, le taux de détection est passé de 25 % à 46 %, tandis que l'utilisation du processeur a diminué de 44 %.
- **Davantage de choix matériels :** [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) et [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}) sont désormais pris en charge. Vous pouvez également vérifier le micrologiciel du dispositif de signature et les mises à jour disponibles depuis son menu.
- **Une [fiche de sauvegarde PDF]({{< ref-fallback "library/pdf-export" >}}) repensée :** une fiche actualisée contenant les informations dont vous pourriez avoir besoin pour récupérer un portefeuille. Elle complète l'[exportation de succession]({{< ref-fallback "library/inheritance-export" >}}), qui aide vos héritiers à comprendre vos portefeuilles, ainsi que le [relevé de solde]({{< ref-fallback "library/balance-statement" >}}), qui fournit un aperçu PDF de votre solde.
- **Une installation plus simple sur macOS :** [Homebrew]({{< ref-fallback "download" >}}#macos) permet d'installer Bitcoin-Safe facilement en une seule commande, en complément des options de téléchargement existantes.

## Une boîte à outils adaptée à votre utilisation de Bitcoin {#plugins}

Avec la version [2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}), nous avons posé les bases des extensions. Ces fondations deviennent une véritable boîte à outils : conservez les fonctionnalités qui vous sont utiles et laissez Bitcoin-Safe s'adapter à l'évolution de vos besoins.

Pour l'autogarde au quotidien, les extensions gratuites comprennent [Key Health]({{< ref-fallback "plugins/key-health" >}}), qui vous aide à suivre l'activité des dispositifs de signature et à vérifier qu'un appareil peut signer, ainsi que [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), qui permet à des appareils de confiance de partager étiquettes, messages et transactions pour une signature collaborative. [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) propose une autre façon d'explorer l'historique de vos coins.

Les entreprises et les personnes ayant des processus plus complexes peuvent également choisir des extensions payantes. [Schedule]({{< ref-fallback "plugins/schedule" >}}) aide à organiser des paiements ponctuels ou récurrents ; lorsqu'un paiement arrive à échéance, vous le vérifiez, le signez et le diffusez vous-même. [Notifications]({{< ref-fallback "plugins/notifications" >}}) peut envoyer certaines alertes du portefeuille et de l'application vers des canaux tels que les e-mails, les calendriers, Nostr ou les webhooks. Ensemble, ces outils intègrent Bitcoin à vos habitudes de travail tout en vous laissant le contrôle.

## Une conversation avec une personne, quand vous en avez besoin

L'autogarde peut soulever des questions qui méritent mieux qu'un onglet de navigateur supplémentaire. Nous proposons désormais du [conseil]({{< ref-fallback "consulting" >}}) personnalisé, en tête-à-tête, sur Bitcoin, la sécurité des portefeuilles et Bitcoin-Safe, que vous débutiez ou que vous réfléchissiez à une configuration multisignature plus avancée.

## La suite : 2027 et au-delà {#vision}

Notre vision est de faire de Bitcoin-Safe un lieu central pour gérer le stockage à froid : un outil qu'une personne peut comprendre, qu'une famille peut utiliser ensemble et qu'une entreprise peut intégrer à ses propres processus. Il doit aider chacun à voir ce qu'il possède, à se coordonner lorsqu'il faut agir et à prendre soin des clés et des sauvegardes qui rendent l'autogarde possible.

En 2027, nous voulons continuer à avancer vers cette vision en clarifiant les tâches quotidiennes, en renforçant les outils de protection des clés à long terme et de collaboration, et en développant des processus pratiques pour les organisations. Nous souhaitons également que Bitcoin-Safe touche davantage de personnes dans leur propre langue. Il s'agit d'orientations pour la suite, et non de promesses concernant des fonctionnalités ou des dates précises ; votre expérience et vos retours contribueront à façonner les prochaines étapes.

## Développé au grand jour, soutenu ensemble

Pour durer, un logiciel libre et open source a besoin de plus que de bonnes intentions. Il lui faut du temps pour le développement, la révision, la maintenance, les traductions et le travail patient d'accompagnement des utilisateurs. Les extensions payantes et le conseil font partie de nos efforts pour rendre ce travail viable, tout en maintenant Bitcoin-Safe et ses outils essentiels d'autogarde accessibles.

Il existe de nombreuses façons de participer : aider quelqu'un à démarrer, [nous dire ce qui pourrait être amélioré](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [signaler un bug](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [améliorer une traduction](https://hosted.weblate.org/engage/bitcoin-safe/) ou [soutenir le projet]({{< ref-fallback "donate" >}}). Chaque contribution aide à rendre possible le prochain chapitre.

Merci à toutes celles et ceux qui ont testé, traduit, contribué, fait un don et partagé Bitcoin-Safe. Ensemble, rendons l'autogarde un peu plus accessible.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Prêt à découvrir Bitcoin-Safe 2.5.0 ?</h2>
  <p class="mb-3">Essayez le nouveau tableau de bord et découvrez les outils adaptés à votre parcours de stockage à froid.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Télécharger Bitcoin-Safe</a>
</div>
