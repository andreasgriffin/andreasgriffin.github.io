---
title: "Política de privacitat"
description: "Política de privacitat – Aplicació Bitcoin-Safe, Lloc web"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/ca/code-signing-policy/"
  - "/ca/bitcoin-safe-privacy-policy/"
---

# Política de privacitat

## Aplicació Bitcoin-Safe

Aquest programa utilitza per defecte
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) per obtenir i analitzar dades de la cadena mitjançant nodes Bitcoin, sense consultar les adreces de la cartera a un servidor Electrum
- recupera informació sobre les comissions del mempool de [mempool.space](https://mempool.space/)

Podeu configurar el vostre servidor Electrum, Esplora o RPC a la configuració de xarxa. Les carteres existents poden conservar la configuració de xarxa anterior.

Quan s'activa la funció Sync&Chat, s'utilitzen [relays per defecte](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) per transmetre dades xifrades als vostres dispositius de confiança aprovats. Podeu especificar el vostre(s) relay(s) a la "Configuració de Sync&Chat".

Els nodes Bitcoin i els serveis de xarxa poden veure metadades de connexió com la vostra adreça IP. Els blocs sol·licitats i els servidors o relés escollits també poden afectar la privadesa.

### Metadades de cartera i compte financer

Bitcoin-Safe emmagatzema l'estat de la cartera i les metadades relacionades en una base de dades de cartera local al vostre dispositiu. Depenent de les carteres i les funcions que utilitzeu, això pot incloure:

- Noms de cartera i compte i estructura del compte.
- Descriptors de sortida, claus públiques ampliades (xpubs), empremtes dactilars mestres, camins de derivació i configuració del signant.
- Rebre i canviar adreces, identificadors i historial de transaccions, sortides de transaccions no gastades (UTXO), saldos i estat relacionat de la cadena de blocs.
- Etiquetes d'adreces i transaccions, categories de monedes, notes o notes i altres metadades de la cartera.
- Metadades del compte públic importades d'aplicacions de cartera compatibles o fitxers de còpia de seguretat de cartera.

Aquesta informació pot revelar la propietat de la cartera, els saldos, l'activitat financera o les relacions entre adreces. Pot ser informació financera sensible fins i tot quan consisteix en claus públiques o dades de blockchain públiques en lloc de claus privades o frases de recuperació.

### Base de dades local de cartera i xifratge

La base de dades de la cartera roman al vostre dispositiu. **Bitcoin-Safe mai carrega la base de dades de la cartera en un lloc web.** La base de dades no s'envia al lloc web de Bitcoin-Safe ni es penja com a fitxer de base de dades a un altre lloc web.

Si configureu una contrasenya de cartera, les dades de cartera emmagatzemades al vostre dispositiu es xifren mitjançant aquesta contrasenya. Si no configureu una contrasenya de cartera, aquest xifratge basat en contrasenya no està habilitat. Manteniu segurs el vostre dispositiu i qualsevol fitxer de cartera exportat o còpia de seguretat.

El fet que la base de dades no es carregui no vol dir que mai es transmeti informació individual relacionada amb la cartera. Algunes connexions de xarxa i funcions opcionals envien sol·licituds específiques o missatges xifrats, tal com es descriu a continuació. Aquestes transmissions són independents de la càrrega de la base de dades local de la cartera.

### Serveis de xarxa i funcions opcionals

- **Equivalents de Bitcoin i informació sobre tarifes:** Bitcoin-Safe utilitza iguals de Bitcoin per recuperar i escanejar dades de la cadena de blocs amb filtres de blocs compactes, sense consultar a un servidor d'Electrum les adreces de la cartera de manera predeterminada. També sol·licita informació sobre les tarifes a [mempool.space](https://mempool.space/). Aquests serveis poden observar metadades de connexió, com ara la vostra adreça IP i les sol·licituds de xarxa que reben.
- **Servidors personalitzats:** si configureu un servidor Electrum, Esplora o RPC, Bitcoin-Safe envia a aquest servidor les sol·licituds necessàries per a les funcions de cartera que utilitzeu. Segons el servidor i el protocol, l'operador pot veure informació relacionada amb la cartera, com ara adreces, scripts, identificadors de transaccions o activitat associada a la vostra connexió.
- **Sync & Chat:** Si activeu Sync & Chat, Bitcoin-Safe envia missatges de sincronització i col·laboració xifrats separats als servidors de retransmissió configurats perquè els vostres dispositius aprovats puguin intercanviar informació. Aquesta no és una càrrega de la base de dades de la cartera. Els operadors de retransmissió encara poden observar metadades de connexió, com ara adreces IP, temps de connexió i patrons de trànsit. Podeu configurar els vostres propis relés a la configuració de la funció.
- **Connectors de tercers:** Es pot concedir accés als connectors a la informació de la cartera, incloses les etiquetes, adreces i transaccions. Un connector pot processar o transmetre informació a la qual pot accedir segons la seva funcionalitat i les pràctiques del seu editor. Instal·leu connectors només d'editors de confiança i reviseu la seva informació de privadesa.
- **Importacions i exportacions:** Bitcoin-Safe processa els fitxers que trieu importar per a la importació sol·licitada. Els fitxers de cartera exportats i les còpies de seguretat són còpies separades i poden contenir metadades sensibles de cartera o compte; protegir-los amb cura.

El projecte Bitcoin-Safe no controla les pràctiques de privadesa dels operadors de nodes externs, proveïdors de servidors, operadors de retransmissió o editors de complements de tercers. Les seves pròpies polítiques i configuració s'apliquen quan feu servir els seus serveis.

## Lloc web

Aquest lloc web no recull dades ni instal·la galetes.
