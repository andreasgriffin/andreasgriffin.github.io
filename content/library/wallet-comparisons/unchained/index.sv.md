---
title: "Jämförelse mellan Bitcoin-Safe och Unchained"
description: "Jämför Bitcoin-Safe och Unchained när det gäller multisig-konfiguration, integritet, återställning och kostnad."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| Konfiguration med en signatur | [Installationsguide]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | Introduktion med fokus på multisig |
| Konfiguration och tester för multisig | [Tester för att ta emot och skicka till sig själv]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [Installationsguide](https://diy.unchained.com/build-a-vault); testerna är inte verifierade |
| Personlig hjälp | Guider; ordna hjälp på egen hand | Conciergesupport finns |
| Leverantören innehar en nyckel | Nej; du väljer nyckelinnehavare | Ja; en valvnyckel |
| Spendera utan leverantören | Ja; valda signerare uppfyller tröskelvärdet | Ja; kunden innehar två nycklar |
| Privat synkronisering | [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); inga Electrum-förfrågningar | Leverantören får publika nycklar |
| Privat synkronisering som standard | [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | Synkroniseringsmetoden är inte verifierad |
| Integritet | Inget förvaringskonto krävs | Konto, ID-handling och publika nycklar |
| Kostnad | Gratis programvara; hårdvara kostar extra | Betalt valv; concierge kostar extra |
| Arv | [Utskrivbar översikt]({{< ref-fallback "library/inheritance-export" >}}); ingen hanterad tjänst | [Arvsprotokoll](https://help.unchained.com/unchained-inheritance-materials) |
| Återställningsinformation | [Descriptor-PDF]({{< ref-fallback "library/pdf-export" >}}) och [arvsöversikt]({{< ref-fallback "library/inheritance-export" >}}) | Konfigurationsfil och [Caravan](https://help.unchained.com/what-is-caravan) |
| Öppen källkod | [Öppen källkod](https://github.com/andreasgriffin/bitcoin-safe) | Driftad plattform; [Caravan](https://help.unchained.com/what-is-caravan) har öppen källkod |
| Signerade utgåvor | [Signerade utgåvor]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Driftad tjänst |
| Reproducerbara byggen | [Linux; Windows (signaturen borttagen)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS omfattas inte | — Driftad tjänst |
| Oberoende verifiering | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Driftad tjänst |
{ .table .table-striped .align-middle }

</div>

[Se alla plånboksjämförelser]({{< ref-fallback "library/wallet-comparisons" >}})
