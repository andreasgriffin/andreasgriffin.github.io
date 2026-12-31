---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0: la versió Proof-of-Keys"
date: "2026-12-30"
draft: false
description: "Un tauler de cartera més clar, pagaments més fàcils, noves maneres de tenir cura de les claus i una visió de l'autocustòdia de Bitcoin el 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Anunci de la versió</p>
    <h2 class="display-6 mb-3">Una visió més clara del teu Bitcoin. Una visió més ambiciosa de l'autocustòdia.</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0 fa que les tasques quotidianes de la cartera siguin una mica més naturals. També ens acosta a un futur en què les persones, les famílies i les empreses puguin gestionar l'emmagatzematge en fred amb confiança.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Descarrega Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Explora la versió</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Una nova vista de la teva cartera</h2><p class="mb-0">Un tauler redissenyat i un procés d'enviament més senzill posen en primer pla allò que necessites.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Eines que creixen amb tu</h2><p class="mb-0">Els connectors gratuïts d'autocustòdia i les eines empresarials de pagament permeten diferents maneres d'utilitzar Bitcoin.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Mirant cap al 2027</h2><p class="mb-0">Un espai a llarg termini per a l'emmagatzematge en fred, desenvolupat obertament i sostingut per la comunitat.</p></div></div></a></div>
</div>

## Una cartera que et faci sentir com a casa {#dashboard}

L'emmagatzematge en fred està pensat a llarg termini, però cada vegada que obres la cartera t'hi hauries de sentir com a casa. El tauler redissenyat reuneix el saldo, l'historial i les adreces de recepció en una vista més clara. Les categories ajuden a donar context a aquestes xifres: tant un objectiu d'estalvi familiar com una reserva empresarial poden tenir el seu propi espai.

![El tauler redissenyat de la cartera Bitcoin-Safe, amb un gràfic del saldo, categories, adreces de recepció i historial de transaccions](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Enviar també és més senzill. Tria les categories de despesa directament a la pantalla Envia i deixa el tauler d'entrades plegat quan vulguis un procés de pagament net. Si vols triar monedes individuals, desplega'l per fer una selecció detallada d'UTXO. Les llistes de carteres, les cerques d'adreces i els controls de categories també són més ràpids.

## Els petits detalls sumen

Una lectura més fluida o una còpia de seguretat més clara potser no semblen grans canvis, però són aquests moments els que fan que l'autocustòdia sigui més còmoda a la pràctica.

- **Millor lectura de codis QR:** en les proves, la detecció va millorar del 25 % al 46 %, mentre que l'ús de la CPU va disminuir un 44 %.
- **Més opcions de maquinari:** ara s'admeten [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) i [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}). També pots consultar el microprogramari del dispositiu signador i les actualitzacions disponibles des del menú del signador.
- **Un [full de còpia de seguretat en PDF]({{< ref-fallback "library/pdf-export" >}}) redissenyat:** un full actualitzat amb informació que potser necessitaràs per recuperar una cartera. Complementa l'[exportació per a l'herència]({{< ref-fallback "library/inheritance-export" >}}), que ajuda els hereus a entendre les teves carteres, i l'[extracte de saldo]({{< ref-fallback "library/balance-statement" >}}), que ofereix una visió general del saldo en PDF.
- **Una instal·lació més fàcil a macOS:** [Homebrew]({{< ref-fallback "download" >}}#macos) ofereix una instal·lació fluida de Bitcoin-Safe amb una sola ordre, a més de les opcions de descàrrega existents.

## Un conjunt d'eines per a la teva manera d'utilitzar Bitcoin {#plugins}

A [la versió 2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}), vam introduir els fonaments dels connectors. Ara aquests fonaments es converteixen en un conjunt d'eines: conserva les funcions que t'ajuden i deixa que Bitcoin-Safe s'adapti quan canviïn les teves necessitats.

Per a l'autocustòdia quotidiana, els connectors gratuïts inclouen [Key Health]({{< ref-fallback "plugins/key-health" >}}), que t'ajuda a fer un seguiment de l'activitat dels signadors i a comprovar que un dispositiu pot signar, i [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), que permet que dispositius de confiança comparteixin etiquetes, missatges i transaccions per signar de manera col·laborativa. [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) ofereix una altra manera d'explorar l'historial de les teves monedes.

Les empreses i les persones amb fluxos de treball més complexos també poden triar connectors de pagament. [Schedule]({{< ref-fallback "plugins/schedule" >}}) ajuda a organitzar pagaments puntuals o recurrents; quan arriba el venciment, ets tu qui revisa, signa i difon la transacció. [Notifications]({{< ref-fallback "plugins/notifications" >}}) pot enviar avisos seleccionats de la cartera i de l'aplicació a canals com ara el correu electrònic, els calendaris, Nostr o els webhooks. En conjunt, ajuden a integrar Bitcoin en la rutina de treball sense que perdis el control.

## Una conversa humana quan la necessitis

L'autocustòdia pot plantejar preguntes que mereixen més que una altra pestanya del navegador. Hem introduït el servei de [consultoria]({{< ref-fallback "consulting" >}}) per oferir orientació personalitzada, d'una persona a una altra, sobre Bitcoin, la seguretat de les carteres i Bitcoin-Safe, tant si tot just comences com si estàs valorant una configuració multisig més avançada.

## El camí que tenim al davant: 2027 i més enllà {#vision}

La nostra visió és que Bitcoin-Safe es converteixi en un lloc central per gestionar l'emmagatzematge en fred: una eina que una persona pugui entendre, que una família pugui utilitzar conjuntament i que una empresa pugui integrar en els seus propis processos. Hauria d'ajudar les persones a veure què tenen, coordinar-se quan hagin d'actuar i tenir cura de les claus i les còpies de seguretat que fan possible l'autocustòdia.

El 2027 volem continuar avançant cap a aquesta visió fent més clares les tasques quotidianes, reforçant les eines per tenir cura de les claus a llarg termini i col·laborar, i desenvolupant fluxos de treball pràctics per a les organitzacions. També volem que Bitcoin-Safe arribi a més persones en les seves pròpies llengües. Són orientacions per al camí, no promeses de funcions o dates concretes; la teva experiència i els teus comentaris ajudaran a donar forma al que vindrà.

## Desenvolupat obertament, amb el suport de tothom

El programari lliure i de codi obert necessita més que bones intencions per perdurar. Necessita temps per al desenvolupament, la revisió, el manteniment, les traduccions i la feina pacient d'ajudar les persones. Els connectors de pagament i la consultoria formen part del nostre esforç per fer sostenible aquesta feina i, alhora, mantenir accessibles Bitcoin-Safe i les seves eines bàsiques d'autocustòdia.

Hi ha moltes maneres de participar-hi: ajuda algú a començar, [explica'ns què es podria millorar](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [informa d'un error](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [millora una traducció](https://hosted.weblate.org/engage/bitcoin-safe/), o [dona suport al projecte]({{< ref-fallback "donate" >}}). Cada contribució ajuda a fer possible el capítol següent.

Gràcies a tothom qui ha provat, traduït, contribuït, fet donacions i compartit Bitcoin-Safe. Fem que l'autocustòdia sigui una mica més accessible, plegats.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Preparat per explorar Bitcoin-Safe 2.5.0?</h2>
  <p class="mb-3">Prova el nou tauler i descobreix les eines que s'adapten al teu propi camí cap a l'emmagatzematge en fred.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Descarrega Bitcoin-Safe</a>
</div>
