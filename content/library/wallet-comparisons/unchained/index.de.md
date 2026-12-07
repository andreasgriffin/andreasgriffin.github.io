---
title: "Bitcoin-Safe vs. Unchained im Vergleich"
description: "Vergleiche Bitcoin-Safe und Unchained hinsichtlich Multisig-Einrichtung, Privatsphäre, Wiederherstellung und Kosten."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| Einzelsignatur-Einrichtung | [Einrichtungsassistent]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | Multisig-orientierter Einstieg |
| Multisig-Einrichtung und Tests | [Empfangs- und Selbstsendetests]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [Einrichtungsanleitung](https://diy.unchained.com/build-a-vault); Tests nicht verifiziert |
| Persönliche Unterstützung | Anleitungen; Hilfe selbst organisieren | Concierge-Support verfügbar |
| Anbieter hält einen Schlüssel | Nein; du wählst die Schlüsselinhaber | Ja; ein Tresorschlüssel |
| Ohne Anbieter ausgeben | Ja; die ausgewählten Unterzeichner erfüllen den Schwellenwert | Ja; der Kunde hält zwei Schlüssel |
| Private Synchronisierung | [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); keine Electrum-Abfragen | Anbieter erhält öffentliche Schlüssel |
| Private Synchronisierung standardmäßig | [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | Synchronisierungsmethode nicht verifiziert |
| Privatsphäre | Kein Verwahrkonto erforderlich | Konto, Ausweis und öffentliche Schlüssel |
| Kosten | Kostenlose Software; Hardware kostet extra | Kostenpflichtiger Tresor; Concierge kostet extra |
| Vererbung | [Druckbare Übersicht]({{< ref-fallback "library/inheritance-export" >}}); kein verwalteter Dienst | [Vererbungsprotokoll](https://help.unchained.com/unchained-inheritance-materials) |
| Wiederherstellungsinformationen | [Descriptor-PDF]({{< ref-fallback "library/pdf-export" >}}) und [Vererbungsübersicht]({{< ref-fallback "library/inheritance-export" >}}) | Konfigurationsdatei und [Caravan](https://help.unchained.com/what-is-caravan) |
| Open Source | [Open Source](https://github.com/andreasgriffin/bitcoin-safe) | Gehostete Plattform; [Caravan](https://help.unchained.com/what-is-caravan) ist Open Source |
| Signierte Releases | [Signierte Releases]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Gehosteter Dienst |
| Reproduzierbare Builds | [Linux; Windows (Signatur entfernt)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nicht abgedeckt | — Gehosteter Dienst |
| Unabhängige Überprüfung | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Gehosteter Dienst |
{ .table .table-striped .align-middle }

</div>

[Alle Wallet-Vergleiche ansehen]({{< ref-fallback "library/wallet-comparisons" >}})
