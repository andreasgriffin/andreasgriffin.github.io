---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0: la release Proof-of-Keys"
date: "2026-12-30"
draft: false
description: "Una dashboard del wallet più chiara, pagamenti più semplici, nuovi modi per proteggere le chiavi e una visione per l'autocustodia di Bitcoin nel 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Annuncio della release</p>
    <h2 class="display-6 mb-3">Una visione più chiara dei tuoi Bitcoin. Una visione più ampia per l'autocustodia.</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0 rende un po' più naturali le operazioni quotidiane con il wallet. Ci avvicina anche a un futuro in cui singoli individui, famiglie e aziende possano gestire il proprio cold storage con sicurezza.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Scarica Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Scopri la release</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Una nuova prospettiva sul wallet</h2><p class="mb-0">Una dashboard riprogettata e un flusso di invio più semplice mettono in primo piano ciò che ti serve.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Strumenti che crescono con te</h2><p class="mb-0">Plugin gratuiti per l'autocustodia e strumenti aziendali a pagamento supportano diversi modi di usare Bitcoin.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Uno sguardo al 2027</h2><p class="mb-0">Una casa a lungo termine per il cold storage, sviluppata apertamente e sostenuta dalla sua community.</p></div></div></a></div>
</div>

## Un wallet che ti fa sentire a casa {#dashboard}

Il cold storage è pensato per il lungo periodo, ma dovresti sentirti a casa ogni volta che apri il wallet. La dashboard riprogettata riunisce saldo, cronologia e indirizzi di ricezione in una vista più chiara. Le categorie danno un contesto a questi numeri: un obiettivo di risparmio familiare e una riserva aziendale possono avere ciascuno il proprio spazio.

![La dashboard riprogettata del wallet Bitcoin-Safe, con grafico del saldo, categorie, indirizzi di ricezione e cronologia delle transazioni](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Anche l'invio è diventato più semplice. Scegli le categorie di spesa direttamente nella schermata Send e lascia chiuso il pannello degli input per un flusso di pagamento essenziale. Quando vuoi selezionare singole monete, espandilo per scegliere gli UTXO nel dettaglio. Anche gli elenchi dei wallet, le ricerche degli indirizzi e i controlli delle categorie sono più veloci.

## Sono i piccoli dettagli a fare la differenza

Una scansione più fluida o un backup più chiaro possono sembrare miglioramenti modesti, ma sono proprio questi dettagli a rendere l'autocustodia più comoda nella pratica.

- **Scansione QR migliorata:** nei test, il tasso di rilevamento è passato dal 25% al 46%, mentre l'utilizzo della CPU è diminuito del 44%.
- **Più opzioni hardware:** [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) e [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}) sono ora supportati. Dal menu del signer puoi anche controllare il firmware e gli aggiornamenti disponibili.
- **Un [foglio di backup PDF riprogettato]({{< ref-fallback "library/pdf-export" >}}):** un foglio aggiornato con le informazioni che potrebbero servirti per recuperare un wallet. Si affianca all'[esportazione per l'eredità]({{< ref-fallback "library/inheritance-export" >}}), che aiuta gli eredi a comprendere i tuoi wallet, e all'[attestazione del saldo]({{< ref-fallback "library/balance-statement" >}}), che offre una panoramica PDF del tuo saldo.
- **Un modo più semplice per installare su macOS:** [Homebrew]({{< ref-fallback "download" >}}#macos) offre, accanto alle opzioni di download già disponibili, un'installazione semplice di Bitcoin-Safe con un solo comando.

## Una cassetta degli attrezzi per il tuo modo di usare Bitcoin {#plugins}

Nella [versione 2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}) abbiamo introdotto le basi per i plugin. Quelle basi stanno diventando una cassetta degli attrezzi: conserva le funzioni che ti sono utili e lascia che Bitcoin-Safe si adatti all’evolversi delle tue esigenze.

Per l’autocustodia quotidiana, i plugin gratuiti includono [Key Health]({{< ref-fallback "plugins/key-health" >}}), che ti aiuta a monitorare l’attività dei signer e a verificare che un dispositivo sia in grado di firmare, e [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), che consente ai dispositivi attendibili di condividere etichette, messaggi e transazioni per firmare in modo collaborativo. [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) offre un altro modo per esplorare la cronologia delle tue monete.

Anche le aziende e chi ha flussi di lavoro più articolati possono scegliere plugin a pagamento. [Schedule]({{< ref-fallback "plugins/schedule" >}}) aiuta a organizzare pagamenti singoli o ricorrenti; quando un pagamento è in scadenza, sei tu a esaminarlo, firmarlo e trasmetterlo. [Notifications]({{< ref-fallback "plugins/notifications" >}}) può inviare notifiche selezionate del wallet e dell’app a canali come email, calendari, Nostr o webhook. Insieme, aiutano a integrare Bitcoin nella routine di lavoro lasciandoti sempre il controllo.

## Un confronto con una persona, quando serve

L'autocustodia può far nascere domande che meritano più di un'altra scheda del browser. Abbiamo introdotto un servizio di [consulting]({{< ref-fallback "consulting" >}}) per offrire consulenza individuale su Bitcoin, sicurezza dei wallet e Bitcoin-Safe, sia a chi è agli inizi sia a chi sta valutando una configurazione multisig più avanzata.

## La strada da percorrere: 2027 e oltre {#vision}

La nostra visione è fare di Bitcoin-Safe un punto centrale per gestire il cold storage: uno strumento comprensibile per una persona, utilizzabile insieme da una famiglia e integrabile nei processi di un'azienda. Dovrebbe aiutare a vedere ciò che si possiede, coordinarsi quando è necessario agire e prendersi cura delle chiavi e dei backup che rendono possibile l'autocustodia.

Nel 2027 vogliamo continuare a perseguire questa visione rendendo più chiare le attività quotidiane, rafforzando gli strumenti per la gestione a lungo termine delle chiavi e la collaborazione e sviluppando flussi di lavoro pratici per le organizzazioni. Vogliamo anche far arrivare Bitcoin-Safe a più persone nelle loro lingue. Sono direzioni di sviluppo, non promesse relative a funzioni o date specifiche: la tua esperienza e il tuo feedback contribuiranno a definire i prossimi passi.

## Sviluppato apertamente, sostenuto insieme

Per durare, il software libero e open source ha bisogno di più delle buone intenzioni. Servono tempo per lo sviluppo, la revisione, la manutenzione, le traduzioni e il lavoro paziente di assistenza alle persone. I plugin a pagamento e la consulenza fanno parte del nostro impegno per rendere sostenibile questo lavoro, mantenendo al contempo accessibili Bitcoin-Safe e i suoi strumenti fondamentali per l'autocustodia.

Ci sono molti modi per contribuire: aiutare qualcuno a iniziare, [dirci cosa si potrebbe migliorare](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [segnalare un bug](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [migliorare una traduzione](https://hosted.weblate.org/engage/bitcoin-safe/), oppure [sostenere il progetto]({{< ref-fallback "donate" >}}) . Ogni contributo aiuta a rendere possibile il prossimo capitolo.

Grazie a tutte le persone che hanno testato, tradotto, contribuito, donato e condiviso Bitcoin-Safe. Continuiamo insieme a rendere l'autocustodia un po' più accessibile.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Pronto a scoprire Bitcoin-Safe 2.5.0?</h2>
  <p class="mb-3">Prova la nuova dashboard e scopri gli strumenti più adatti al tuo percorso nel cold storage.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Scarica Bitcoin-Safe</a>
</div>
