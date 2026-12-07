---
title: "Confronto tra Bitcoin-Safe e Ledger Wallet"
description: "Confronta Bitcoin-Safe e Ledger Wallet per configurazione del portafoglio, sicurezza e funzionalità supportate."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| Funzionalità | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| Configurazione a firma singola | ✅ [Procedura guidata di configurazione]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configurazione del dispositivo e dell'account |
| Configurazione e test multisig | ✅ [Test di ricezione e invio a sé stessi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 È richiesta un'app di terze parti |
| Archiviazione delle chiavi | ✅ [Dispositivo di firma hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obbligatorio sulla mainnet | ✅ Chiavi su Ledger |
| Supporto hardware | ✅ [Più produttori]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Dispositivi Ledger |
| PDF di backup multisig | ✅ [Descrittore stampabile]({{< ref-fallback "library/pdf-export" >}}) | — È richiesta un'app di terze parti |
| Sincronizzazione privata | ✅ [Filtri compatti]({{< ref-fallback "library/compact-block-filters" >}}); Nessuna richiesta Electrum | ❌ [Explorer di Ledger](https://support.ledger.com/article/360012207759-zd); [Nodo personale non supportato](https://support.ledger.com/article/360017551659-zd) |
| Sincronizzazione privata per impostazione predefinita | ✅ [Filtri compatti]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Explorer di Ledger](https://support.ledger.com/article/360012207759-zd) |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ❓ Non documentato |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [Codice sorgente disponibile](https://github.com/LedgerHQ/ledger-live); Licenza non verificata |
| Release firmate | ✅ [Release firmate]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Non verificato |
| Build riproducibili | 🟡 [Linux; Windows (firma rimossa)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS non incluso | ❓ Non verificato |
| Verifica indipendente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Non verificato |
{ .table .table-striped .align-middle }

</div>

[Vedi tutti i confronti tra wallet]({{< ref-fallback "library/wallet-comparisons" >}})
