---
title: "Jämförelse mellan Bitcoin-Safe och BitBoxApp"
description: "Jämför Bitcoin-Safe och BitBoxApp när det gäller plånboksinställningar, säkerhet och funktioner som stöds."
draft: false
logo_url: "https://bitbox.swiss/assets/favicons/favicon-196-be2bf1dec26f852b949102c2bac31743.png"
logo_name: "BitBox"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BitBoxApp |
| --- | --- | --- |
| Konfiguration med enkel signatur | ✅ [Installationsguide]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Vägledning i appen |
| Konfiguration och tester för multisig | ✅ [Tester för att ta emot och skicka till sig själv]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 App från tredje part krävs |
| Nyckellagring | ✅ [Hårdvarusignerare]({{< ref-fallback "library/hardware-signer-only" >}}) krävs på mainnet | ✅ Nycklar på BitBox |
| Hårdvarustöd | ✅ [Flera tillverkare]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 BitBox-enheter |
| PDF för multisig-säkerhetskopia | ✅ [Utskrivbar descriptor]({{< ref-fallback "library/pdf-export" >}}) | — App från tredje part krävs |
| Privat synkronisering | ✅ [Kompakta filter]({{< ref-fallback "library/compact-block-filters" >}}); inga Electrum-förfrågningar | 🟡 [Egen Electrum-server](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing); ta bort andra servrar |
| Privat synkronisering som standard | ✅ [Kompakta filter]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [BitBox-servrar](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing) |
| Tillägg | ✅ [Tillägg]({{< ref-fallback "plugins" >}}) | ❓ Inte dokumenterat |
| Öppen källkod | ✅ [Öppen källkod](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Öppen källkod](https://bitbox.swiss/bitbox02/security-features/) |
| Signerade versioner | ✅ [Signerade versioner]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Inte verifierat |
| Reproducerbara byggen | 🟡 [Linux; Windows (signaturen borttagen)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS omfattas inte | ❓ Inte verifierat |
| Oberoende verifiering | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Inte verifierat |
{ .table .table-striped .align-middle }

</div>

[Se alla plånboksjämförelser]({{< ref-fallback "library/wallet-comparisons" >}})
