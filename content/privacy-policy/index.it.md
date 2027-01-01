---
title: "Informativa sulla privacy"
description: "Informativa sulla privacy – App Bitcoin-Safe, Website"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/it/code-signing-policy/"
  - "/it/bitcoin-safe-privacy-policy/"
---

# Informativa sulla privacy

## App Bitcoin-Safe

Questo programma utilizza per impostazione predefinita
- i [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) per ottenere e analizzare i dati della blockchain dai peer Bitcoin, senza interrogare un server Electrum sugli indirizzi del wallet
- ottiene le informazioni sulle commissioni del mempool da [mempool.space](https://mempool.space/)

Nelle impostazioni di rete puoi configurare un tuo server Electrum, Esplora o RPC. I wallet esistenti possono mantenere le precedenti impostazioni di rete.

Quando si abilita la funzione Sync&Chat vengono utilizzati i [default relays](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) per trasmettere dati crittografati ai tuoi dispositivi fidati approvati. Puoi specificare i tuoi relay nelle impostazioni di Sync&Chat.

I peer Bitcoin e i servizi di rete possono vedere metadati di connessione come il tuo indirizzo IP. Anche i blocchi richiesti e i server o relay scelti possono influire sulla privacy.

### Metadati del portafoglio e del conto finanziario

Bitcoin-Safe memorizza lo stato del portafoglio e i relativi metadati in un database del portafoglio locale sul tuo dispositivo. A seconda dei portafogli e delle funzionalità che utilizzi, ciò può includere:

- Nomi di portafoglio e account e struttura dell'account.
- Descrittori di output, chiavi pubbliche estese (xpubs), impronte digitali principali, percorsi di derivazione e configurazione del firmatario.
- Ricevi e modifica indirizzi, ID e cronologia delle transazioni, output delle transazioni non spese (UTXO), saldi e relativo stato blockchain.
- Etichette di indirizzi e transazioni, categorie di monete, note o promemoria e altri metadati del portafoglio.
- Metadati dell'account pubblico importati dalle applicazioni di portafoglio supportate o dai file di backup del portafoglio.

Queste informazioni possono rivelare la proprietà del portafoglio, i saldi, l'attività finanziaria o le relazioni tra gli indirizzi. Possono trattarsi di informazioni finanziarie sensibili anche quando sono costituite da chiavi pubbliche o dati blockchain pubblici anziché da chiavi private o frasi di ripristino.

### Database e crittografia del portafoglio locale

Il database del portafoglio rimane sul tuo dispositivo. **Bitcoin-Safe non carica mai il database del portafoglio stesso su un sito web.** Il database non viene inviato al sito web di Bitcoin-Safe o caricato come file di database su un altro sito web.

Se imposti una password per il portafoglio, i dati del portafoglio archiviati sul tuo dispositivo verranno crittografati utilizzando quella password. Se non imposti una password per il portafoglio, questa crittografia basata su password non sarà abilitata. Mantieni al sicuro il tuo dispositivo e tutti i file o i backup del portafoglio esportati.

Il fatto che il database non venga caricato non significa che non vengano mai trasmesse informazioni relative al portafoglio individuale. Alcune connessioni di rete e funzionalità opzionali inviano richieste specifiche o messaggi crittografati, come descritto di seguito. Tali trasmissioni sono separate dal caricamento del database del portafoglio locale.

### Servizi di rete e funzionalità opzionali

- **Peer Bitcoin e informazioni sulle commissioni:** Bitcoin-Safe utilizza i peer Bitcoin per recuperare e scansionare i dati blockchain con filtri a blocchi compatti, senza interrogare un server Electrum per gli indirizzi del portafoglio per impostazione predefinita. Richiede inoltre informazioni sulle tariffe da [mempool.space](https://mempool.space/). Questi servizi possono osservare i metadati di connessione come il tuo indirizzo IP e le richieste di rete che ricevono.
- **Server personalizzati:** Se configuri un server Electrum, Esplora o RPC, Bitcoin-Safe invia a quel server le richieste necessarie per le funzioni del portafoglio che utilizzi. A seconda del server e del protocollo, l'operatore potrebbe essere in grado di vedere informazioni relative al portafoglio come indirizzi, script, ID di transazione o attività associata alla tua connessione.
- **Sincronizzazione e chat:** se abiliti Sincronizzazione e chat, Bitcoin-Safe invia messaggi di collaborazione e sincronizzazione crittografati separati ai server di inoltro configurati in modo che i dispositivi approvati possano scambiare informazioni. Questo non è un caricamento del database del portafoglio. Gli operatori di inoltro possono comunque osservare i metadati di connessione, come indirizzi IP, tempi di connessione e modelli di traffico. Puoi configurare i tuoi relè nelle impostazioni della funzione.
- **Plugin di terze parti:** ai plugin può essere concesso l'accesso alle informazioni del portafoglio, comprese etichette, indirizzi e transazioni. Un plugin può elaborare o trasmettere informazioni a cui può accedere in base alla sua funzionalità e alle pratiche del suo editore. Installa plug-in solo da editori di cui ti fidi e controlla le loro informazioni sulla privacy.
- **Importazioni ed esportazioni:** i file che scegli di importare vengono elaborati da Bitcoin-Safe per l'importazione richiesta. I file e i backup del portafoglio esportati sono copie separate e possono contenere metadati sensibili del portafoglio o dell'account; proteggerli attentamente.

Il progetto Bitcoin-Safe non controlla le pratiche sulla privacy di operatori di nodi esterni, fornitori di server, operatori di relè o editori di plug-in di terze parti. Le loro politiche e impostazioni si applicano quando utilizzi i loro servizi.

## Website

Questo sito non raccoglie dati e non installa cookie.
