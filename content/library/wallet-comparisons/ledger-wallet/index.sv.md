---
title: "Jämförelse mellan Bitcoin-Safe och Ledger Wallet"
description: "Jämför Bitcoin-Safe och Ledger Wallet när det gäller plånboksinställningar, säkerhet och funktioner som stöds."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| Konfiguration med en signatur | ✅ [Installationsguide]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Konfiguration av enhet och konto |
| Konfiguration och tester för multisig | ✅ [Tester för att ta emot och skicka till sig själv]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 App från tredje part krävs |
| Nyckellagring | ✅ [Hårdvaruenhet för signering]({{< ref-fallback "library/hardware-signer-only" >}}) krävs på mainnet | ✅ Nycklar på Ledger |
| Hårdvarustöd | ✅ [Flera tillverkare]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Ledger-enheter |
| PDF för multisig-säkerhetskopia | ✅ [Utskrivbar deskriptor]({{< ref-fallback "library/pdf-export" >}}) | — App från tredje part krävs |
| Privat synkronisering | ✅ [Kompakta filter]({{< ref-fallback "library/compact-block-filters" >}}); Inga Electrum-förfrågningar | ❌ [Ledgers utforskare](https://support.ledger.com/article/360012207759-zd); [Egen nod stöds inte](https://support.ledger.com/article/360017551659-zd) |
| Privat synkronisering som standard | ✅ [Kompakta filter]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Ledgers utforskare](https://support.ledger.com/article/360012207759-zd) |
| Insticksprogram | ✅ [Insticksprogram]({{< ref-fallback "plugins" >}}) | ❓ Ej dokumenterat |
| Öppen källkod | ✅ [Öppen källkod](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [Källkod tillgänglig](https://github.com/LedgerHQ/ledger-live); Licensen har inte kontrollerats |
| Signerade utgåvor | ✅ [Signerade utgåvor]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Inte verifierat |
| Reproducerbara byggen | 🟡 [Linux; Windows (signaturen borttagen)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS omfattas inte | ❓ Inte verifierat |
| Oberoende verifiering | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Inte verifierat |
{ .table .table-striped .align-middle }

</div>

[Se alla plånboksjämförelser]({{< ref-fallback "library/wallet-comparisons" >}})
