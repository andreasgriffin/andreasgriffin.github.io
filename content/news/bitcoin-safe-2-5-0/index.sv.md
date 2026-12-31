---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0: Proof-of-Keys-versionen"
date: "2026-12-30"
draft: false
description: "En tydligare plånboksöversikt, enklare betalningar, nya sätt att ta hand om dina nycklar och en vision för egen förvaring av bitcoin 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Versionsmeddelande</p>
    <h2 class="display-6 mb-3">En tydligare bild av dina bitcoin. En större vision för egen förvaring.</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0 gör vardagliga plånboksuppgifter lite mer naturliga. Den tar oss också närmare en framtid där individer, familjer och företag tryggt kan hantera sin kallförvaring.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Hämta Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Utforska versionen</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">En ny vy över din plånbok</h2><p class="mb-0">En omarbetad översikt och ett enklare betalningsflöde lyfter fram det du behöver.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Verktyg som växer med dig</h2><p class="mb-0">Kostnadsfria pluginer för egen förvaring och betalda företagsverktyg stöder olika sätt att använda bitcoin.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Blicken mot 2027</h2><p class="mb-0">Ett långsiktigt hem för kallförvaring, utvecklat öppet och upprätthållet av gemenskapen.</p></div></div></a></div>
</div>

## En plånbok som känns som hemma {#dashboard}

Kallförvaring är utformad för lång sikt, men det ska ändå kännas hemtamt varje gång du öppnar plånboken. Den omarbetade översikten samlar ditt saldo, din historik och dina mottagaradresser på ett tydligare sätt. Kategorier ger siffrorna ett sammanhang: ett familjesparmål och en företagsreserv kan var och en få sin egen plats i vyn.

![Den omarbetade Bitcoin-Safe-plånboksöversikten med saldodiagram, kategorier, mottagaradresser och transaktionshistorik](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Det har också blivit enklare att skicka. Välj utgiftskategorier direkt på skärmen Skicka och låt inmatningspanelen vara hopfälld när du vill ha ett rent betalningsflöde. När du vill välja enskilda mynt expanderar du panelen för detaljerat UTXO-urval. Även plånbokslistor, adressökningar och kategorikontroller är snabbare.

## Små förbättringar gör stor skillnad

En smidigare skanning eller en tydligare säkerhetskopia kanske inte låter dramatiskt, men det är sådana ögonblick som gör egen förvaring bekvämare i praktiken.

- **Bättre QR-skanning:** igenkänningen förbättrades från 25 % till 46 % i tester, samtidigt som CPU-användningen minskade med 44 %.
- **Fler hårdvarualternativ:** [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) och [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}) stöds nu. Du kan även kontrollera signerarens inbyggda programvara och tillgängliga uppdateringar från signeringsmenyn.
- **Ett omarbetat [PDF-säkerhetskopieringsblad]({{< ref-fallback "library/pdf-export" >}}):** ett uppdaterat blad med information som du kan behöva när du återställer en plånbok. Det kompletterar [exporten för arvtagare]({{< ref-fallback "library/inheritance-export" >}}), som hjälper arvingar att förstå dina plånböcker, och [saldoutdraget]({{< ref-fallback "library/balance-statement" >}}), som ger en PDF-översikt över ditt saldo.
- **Enklare installation på macOS:** [Homebrew]({{< ref-fallback "download" >}}#macos) erbjuder en smidig installation av Bitcoin-Safe med ett enda kommando, utöver de befintliga nedladdningsalternativen.

## En verktygslåda för hur du använder bitcoin {#plugins}

I [2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}) introducerade vi grunden för pluginer. Den grunden håller på att bli en verktygslåda: behåll funktionerna som hjälper dig och låt Bitcoin-Safe anpassa sig när dina behov förändras.

För egen förvaring i vardagen finns kostnadsfria pluginer som [Key Health]({{< ref-fallback "plugins/key-health" >}}), som hjälper dig att hålla koll på signeraraktivitet och testa att en enhet kan signera, och [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), som låter betrodda enheter dela etiketter, meddelanden och transaktioner för gemensam signering. [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) erbjuder ytterligare ett sätt att utforska dina mynts historik.

Företag och personer med mer omfattande arbetsflöden kan också välja betalda pluginer. [Schedule]({{< ref-fallback "plugins/schedule" >}}) hjälper till att organisera engångsbetalningar eller återkommande betalningar; när en betalning förfaller granskar, signerar och skickar du själv ut transaktionen. [Notifications]({{< ref-fallback "plugins/notifications" >}}) kan skicka utvalda plånboks- och appaviseringar till kanaler som e-post, kalendrar, Nostr eller webhooks. Tillsammans hjälper de till att göra bitcoin till en del av arbetsrutinen samtidigt som du behåller kontrollen.

## Ett samtal med en människa när du behöver det

Egen förvaring kan väcka frågor som förtjänar mer än ännu en webbläsarflik. Vi har lanserat [konsultation]({{< ref-fallback "consulting" >}}) för personlig vägledning på tu man hand om bitcoin, plånbokssäkerhet och Bitcoin-Safe, oavsett om du är nybörjare eller funderar på en mer avancerad multisig-konfiguration.

## Vägen framåt: 2027 och vidare {#vision}

Vår vision är att Bitcoin-Safe ska bli en central plats för hantering av kallförvaring: ett verktyg som en individ kan förstå, som en familj kan använda tillsammans och som ett företag kan integrera i sina egna processer. Det ska hjälpa människor att se vad de har, samordna sig när de behöver agera och ta hand om nycklarna och säkerhetskopiorna som gör egen förvaring möjlig.

Under 2027 vill vi fortsätta närma oss den visionen genom att göra vardagliga uppgifter tydligare, stärka verktygen för långsiktig nyckelhantering och samarbete samt utveckla praktiska arbetsflöden för organisationer. Vi vill också att Bitcoin-Safe ska nå fler människor på deras egna språk. Det här är riktningar för resan, inte löften om specifika funktioner eller datum; dina erfarenheter och synpunkter hjälper till att forma nästa steg.

## Utvecklat öppet, med gemensamt stöd

Fri programvara med öppen källkod behöver mer än goda avsikter för att hålla över tid. Det krävs tid för utveckling, granskning, underhåll, översättningar och det tålmodiga arbetet med att hjälpa människor. Betalda pluginer och konsulttjänster är en del av vårt arbete för att göra detta hållbart, samtidigt som Bitcoin-Safe och dess grundläggande verktyg för egen förvaring förblir tillgängliga.

Det finns många sätt att bidra: hjälp någon att komma igång, [berätta vad som kan bli bättre](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [rapportera ett fel](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [förbättra en översättning](https://hosted.weblate.org/engage/bitcoin-safe/), eller [stöd projektet]({{< ref-fallback "donate" >}}). Varje bidrag hjälper till att göra nästa kapitel möjligt.

Tack till alla som har testat, översatt, bidragit, donerat och delat Bitcoin-Safe. Tillsammans gör vi egen förvaring lite mer tillgänglig.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Redo att utforska Bitcoin-Safe 2.5.0?</h2>
  <p class="mb-3">Prova den nya översikten och upptäck verktygen som passar din egen resa med kallförvaring.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Hämta Bitcoin-Safe</a>
</div>
