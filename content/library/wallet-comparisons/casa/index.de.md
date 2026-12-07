---
title: "Bitcoin-Safe im Vergleich zu Casa"
description: "Vergleichen Sie Bitcoin-Safe und Casa hinsichtlich Multisig-Einrichtung, Datenschutz, Wiederherstellung und Kosten."
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| Einzelsignatur-Einrichtung | ✅ [Einrichtungsassistent]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| Multisig-Einrichtung und Tests | ✅ [Tests zum Empfangen und Senden an sich selbst]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Geführte Einrichtung; Tests nicht verifiziert |
| Persönliche Unterstützung | 🟡 Anleitungen; Hilfe selbst organisieren | ✅ Inbegriffen; abhängig vom Tarif |
| Anbieter hält einen Schlüssel | ✅ Nein; Sie wählen die Schlüsselinhaber aus | 🟡 Ja; Wiederherstellungsschlüssel |
| Ohne Anbieter ausgeben | ✅ Ja; die ausgewählten Unterzeichner erfüllen den Schwellenwert | ✅ Ja, für einzelne Tresore |
| Private Synchronisierung | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); keine Electrum-Abfragen | ❓ Anbieter verarbeitet Wallet-Daten |
| Private Synchronisierung standardmäßig | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Synchronisierungsmethode nicht verifiziert |
| Datenschutz | ✅ Kein Verwahrkonto erforderlich | 🟡 Konto- und Wallet-Daten werden geteilt |
| Kosten | ✅ Kostenlose Software; Hardware kostet extra | 🟡 Kostenpflichtiger Tresor; Casa Pay kostenlos |
| Vererbung | 🟡 [Druckbare Übersicht]({{< ref-fallback "library/inheritance-export" >}}); kein verwalteter Dienst | ✅ [Vererbungsservice](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv); abhängig vom Tarif |
| Wiederherstellungsinformationen | ✅ [Descriptor-PDF]({{< ref-fallback "library/pdf-export" >}}) und [Übersicht zur Vererbung]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Souveräne Wiederherstellung](https://casa.io/vault) |
| Open Source | ✅ [Open Source](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [App mit geschlossenem Quellcode](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| Signierte Releases | ✅ [Signierte Releases]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Nicht verifiziert |
| Reproduzierbare Builds | 🟡 [Linux; Windows (Signatur entfernt)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nicht abgedeckt | ❓ Nicht verifiziert |
| Unabhängige Überprüfung | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[Alle Wallet-Vergleiche ansehen]({< ref "library/wallet-comparisons" >})
