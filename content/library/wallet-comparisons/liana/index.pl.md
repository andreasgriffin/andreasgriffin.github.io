---
title: "Bitcoin-Safe vs Liana"
description: "Porównaj Bitcoin-Safe i Liana pod względem konfiguracji portfela, bezpieczeństwa i obsługiwanych funkcji."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| Funkcja | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| Konfiguracja z jednym podpisem | ✅ [Kreator konfiguracji]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Konfiguracja portfela |
| Konfiguracja multisig i testy | ✅ [Testy odbierania i wysyłania do siebie]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Konfiguracja zasad; testy niezweryfikowane |
| Przechowywanie kluczy | ✅ [Sprzętowe urządzenie do podpisywania]({{< ref-fallback "library/hardware-signer-only" >}}) wymagane w sieci głównej | 🟡 Klucze sprzętowe lub programowe |
| Obsługa sprzętu | ✅ [Wielu producentów]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Urządzenia zgodne z Miniscript |
| PDF kopii zapasowej multisig | ✅ [Deskryptor do wydruku]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Zaszyfrowany plik deskryptora |
| Miniscript | ❌ Brak natywnych zasad | ✅ [Zasady wydawania środków](https://lianawallet.com/) |
| Odzyskiwanie z blokadą czasową | ❌ Tylko przegląd dziedziczenia | ✅ Ścieżki odzyskiwania |
| Prywatna synchronizacja | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}); brak zapytań Electrum | 🟡 Własny węzeł; inne backendy opcjonalne |
| Prywatna synchronizacja domyślnie | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Niezweryfikowano |
| Wtyczki | ✅ [Wtyczki]({{< ref-fallback "plugins" >}}) | ❓ Nieudokumentowano |
| Otwarte oprogramowanie | ✅ [Otwarte oprogramowanie](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Otwarte oprogramowanie](https://github.com/wizardsardine/liana) |
| Podpisane wydania | ✅ [Podpisane wydania]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Podpisane sumy kontrolne](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Powtarzalne kompilacje | 🟡 [Linux; Windows (podpis usunięty)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nieobjęty | 🟡 [Kompilacje dla Linux](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Niepodpisane wersje Windows i macOS |
| Niezależna weryfikacja | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[Zobacz wszystkie porównania portfeli]({{< ref-fallback "library/wallet-comparisons" >}})
