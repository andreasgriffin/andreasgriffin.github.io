---
title: "Bitcoin-Safe vs Liana"
description: "Jämför Bitcoin-Safe och Liana när det gäller plånboksinstallation, säkerhet och funktioner som stöds."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| Konfiguration med en signatur | ✅ [Installationsguide]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Plånboksinstallation |
| Konfiguration och tester för multisig | ✅ [Tester för att ta emot och skicka till sig själv]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Policykonfiguration; tester ej verifierade |
| Nyckellagring | ✅ [Hårdvaruenhet för signering]({{< ref-fallback "library/hardware-signer-only" >}}) krävs på mainnet | 🟡 Hårdvaru- eller mjukvarunycklar |
| Stöd för hårdvara | ✅ [Flera tillverkare]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Miniscript-kompatibla enheter |
| Multisig-säkerhetskopia i PDF | ✅ [Utskrivbar descriptor]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Krypterad descriptorfil |
| Miniscript | ❌ Inga inbyggda policyer | ✅ [Spenderingspolicyer](https://lianawallet.com/) |
| Tidslåst återställning | ❌ Endast översikt över arv | ✅ Återställningsvägar |
| Privat synkronisering | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); inga Electrum-förfrågningar | 🟡 Egen nod; andra backends är valfria |
| Privat synkronisering som standard | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Inte verifierat |
| Tillägg | ✅ [Tillägg]({{< ref-fallback "plugins" >}}) | ❓ Inte dokumenterat |
| Öppen källkod | ✅ [Öppen källkod](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Öppen källkod](https://github.com/wizardsardine/liana) |
| Signerade versioner | ✅ [Signerade versioner]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Signerade kontrollsummor](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Reproducerbara byggen | 🟡 [Linux; Windows (signaturen borttagen)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS omfattas inte | 🟡 [Linux-byggen](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Osignerade Windows och macOS |
| Oberoende verifiering | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[Se alla plånboksjämförelser]({{< ref-fallback "library/wallet-comparisons" >}})
