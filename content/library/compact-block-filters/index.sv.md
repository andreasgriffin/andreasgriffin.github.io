---
aliases:
  - "/sv/knowledge/compact-block-filters/"
title: "Kompakta blockfilter"
description: "Kompakta blockfilter låter Bitcoin-Safe synkronisera privat utan att utsätta din plånbok för en Electrum-server."
draft: false
bucket: features
tags: ["Featured"]
images: ["logo.jpg" ]
keywords:
  - "Bitcoin-Safe"
  - "compact block filters"
  - "CBF"
  - "electrum"
  - "privacy"
  - "Bitcoin wallet"
  - "Bitcoin Core"
  - "BDK"
weight: 100
---

# {{< page-title >}} {.h2}

**Compact Block Filters (CBF)** låter [Bitcoin-Safe]({{< ref-fallback "/" >}}) skanna blockkedjan utan att fråga en Electrum-server vilka adresser som tillhör dig.

![Bitcoin-Safe laddar ner kompakta blockfilter från flera slumpmässiga Bitcoin Core-peers.](logo.jpg)
{ .img-fluid .float-end .ms-4 .mb-3 style="max-width: 260px;" }

Istället för att fråga en central server laddar Bitcoin-Safe ner ett litet filter för varje block från slumpmässiga Bitcoin Core-kamrater. Din plånbok kontrollerar dessa filter lokalt och laddar bara ner hela block när det behövs.

### CBF vs Electrum

<div class="table-responsive mb-4">
  <table class="table table-striped align-middle">
    <thead>
      <tr>
        <th scope="col">Särdrag</th>
        <th scope="col">Kompakta blockfilter</th>
        <th scope="col">Electrum server</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Privatliv</th>
        <td><span class="text-success fw-semibold">Bra</span> - Plånboksdata förblir lokal</td>
        <td><span class="text-danger fw-semibold">Dålig</span> - Server kan lära sig dina adresser och historik</td>
      </tr>
      <tr>
        <th scope="row">Datakälla</th>
        <td><span class="text-success fw-semibold">Bra</span> - Slumpmässiga Bitcoin Core-kamrater</td>
        <td><span class="text-warning fw-semibold">Neutral</span> - En vald server</td>
      </tr>
      <tr>
        <th scope="row">Inledande synkronisering</th>
        <td><span class="text-warning fw-semibold">Neutral</span> – Oftast långsammare</td>
        <td><span class="text-success fw-semibold">Bra</span> – Oftast snabbare</td>
      </tr>
      <tr>
        <th scope="row">Pågående synkronisering</th>
        <td><span class="text-success fw-semibold">Bra</span> - Mycket snabbt efter första synkroniseringen</td>
        <td><span class="text-success fw-semibold">Bra</span> - Oftast snabbt</td>
      </tr>
      <tr>
        <th scope="row">Bäst för</th>
        <td><span class="text-success fw-semibold">Bra</span> - Integritetsfokuserade användare</td>
        <td><span class="text-success fw-semibold">Bra</span> - Snabbaste installation och återställning</td>
      </tr>
    </tbody>
  </table>
</div>

### Varför använda CBF

- Bättre integritet: din plånbok frågar aldrig en server om dina adresser.
- Ingen pålitlig indexerare: Bitcoin-Safe pratar direkt med Bitcoin-nätverket.
- Lättviktssynkronisering: filtren är små, så du behöver inte hela blockkedjan.

### Vad du kan förvänta dig

- Återställning av ny plånbok eller plånbok: tar vanligtvis **5 till 30 minuter ** för den första synkroniseringen.
- Redan synkroniserad plånbok: brukar fånga upp ** väldigt snabbt**, ofta på ** under 30 sekunder**.
- Byte från Electrum till CBF: vanligtvis även ** under 30 sekunder**.

Du kan välja hur många peers Bitcoin-Safe ansluter till. Fler kamrater förbättrar redundansen, men ökar vanligtvis bandbreddsanvändningen och synkroniseringstiden. Standard är **2** peers.

### Obekräftade transaktioner

CBF täcker endast ** bekräftade block**. För att även få varningar för inkommande obekräftade betalningar, lämna [Omedelbara transaktionsmeddelanden]({{< ref-fallback "library/instant-transactions-notifications/" >}}) aktiverat, vilket är standard.

### Teknisk anmärkning

Kompakta blockfilter definieras i [BIP158](https://bips.dev/158/). Bitcoin-Safe använder öppen källkod [Kyoto kompakt blockfiltermodul för BDK](https://github.com/2140-dev/kyoto).

Du kan också använda din egen Bitcoin Core-nod som en första peer i inställningarna för _Bitcoin nätverksövervakning_.

![Initial nodinställning]({{< page-resource-url "inital-node.png" >}})
{ .img-fluid .mb-5   style="max-width: 414px;" }
