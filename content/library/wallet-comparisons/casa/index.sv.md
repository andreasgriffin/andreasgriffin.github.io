---
title: "Bitcoin-Safe jämfört med Casa"
description: "Jämför Bitcoin-Safe och Casa när det gäller multisignaturkonfiguration, integritet, återställning och kostnad."
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| Konfiguration med en signatur | ✅ [Installationsguide]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| Multisignaturkonfiguration och tester | ✅ [Tester för att ta emot och skicka till sig själv]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Guidad konfiguration; tester ej verifierade |
| Personlig hjälp | 🟡 Guider; ordna hjälp på egen hand | ✅ Ingår; varierar beroende på plan |
| Leverantören innehar en nyckel | ✅ Nej; du väljer nyckelinnehavare | 🟡 Ja; återställningsnyckel |
| Spendera utan leverantören | ✅ Ja; de valda undertecknarna uppfyller tröskelvärdet | ✅ Ja, för enskilda valv |
| Privat synkronisering | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); inga Electrum-förfrågningar | ❓ Leverantören hanterar plånboksdata |
| Privat synkronisering som standard | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Synkroniseringsmetoden är inte verifierad |
| Integritet | ✅ Inget förvaringskonto krävs | 🟡 Konto- och plånboksdata delas |
| Kostnad | ✅ Gratis programvara; hårdvara kostar extra | 🟡 Betalt valv; Casa Pay är gratis |
| Arv | 🟡 [Utskrivbar översikt]({{< ref-fallback "library/inheritance-export" >}}); ingen hanterad tjänst | ✅ [Arvstjänst](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv); varierar beroende på plan |
| Återställningsinformation | ✅ [Descriptor-PDF]({{< ref-fallback "library/pdf-export" >}}) och [översikt över arv]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Självständig återställning](https://casa.io/vault) |
| Öppen källkod | ✅ [Öppen källkod](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [App med sluten källkod](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| Signerade utgåvor | ✅ [Signerade utgåvor]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Inte verifierat |
| Reproducerbara byggen | 🟡 [Linux; Windows (signaturen borttagen)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS omfattas inte | ❓ Inte verifierat |
| Oberoende verifiering | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[Se alla plånboksjämförelser]({< ref "library/wallet-comparisons" >})
