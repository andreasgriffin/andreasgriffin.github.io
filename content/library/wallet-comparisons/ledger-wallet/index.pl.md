---
title: "Porównanie Bitcoin-Safe i Ledger Wallet"
description: "Porównaj Bitcoin-Safe i Ledger Wallet pod względem konfiguracji portfela, bezpieczeństwa i obsługiwanych funkcji."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| Funkcja | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| Konfiguracja z jednym podpisem | ✅ [Kreator konfiguracji]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Konfiguracja urządzenia i konta |
| Konfiguracja i testy multisig | ✅ [Testy odbierania i wysyłania do siebie]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Wymagana aplikacja innej firmy |
| Przechowywanie kluczy | ✅ [Sprzętowe urządzenie do podpisywania]({{< ref-fallback "library/hardware-signer-only" >}}) wymagane w sieci głównej | ✅ Klucze na Ledger |
| Obsługa sprzętu | ✅ [Wielu producentów]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Urządzenia Ledger |
| PDF kopii zapasowej multisig | ✅ [Deskryptor do wydruku]({{< ref-fallback "library/pdf-export" >}}) | — Wymagana aplikacja innej firmy |
| Prywatna synchronizacja | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}); Brak zapytań Electrum | ❌ [Eksploratory Ledger](https://support.ledger.com/article/360012207759-zd); [Własny węzeł nie jest obsługiwany](https://support.ledger.com/article/360017551659-zd) |
| Domyślnie prywatna synchronizacja | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Eksploratory Ledger](https://support.ledger.com/article/360012207759-zd) |
| Wtyczki | ✅ [Wtyczki]({{< ref-fallback "plugins" >}}) | ❓ Nieudokumentowane |
| Otwarte oprogramowanie | ✅ [Otwarte oprogramowanie](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [Dostępny kod źródłowy](https://github.com/LedgerHQ/ledger-live); Licencja nie została sprawdzona |
| Podpisane wydania | ✅ [Podpisane wydania]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Niezweryfikowano |
| Powtarzalne kompilacje | 🟡 [Linux; Windows (podpis usunięty)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS nieobjęty | ❓ Niezweryfikowano |
| Niezależna weryfikacja | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Niezweryfikowano |
{ .table .table-striped .align-middle }

</div>

[Zobacz wszystkie porównania portfeli]({{< ref-fallback "library/wallet-comparisons" >}})
