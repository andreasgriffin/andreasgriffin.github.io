---
title: "Confronto tra Bitcoin-Safe e Unchained"
description: "Confronta Bitcoin-Safe e Unchained per configurazione multisig, privacy, recupero e costi."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| Funzionalità | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| Configurazione a firma singola | [Procedura guidata di configurazione]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | Onboarding incentrato sul multisig |
| Configurazione e test multisig | [Test di ricezione e auto-invio]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [Guida alla configurazione](https://diy.unchained.com/build-a-vault); test non verificati |
| Assistenza personale | Guide; organizza autonomamente l’assistenza | Supporto concierge disponibile |
| Il provider detiene una chiave | No; scegli tu i titolari delle chiavi | Sì; una chiave del vault |
| Spendere senza il provider | Sì; i firmatari scelti raggiungono la soglia | Sì; il cliente detiene due chiavi |
| Sincronizzazione privata | [Filtri compatti]({{< ref-fallback "library/compact-block-filters" >}}); nessuna query Electrum | Il provider riceve le chiavi pubbliche |
| Sincronizzazione privata per impostazione predefinita | [Filtri compatti]({{< ref-fallback "library/compact-block-filters" >}}) | Metodo di sincronizzazione non verificato |
| Privacy | Non è necessario un account di custodia | Account, documento d’identità e chiavi pubbliche |
| Costo | Software gratuito; hardware a pagamento | Vault a pagamento; concierge a pagamento |
| Eredità | [Panoramica stampabile]({{< ref-fallback "library/inheritance-export" >}}); nessun servizio gestito | [Protocollo di eredità](https://help.unchained.com/unchained-inheritance-materials) |
| Informazioni di recupero | [PDF del descrittore]({{< ref-fallback "library/pdf-export" >}}) e [panoramica dell’eredità]({{< ref-fallback "library/inheritance-export" >}}) | File di configurazione e [Caravan](https://help.unchained.com/what-is-caravan) |
| Open source | [Open source](https://github.com/andreasgriffin/bitcoin-safe) | Piattaforma ospitata; [Caravan](https://help.unchained.com/what-is-caravan) è open source |
| Release firmate | [Release firmate]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Servizio ospitato |
| Build riproducibili | [Linux; Windows (firma rimossa)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS non incluso | — Servizio ospitato |
| Verifica indipendente | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Servizio ospitato |
{ .table .table-striped .align-middle }

</div>

[Vedi tutti i confronti tra wallet]({{< ref-fallback "library/wallet-comparisons" >}})
