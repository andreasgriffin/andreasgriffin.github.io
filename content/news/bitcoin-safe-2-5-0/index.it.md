---
title: "Bitcoin-Safe 2.5.0: il rilascio della Proof-of-Keys"
date: "2026-12-30"
draft: false
description: "Una dashboard del portafoglio più chiara, pagamenti più semplici, nuovi modi di custodire le tue chiavi e una visione per l'autocustodia di Bitcoin nel 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
<p class="text-uppercase text-muted fw-semibold mb-2">Annuncio di rilascio</p>
<h2 class="display-6 mb-3">Una visione più chiara del tuo Bitcoin. Una visione più ampia per l’autocustodia.</h2>
<p class="lead mb-4">Bitcoin-Safe 2.5.0 rende le attività quotidiane del portafoglio un po' più naturali. Ci avvicina inoltre a un luogo in cui individui, famiglie e aziende possono gestire le proprie celle frigorifere in tutta sicurezza.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
<a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Scarica Bitcoin-Safe</a>
<a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Esplora la versione</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
<div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Una nuova visione del tuo portafoglio</h2><p class="mb-0">Una dashboard riprogettata e un flusso di invio più semplice mettono a fuoco ciò di cui hai bisogno.</p></div></div></a></div>
<div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Strumenti che crescono con te</h2><p class="mb-0">Plugin gratuiti di autocustodia e strumenti aziendali a pagamento supportano diversi modi di utilizzare Bitcoin.</p></div></div></a></div>
<div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Guardando al 2027</h2><p class="mb-0">Una casa a lungo termine per celle frigorifere, costruita all'aperto e sostenuta dalla sua comunità.</p></div></div></a></div>
</div>

## Un portafoglio che ti fa sentire a casa{#dashboard}

La conservazione a freddo è progettata per il lungo termine, ma dovresti comunque sentirti a casa ogni volta che apri il portafoglio. La dashboard riprogettata riunisce il saldo, la cronologia e gli indirizzi di ricezione in una visualizzazione più chiara. Le categorie aiutano a dare contesto a questi numeri: un obiettivo di risparmio familiare e una riserva aziendale possono avere ciascuno il proprio posto nel quadro.

![Il dashboard riprogettato del portafoglio Bitcoin-Safe che mostra un grafico del saldo, categorie, indirizzi di ricezione e cronologia delle transazioni](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Anche l'invio è diventato più semplice. Scegli le categorie di spesa direttamente nella schermata Invia e lascia il pannello di input compresso quando desideri un flusso di pagamento pulito. Quando vuoi scegliere singole monete, espandila per una selezione UTXO dettagliata. Anche gli elenchi di portafogli, le ricerche di indirizzi e i controlli delle categorie sono più veloci.

## Le piccole cose si sommano

Una scansione più fluida o un backup più chiaro potrebbero non sembrare drammatici, ma questi sono i momenti che rendono la custodia personale più confortevole nella pratica.

-**Migliore scansione QR: il rilevamento di**è migliorato dal 25% al ​​46% nei test, mentre l'utilizzo della CPU è diminuito del 44%.
-**Più scelte hardware:**[Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}})e[Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}})sono ora supportati. Puoi anche controllare il firmware del firmatario e gli aggiornamenti disponibili dal menu del firmatario.
-**Un foglio di backup PDF[riprogettato]({{< ref-fallback "library/pdf-export" >}}):**un foglio aggiornato per le informazioni che potrebbero essere necessarie durante il ripristino di un portafoglio. Si integra con l'esportazione dell'eredità[]({{< ref-fallback "library/inheritance-export" >}}), che aiuta gli eredi a comprendere i tuoi portafogli, e con l'estratto conto del saldo[]({{< ref-fallback "library/balance-statement" >}}), che fornisce una panoramica in formato PDF del tuo saldo.
-**Un modo più semplice per installare su macOS:**[Homebrew]({{< ref-fallback "download" >}}#macos)offre un'installazione semplice e con un solo comando di Bitcoin-Safe insieme alle opzioni di download esistenti.

## Una cassetta degli attrezzi per il modo in cui utilizzi Bitcoin{#plugins}

In[2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}})abbiamo introdotto le basi per i plugin. Queste fondamenta stanno diventando una cassetta degli attrezzi: mantieni le funzionalità che ti aiutano e lascia che Bitcoin-Safe si adatti al cambiamento delle tue esigenze.

Per l'autocustodia quotidiana, i plug-in gratuiti includono[Key Health]({{< ref-fallback "plugins/key-health" >}}), che ti aiuta a tenere traccia dell'attività del firmatario e verificare che un dispositivo possa firmare, e[Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), che aiuta i dispositivi attendibili a condividere etichette, messaggi e transazioni per la firma collaborativa.[Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}})offre un altro modo per esplorare la storia delle tue monete.

Le aziende e le persone con flussi di lavoro più coinvolti possono anche scegliere plugin a pagamento.[Pianificazione]({{< ref-fallback "plugins/schedule" >}})aiuta a organizzare pagamenti una tantum o ricorrenti; quando un pagamento è dovuto, lo rivedi, lo firmi e lo trasmetti tu stesso.  Notifiche[]({{< ref-fallback "plugins/notifications" >}})può inviare avvisi selezionati su portafogli e app a canali come e-mail, calendari, Nostr o webhook. Insieme, aiutano a rendere Bitcoin parte di una routine lavorativa mantenendoti sotto controllo.

## Una conversazione umana quando ne hai bisogno

L'autocustodia può sollevare domande che meritano più di un'altra scheda del browser. Abbiamo introdotto la consulenza[]({{< ref-fallback "consulting" >}})per una guida personale e individuale su Bitcoin, sicurezza del portafoglio e Bitcoin-Safe, sia che tu stia iniziando o pensando a una configurazione multisig più avanzata.

## La strada da percorrere: 2027 e oltre{#vision}

La nostra visione è che Bitcoin-Safe diventi un luogo centrale per la gestione delle celle frigorifere: uno strumento che un individuo possa comprendere, una famiglia possa utilizzare insieme e un'azienda possa adattarsi ai propri processi. Dovrebbe aiutare le persone a vedere ciò che hanno, a coordinarsi quando devono agire e a prendersi cura delle chiavi e dei backup che rendono possibile l’autocustodia.

Nel 2027, vogliamo continuare a muoverci verso questa visione rendendo più chiare le attività quotidiane, rafforzando gli strumenti per l’assistenza e la collaborazione a lungo termine e sviluppando flussi di lavoro pratici per le organizzazioni. Vogliamo anche che Bitcoin-Safe raggiunga più persone nella loro lingua. Queste sono indicazioni di viaggio, non promesse di particolari caratteristiche o date; la tua esperienza e il tuo feedback contribuiranno a dare forma a ciò che verrà dopo.

## Costruito all'aperto, supportato insieme

Il software libero e open source ha bisogno di qualcosa di più delle buone intenzioni per durare. Ha bisogno di tempo per lo sviluppo, la revisione, la manutenzione, le traduzioni e il paziente lavoro di aiutare le persone. I plugin a pagamento e la consulenza fanno parte del nostro impegno per rendere questo lavoro sostenibile mantenendo accessibili Bitcoin-Safe e i suoi principali strumenti di autocustodia.

Ci sono molti modi per partecipare a questo lavoro: aiutare qualcuno a iniziare,[dirci cosa potrebbe essere migliore](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem),[segnalare un bug](https://github.com/andreasgriffin/bitcoin-safe/issues/new),[migliorare una traduzione](https://hosted.weblate.org/engage/bitcoin-safe/)o[supportare il progetto]({{< ref-fallback "donate" >}}). Ogni contributo aiuta a rendere possibile il capitolo successivo.

Grazie a tutti coloro che hanno testato, tradotto, contribuito, donato e condiviso Bitcoin-Safe. Ecco come rendere la custodia personale un po' più accessibile, insieme.

<div class="alert alert-primary text-start my-5" role="alert">
<h2 class="h4 mb-2">Pronti per esplorare Bitcoin-Safe 2.5.0?</h2>
<p class="mb-3">Fai un giro con il nuovo dashboard e scopri gli strumenti adatti al tuo percorso nella conservazione a freddo.</p>
<a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Scarica Bitcoin-Safe</a>
</div>
