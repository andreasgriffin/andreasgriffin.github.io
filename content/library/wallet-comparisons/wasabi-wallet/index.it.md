---
title: "Confronto tra Bitcoin-Safe e Wasabi Wallet"
description: "Confronta Bitcoin-Safe e Wasabi Wallet in termini di configurazione del portafoglio, sicurezza e funzionalità supportate."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Funzionalità | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| Configurazione a firma singola | ✅ [Procedura guidata di configurazione]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configurazione del portafoglio e dell'hardware |
| Configurazione e test multisig | ✅ [Test di ricezione e invio a sé stessi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ Nessun multisig nativo |
| Archiviazione delle chiavi | ✅ [Dispositivo di firma hardware]({{< ref-fallback "library/hardware-signer-only" >}}) è richiesto sulla mainnet | 🟡 Hardware o chiavi hot per CoinJoin |
| Supporto hardware | ✅ [Più produttori]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); solo USB |
| PDF di backup multisig | ✅ [Descrittore stampabile]({{< ref-fallback "library/pdf-export" >}}) | — Nessun multisig nativo |
| Sincronizzazione privata | ✅ [Filtri compatti]({{< ref-fallback "library/compact-block-filters" >}}); nessuna query Electrum | ✅ [Filtri compatti](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| Sincronizzazione privata predefinita | ✅ [Filtri compatti]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ Filtri compatti |
| CoinJoin | ❌ Non incluso | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin con chiave hardware | — Nessun CoinJoin | ❌ [Sono richieste chiavi hot](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ❓ Non documentato |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Open source |
| Versioni firmate | ✅ [Versioni firmate]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Non verificato |
| Build riproducibili | 🟡 [Linux; Windows (firma rimossa); macOS non coperto]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [Istruzioni di build](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| Verifica indipendente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): risultati contrastanti |
{ .table .table-striped .align-middle }

</div>

[Vedi tutti i confronti tra portafogli]({{< ref-fallback "library/wallet-comparisons" >}})
