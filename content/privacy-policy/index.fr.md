---
title: "Politique de confidentialité"
description: "Politique de confidentialité – Application Bitcoin-Safe, Site web"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/fr/code-signing-policy/"
  - "/fr/bitcoin-safe-privacy-policy/"
---

# Politique de confidentialité

## Application Bitcoin-Safe

Ce programme utilise par défaut
- les [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) pour récupérer et analyser les données de la chaîne auprès de pairs Bitcoin, sans interroger un serveur Electrum sur les adresses du portefeuille
- récupère les informations de frais du mempool depuis [mempool.space](https://mempool.space/)

Vous pouvez configurer votre propre serveur Electrum, Esplora ou RPC dans les paramètres réseau. Les portefeuilles existants peuvent conserver leurs paramètres réseau précédents.

Lors de l'activation de la fonctionnalité Sync&Chat, les [relais par défaut](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) sont utilisés pour transmettre des données chiffrées à vos appareils approuvés et de confiance. Vous pouvez spécifier votre(s) propre(s) relais dans les paramètres de Sync&Chat.

Les pairs Bitcoin et les services réseau peuvent voir des métadonnées de connexion comme votre adresse IP. Les blocs demandés et les serveurs ou relais choisis peuvent aussi affecter la confidentialité.

### Métadonnées du portefeuille et du compte financier

Bitcoin-Safe stocke l'état du portefeuille et les métadonnées associées dans une base de données de portefeuille locale sur votre appareil. Selon les portefeuilles et les fonctionnalités que vous utilisez, cela peut inclure :

- Noms de portefeuille et de compte et structure du compte.
- Descripteurs de sortie, clés publiques étendues (xpubs), empreintes digitales principales, chemins de dérivation et configuration des signataires.
- Adresses de réception et de change, identifiants et historique des transactions, sorties de transaction non dépensées (UTXO), soldes et état associé de la blockchain.
- Étiquettes d'adresse et de transaction, catégories de pièces, notes ou mémos et autres métadonnées de portefeuille.
- Métadonnées de compte public importées à partir d'applications de portefeuille prises en charge ou de fichiers de sauvegarde de portefeuille.

Ces informations peuvent révéler la propriété du portefeuille, les soldes, l'activité financière ou les relations entre les adresses. Il peut s’agir d’informations financières sensibles même lorsqu’elles sont constituées de clés publiques ou de données publiques de blockchain plutôt que de clés privées ou de phrases de récupération.

### Base de données du portefeuille local et chiffrement

La base de données du portefeuille reste sur votre appareil. **Bitcoin-Safe ne télécharge jamais la base de données du portefeuille lui-même sur un site Web.** La base de données n'est pas envoyée au site Web de Bitcoin-Safe ni téléchargée sous forme de fichier de base de données sur un autre site Web.

Si vous définissez un mot de passe de portefeuille, les données du portefeuille stockées sur votre appareil sont chiffrées à l'aide de ce mot de passe. Si vous ne définissez pas de mot de passe de portefeuille, ce chiffrement par mot de passe n'est pas activé. Protégez votre appareil et tous les fichiers ou sauvegardes de portefeuille exportés.

Le fait que la base de données ne soit pas téléchargée ne signifie pas qu’aucune information individuelle relative au portefeuille n’est jamais transmise. Certaines connexions réseau et fonctionnalités facultatives envoient des requêtes spécifiques ou des messages chiffrés, comme décrit ci-dessous. Ces transmissions sont distinctes du téléchargement de la base de données du portefeuille local.

### Services réseau et fonctionnalités optionnelles

- **Pairs Bitcoin et informations sur les frais :** Bitcoin-Safe utilise des pairs Bitcoin pour récupérer et analyser les données de la blockchain avec des filtres de blocs compacts, sans interroger un serveur Electrum pour les adresses de portefeuille par défaut. Il demande également des informations sur les frais à [mempool.space](https://mempool.space/). Ces services peuvent observer les métadonnées de connexion telles que votre adresse IP et les requêtes réseau qu'ils reçoivent.
- **Serveurs personnalisés :** Si vous configurez un serveur Electrum, Esplora ou RPC, Bitcoin-Safe envoie à ce serveur les requêtes nécessaires aux fonctions de portefeuille que vous utilisez. En fonction du serveur et du protocole, l'opérateur peut être en mesure de voir des informations relatives au portefeuille telles que des adresses, des scripts, des identifiants de transaction ou une activité associée à votre connexion.
- **Sync & Chat :** Si vous activez Sync & Chat, Bitcoin-Safe envoie des messages de synchronisation et de collaboration chiffrés distincts aux serveurs de relais configurés afin que vos appareils approuvés puissent échanger des informations. Il ne s'agit pas d'un téléchargement de la base de données du portefeuille. Les opérateurs de relais peuvent toujours observer les métadonnées de connexion, telles que les adresses IP, les temps de connexion et les modèles de trafic. Vous pouvez configurer vos propres relais dans les paramètres de la fonctionnalité.
- **Plugins tiers :** Les plugins peuvent avoir accès aux informations du portefeuille, y compris les étiquettes, les adresses et les transactions. Un plugin peut traiter ou transmettre des informations auxquelles il peut accéder en fonction de ses fonctionnalités et des pratiques de son éditeur. Installez uniquement les plugins d'éditeurs en qui vous avez confiance et vérifiez leurs informations de confidentialité.
- **Importations et exportations :** Les fichiers que vous choisissez d'importer sont traités par Bitcoin-Safe pour l'importation demandée. Les fichiers de portefeuille exportés et les sauvegardes sont des copies distinctes et peuvent contenir des métadonnées sensibles de portefeuille ou de compte ; protégez-les soigneusement.

Le projet Bitcoin-Safe ne contrôle pas les pratiques de confidentialité des opérateurs de nœuds externes, des fournisseurs de serveurs, des opérateurs de relais ou des éditeurs de plugins tiers. Leurs propres politiques et paramètres s'appliquent lorsque vous utilisez leurs services.

## Site web

Ce site ne collecte aucune donnée et ne dépose aucun cookie.
