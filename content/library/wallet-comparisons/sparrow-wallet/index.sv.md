---
title: "Jämförelse mellan Bitcoin-Safe och Sparrow Wallet"
description: "Jämför Bitcoin-Safe och Sparrow Wallet när det gäller plånboksinställningar, säkerhet och funktioner som stöds."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| Konfiguration med en signatur | ✅ [Installationsguide]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Plånboksinställningar](https://sparrowwallet.com/docs/quick-start.html) |
| Konfiguration och tester för multisig | ✅ [Tester för att ta emot och skicka till sig själv]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Plånboksinställningar](https://sparrowwallet.com/features/); tester ej verifierade |
| Hårdvara och multisig | ✅ [Hårdvara och multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Hårdvara och multisig |
| Nyckellagring | ✅ [Hårdvarusignerare]({{< ref-fallback "library/hardware-signer-only" >}}) hårdvarusignerare krävs på mainnet | 🟡 Hårdvaru- eller programvarunycklar |
| PDF för multisig-säkerhetskopia | ✅ [Utskrivbar deskriptor]({{< ref-fallback "library/pdf-export" >}}) | ✅ Utskrivbar deskriptor |
| Delning med medsignerare | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 Dela PSBT-filer separat |
| Sök bland öppna plånböcker | ✅ [Sök bland öppna plånböcker]({{< ref-fallback "library/search" >}}) | ✅ [Sök bland öppna plånböcker](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| Transaktionsanalys | ✅ Myntkontroll, [Pengaflöde]({{< ref-fallback "library/money-flow-diagram" >}}) och [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ Myntkontroll och Transaktionsredigerare |
| Tillägg | ✅ [Tillägg]({{< ref-fallback "plugins" >}}) | ❌ Endast inbyggda funktioner |
| Privat synkronisering | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); Inga Electrum-förfrågningar | 🟡 Egen Bitcoin Core eller Electrum |
| Privat synkronisering som standard | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [Offentlig server](https://sparrowwallet.com/docs/quick-start.html); Egen nod är valfri |
| Stöd för egen nod | 🟡 [Egen peer eller server]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core eller Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| Fullnodsvalidering | 🟡 Den egna noden validerar; filtren gör det inte | ✅ Via egen Bitcoin Core-nod |
| Öppen källkod | ✅ [Öppen källkod](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Öppen källkod |
| Signerade utgåvor | ✅ [Signerade utgåvor]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Signerat manifest](https://sparrowwallet.com/download/) |
| Reproducerbara byggen | 🟡 [Linux; Windows (signaturen borttagen)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS omfattas inte | 🟡 [Binärer](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); före paketering |
| Oberoende verifiering | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ Se alla plånboksjämförelser]({{< ref-fallback "library/wallet-comparisons" >}})
