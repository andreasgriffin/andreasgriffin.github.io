---
title: "Bitcoin-Safe vs Liana"
description: "Confronta Bitcoin-Safe e Liana per configurazione del portafoglio, sicurezza e funzionalità supportate."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| Funzionalità | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| Configurazione a firma singola | ✅ [Procedura guidata di configurazione]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configurazione del portafoglio |
| Configurazione multisig e test | ✅ [Test di ricezione e invio a sé stessi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Configurazione della policy; test non verificati |
| Archiviazione delle chiavi | ✅ [Dispositivo hardware per la firma]({{< ref-fallback "library/hardware-signer-only" >}}) richiesto sulla mainnet | 🟡 Chiavi hardware o software |
| Supporto hardware | ✅ [Più produttori]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Dispositivi compatibili con Miniscript |
| PDF di backup multisig | ✅ [Descriptor stampabile]({{< ref-fallback "library/pdf-export" >}}) | 🟡 File descriptor crittografato |
| Miniscript | ❌ Nessuna policy nativa | ✅ [Policy di spesa](https://lianawallet.com/) |
| Recupero con blocco temporale | ❌ Solo panoramica sull'eredità | ✅ Percorsi di recupero |
| Sincronizzazione privata | ✅ [Filtri compatti]({{< ref-fallback "library/compact-block-filters" >}}); nessuna query Electrum | 🟡 Nodo proprio; altri backend facoltativi |
| Sincronizzazione privata per impostazione predefinita | ✅ [Filtri compatti]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Non verificato |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ❓ Non documentato |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open source](https://github.com/wizardsardine/liana) |
| Release firmate | ✅ [Release firmate]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Checksum firmati](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Build riproducibili | 🟡 [Linux; Windows (firma rimossa)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS non incluso | 🟡 [Build Linux](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Windows e macOS non firmati |
| Verifica indipendente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[Vedi tutti i confronti tra wallet]({{< ref-fallback "library/wallet-comparisons" >}})
