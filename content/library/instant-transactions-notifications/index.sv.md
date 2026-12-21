---
aliases:
  - "/sv/knowledge/instant-transactions-notifications/"
title: "Omedelbara transaktionsmeddelanden"
description: "Hur Bitcoin-Safe tar emot omedelbara transaktionsmeddelanden"
draft: false
bucket: features
images: ["logo.png" ]
keywords: [
  "secure Bitcoin wallet for families",
  "bitcoin",
  "bitcoin saving",
  "hardware signer",
  "Bitcoin Custodians",
  "Financial Advisors",
  "bitcoin wallet",
  "trezor",
  "usa bitcoin",
  "BTC",
  "HODL",
  "BitcoinSecurity",
  "Instant transaction notifications"
]

# embedding videos can be done with
# {{< youtube-embed link="https://www.youtube.com/watch?v=dbSmQmt0uDI" >}}
# or the list will be rendered below the content
# videos:
#   - "https://www.youtube.com/watch?v=GykmXP6Z1zM"
weight: 0
---



![Bitcoin-Safe logo](logo.png)
{ .img-fluid .mb-5 .float-end style="max-width: 300px;" }


### {{< page-title >}}




**Bitcoin-Safe** (från version **1.5.0**) stöder omedelbar avisering av inkommande Bitcoin-transaktioner som är relevanta för din plånbok. Så här fungerar det under huven:




##### 1. 📡 Lyssnar på Bitcoin P2P-nätverket

Bitcoin-Safe ansluter direkt till en eller flera **Bitcoin Core-noder**, som deltar i det globala **peer-to-peer (P2P)**-nätverket. Dessa noder utbyter kontinuerligt nyligen utsända transaktioner avsedda att inkluderas i **mempool**.

Bitcoin-Safe lyssnar passivt på dessa sändningsmeddelanden och kontrollerar om:

* någon transaktion involverar **adresser** eller **UTXOs** från din plånbok.

✅ ** Bevarande av sekretess**
Denna metod är ** helt privat**. Det avslöjar inte ** något ** om din plånbok för omvärlden.
Bitcoin-Safe beter sig precis som en vanlig Bitcoin Core-nod: den lyssnar bara på offentlig P2P-trafik – utan tillkännager eller begär något specifikt för din plånbok.



##### 2. 🧠 Matchning hittad — Vad händer härnäst?

Om en matchande transaktion hittas kommer Bitcoin-Safe att reagera olika beroende på vilken backend du använder:

###### Alternativ A: ⚡ Electrum eller Esplora Backend

* Bitcoin-Safe kommer att **utlösa en bakgrundssynkronisering** för att hämta hela transaktions- och plånbokstillståndet från servern.

###### Alternativ B: 🔍 Kompakta blockfilter (neutrinoläge)

* Plånboken kommer ** direkt att lägga till den obekräftade transaktionen** till din lokala plånboksdata - ingen ytterligare sökning behövs.



#### ⚙️ Opt-in/opt-out-beteende

För att respektera användarpreferenser och sekretessinställningar:

* 🔒 **För befintliga användare** som uppgraderar till version 1.5.0 eller senare är den här funktionen **opt-in som standard** - du kan aktivera den manuellt i nätverksinställningarna.
* 🚀 För nya användare är den här funktionen aktiverad som standard. Användare kan välja bort. Det bevarar integriteten och hjälper till att spåra plånboksaktivitet i realtid.

Du förblir i full kontroll och kan växla den här funktionen när som helst.



![Skärmbild för meddelandeinställningar](config.png)
{ .img-fluid .mb-5 }


#### ⚠️ Endast bekräftade transaktioner kan litas på

Bitcoin-Safe kan inte validera att en sändningstransaktion är giltig. En angripare, särskilt en som kontrollerar både din Electrum-server och Bitcoin-noden du är ansluten till, kan:

* Skapa en falsk transaktion som involverar din adress
* Sänd den för att utlösa en plånboksavisering
* Se till att den aldrig bekräftar, eftersom den är **ogiltig** eller ** i konflikt med konsensusregler**





#### ✅ Sammanfattning

Från version **1.5.0** stöder Bitcoin-Safe omedelbara transaktionsmeddelanden genom:

* Lyssnar passivt på P2P Bitcoin-nätverket (som Bitcoin Core)
* Matchande transaktioner som involverar din plånboks **-adresser** eller **UTXOs**
* Hämtar alla detaljer via Electrum/Esplora eller lägger till direkt via kompakta blockfilter
* Avslöjar aldrig några plånboksdata för omvärlden
