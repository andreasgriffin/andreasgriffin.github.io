---
title: "Porównanie Bitcoin-Safe i Wasabi Wallet"
description: "Porównaj Bitcoin-Safe i Wasabi Wallet pod względem konfiguracji portfela, bezpieczeństwa i obsługiwanych funkcji."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Funkcja | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| Konfiguracja pojedynczego podpisu | ✅ [Kreator konfiguracji]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Konfiguracja portfela i sprzętu |
| Konfiguracja i testy multisig | ✅ [Testy odbierania i wysyłania do siebie]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ Brak natywnego multisig |
| Przechowywanie kluczy | ✅ [Sprzętowe urządzenie podpisujące]({{< ref-fallback "library/hardware-signer-only" >}}) jest wymagane w sieci głównej | 🟡 Sprzęt lub gorące klucze do CoinJoin |
| Obsługa sprzętu | ✅ [Wielu producentów]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); tylko USB |
| PDF kopii zapasowej multisig | ✅ [Deskryptor do wydruku]({{< ref-fallback "library/pdf-export" >}}) | — Brak natywnego multisig |
| Prywatna synchronizacja | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}); brak zapytań Electrum | ✅ [Filtry kompaktowe](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| Prywatna synchronizacja domyślnie | ✅ [Filtry kompaktowe]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ Filtry kompaktowe |
| CoinJoin | ❌ Nie zawarto | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin z kluczem sprzętowym | — Brak CoinJoin | ❌ [Wymagane gorące klucze](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Wtyczki | ✅ [Wtyczki]({{< ref-fallback "plugins" >}}) | ❓ Nieudokumentowane |
| Otwarte oprogramowanie | ✅ [Otwarte oprogramowanie](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Otwarte oprogramowanie |
| Podpisane wydania | ✅ [Podpisane wydania]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Niezweryfikowane |
| Powtarzalne kompilacje | 🟡 [Linux; Windows (podpis usunięty); macOS nieobjęty]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [Instrukcje kompilacji](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| Niezależna weryfikacja | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): mieszane wyniki |
{ .table .table-striped .align-middle }

</div>

[Zobacz wszystkie porównania portfeli]({{< ref-fallback "library/wallet-comparisons" >}})
