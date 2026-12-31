---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0: Das Proof-of-Keys-Release"
date: "2026-12-30"
draft: false
description: "Ein übersichtlicheres Wallet-Dashboard, einfachere Zahlungen, neue Möglichkeiten zur Schlüsselpflege und eine Vision für die Bitcoin-Selbstverwahrung im Jahr 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Release-Ankündigung</p>
    <h2 class="display-6 mb-3">Mehr Überblick über dein Bitcoin. Eine größere Vision für die Selbstverwahrung.</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0 macht alltägliche Wallet-Aufgaben ein Stück intuitiver. Gleichzeitig kommen wir unserem Ziel näher: Einzelpersonen, Familien und Unternehmen sollen ihre Cold-Storage-Bestände sicher und souverän verwalten können.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Bitcoin-Safe herunterladen</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Das Release entdecken</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Ein frischer Blick auf dein Wallet</h2><p class="mb-0">Ein neu gestaltetes Dashboard und ein einfacherer Sendeablauf rücken das Wesentliche in den Mittelpunkt.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Werkzeuge, die mit dir wachsen</h2><p class="mb-0">Kostenlose Self-Custody-Plugins und kostenpflichtige Business-Tools unterstützen unterschiedliche Arten, Bitcoin zu nutzen.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Blick auf 2027</h2><p class="mb-0">Ein langfristiges Zuhause für Cold Storage – offen entwickelt und von seiner Community getragen.</p></div></div></a></div>
</div>

## Ein Wallet, das sich wie ein Zuhause anfühlt {#dashboard}

Cold Storage ist auf lange Sicht ausgelegt. Trotzdem solltest du dich jedes Mal zurechtfinden, wenn du dein Wallet öffnest. Das überarbeitete Dashboard vereint deinen Kontostand, den Verlauf und Empfangsadressen in einer übersichtlicheren Ansicht. Kategorien helfen dabei, die Zahlen einzuordnen: Ein Sparziel für die Familie und eine Unternehmensreserve können jeweils ihren eigenen Platz bekommen.

![Das neu gestaltete Bitcoin-Safe-Wallet-Dashboard mit Kontostandsdiagramm, Kategorien, Empfangsadressen und Transaktionsverlauf](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Auch das Senden ist jetzt einfacher. Wähle die Ausgabekategorien direkt auf dem Sende-Bildschirm aus und lass das Eingabefeld eingeklappt, wenn du einen übersichtlichen Zahlungsablauf bevorzugst. Wenn du einzelne Coins auswählen möchtest, klappst du es auf und kannst die UTXOs detailliert auswählen. Auch Wallet-Listen, Adressabfragen und Kategorie-Steuerungen sind jetzt schneller.

## Kleine Verbesserungen mit großer Wirkung

Ein flüssigerer Scanvorgang oder ein übersichtlicheres Backup klingt vielleicht nicht spektakulär. Doch genau solche Momente machen die Selbstverwahrung im Alltag angenehmer.

- **Besseres QR-Scannen:** In Tests stieg die Erkennungsrate von 25 % auf 46 %, während die CPU-Auslastung um 44 % sank.
- **Mehr Hardware-Auswahl:** [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) und [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}) werden jetzt unterstützt. Außerdem kannst du die Firmware deines Signers und verfügbare Updates über das Signer-Menü prüfen.
- **Ein überarbeitetes [PDF-Backup-Blatt]({{< ref-fallback "library/pdf-export" >}}):** Ein aktualisiertes Blatt mit Informationen, die du bei der Wiederherstellung eines Wallets benötigen könntest. Es ergänzt den [Nachlass-Export]({{< ref-fallback "library/inheritance-export" >}}), der Erben hilft, deine Wallets zu verstehen, sowie den [Kontostandsbericht]({{< ref-fallback "library/balance-statement" >}}), der eine PDF-Übersicht deines Kontostands bereitstellt.
- **Einfachere Installation unter macOS:** [Homebrew]({{< ref-fallback "download" >}}#macos) ermöglicht eine nahtlose Installation von Bitcoin-Safe mit nur einem Befehl – zusätzlich zu den bisherigen Download-Optionen.

## Ein Werkzeugkasten für deine Art, Bitcoin zu nutzen {#plugins}

Mit [Version 2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}) haben wir die Grundlage für Plugins geschaffen. Daraus wird nun ein ganzer Werkzeugkasten: Behalte die Funktionen, die dir helfen, und lass Bitcoin-Safe sich an deine veränderten Anforderungen anpassen.

Für die alltägliche Selbstverwahrung gibt es kostenlose Plugins wie [Key Health]({{< ref-fallback "plugins/key-health" >}}). Damit behältst du die Aktivität deiner Signer im Blick und kannst testen, ob ein Gerät signieren kann. [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) ermöglicht vertrauenswürdigen Geräten, Labels, Nachrichten und Transaktionen für gemeinsames Signieren auszutauschen. [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) bietet eine weitere Möglichkeit, den Verlauf deiner Coins zu erkunden.

Unternehmen und Menschen mit komplexeren Abläufen können sich außerdem für kostenpflichtige Plugins entscheiden. [Schedule]({{< ref-fallback "plugins/schedule" >}}) hilft dabei, einmalige oder wiederkehrende Zahlungen zu organisieren. Wenn eine Zahlung fällig ist, prüfst, signierst und übermittelst du sie selbst. [Notifications]({{< ref-fallback "plugins/notifications" >}}) kann ausgewählte Wallet- und App-Benachrichtigungen an Kanäle wie E-Mail, Kalender, Nostr oder Webhooks senden. Zusammen helfen diese Plugins dabei, Bitcoin in den Arbeitsalltag zu integrieren – und behalten dabei die Kontrolle in deinen Händen.

## Ein persönliches Gespräch, wenn du eines brauchst

Selbstverwahrung kann Fragen aufwerfen, die mehr verdienen als einen weiteren geöffneten Browser-Tab. Deshalb bieten wir jetzt [Beratung]({{< ref-fallback "consulting" >}}) an: persönliche Einzelgespräche zu Bitcoin, Wallet-Sicherheit und Bitcoin-Safe – egal, ob du gerade erst anfängst oder eine anspruchsvollere Multisig-Konfiguration planst.

## Der Weg nach vorn: 2027 und darüber hinaus {#vision}

Unsere Vision ist, dass Bitcoin-Safe zu einem zentralen Ort für die Verwaltung von Cold Storage wird: ein Werkzeug, das Einzelpersonen verstehen, Familien gemeinsam nutzen und Unternehmen in ihre eigenen Abläufe integrieren können. Es soll Menschen helfen zu erkennen, was sie besitzen, notwendige Aktionen zu koordinieren und sich um die Schlüssel und Backups zu kümmern, die Selbstverwahrung erst möglich machen.

Im Jahr 2027 wollen wir dieser Vision näherkommen, indem wir alltägliche Aufgaben verständlicher gestalten, Werkzeuge für die langfristige Schlüsselpflege und Zusammenarbeit stärken und praktische Abläufe für Organisationen entwickeln. Außerdem möchten wir Bitcoin-Safe mehr Menschen in ihrer jeweiligen Sprache zugänglich machen. Das sind Richtungen für unseren weiteren Weg, keine Versprechen bestimmter Funktionen oder Termine. Deine Erfahrungen und dein Feedback helfen dabei, die nächsten Schritte zu gestalten.

## Offen entwickelt, gemeinsam unterstützt

Freie und quelloffene Software braucht mehr als gute Absichten, um langfristig bestehen zu können. Sie braucht Zeit für Entwicklung, Reviews, Wartung, Übersetzungen und die geduldige Unterstützung der Menschen, die sie nutzen. Kostenpflichtige Plugins und Beratungsangebote sind Teil unseres Ansatzes, diese Arbeit nachhaltig zu finanzieren und Bitcoin-Safe sowie seine zentralen Self-Custody-Werkzeuge weiterhin zugänglich zu halten.

Es gibt viele Möglichkeiten, Teil dieser Arbeit zu werden: Hilf jemandem beim Einstieg, [teile uns mit, was besser sein könnte](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [melde einen Fehler](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [verbessere eine Übersetzung](https://hosted.weblate.org/engage/bitcoin-safe/) oder [unterstütze das Projekt]({{< ref-fallback "donate" >}}). Jeder Beitrag hilft dabei, das nächste Kapitel möglich zu machen.

Vielen Dank an alle, die Bitcoin-Safe getestet, übersetzt, weiterentwickelt, gespendet und weiterempfohlen haben. Auf eine gemeinsam gestaltete Selbstverwahrung, die für alle ein wenig zugänglicher wird!

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Bereit, Bitcoin-Safe 2.5.0 zu entdecken?</h2>
  <p class="mb-3">Probiere das neue Dashboard aus und entdecke die Werkzeuge, die zu deinem eigenen Cold-Storage-Weg passen.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Bitcoin-Safe herunterladen</a>
</div>
