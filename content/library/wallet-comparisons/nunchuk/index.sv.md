---
title: "Jämförelse mellan Bitcoin-Safe och Nunchuk"
description: "Jämför Bitcoin-Safe och Nunchuk när det gäller plånboksinställningar, säkerhet och funktioner som stöds."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| Konfiguration med en signatur | ✅ [Installationsguide]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Plånboksinställning |
| Multisig-inställning och tester | ✅ [Tester för att ta emot och skicka till sig själv]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Multisig-inställning](https://resources.nunchuk.io/getting-started/multidevicemultisig/); testerna är inte verifierade |
| Nyckellagring | ✅ [Hårdvarusignerare]({{< ref-fallback "library/hardware-signer-only" >}}) krävs på mainnet | 🟡 Hårdvaru- eller mjukvarunycklar |
| Hårdvarustöd | ✅ [Flera tillverkare]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Flera metoder](https://nunchuk.io/learn/multi-vendor-multisig-guide); varierar beroende på enhet |
| PDF för multisig-säkerhetskopia | ✅ [Utskrivbar deskriptor]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [Exportera konfiguration](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ Inga inbyggda policyer | 🟡 [Arv på kedjan](https://nunchuk.io/en/faq) |
| Samarbete mellan medsignerare | ✅ [Synkronisering och chatt]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [Chatt i appen](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Privat synkronisering | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); inga Electrum-förfrågningar | 🟡 [Egen nod via Electrum](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| Privat synkronisering som standard | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Inte verifierat |
| Assisterad multisig | ❌ Ingen assistanstjänst; [utskrivbar översikt]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Betalda assistansplaner](https://nunchuk.io/en/faq); kostnadsfritt alternativ för egen hantering |
| Tillägg | ✅ [Tillägg]({{< ref-fallback "plugins" >}}) | ❓ Inte dokumenterat |
| Öppen källkod | ✅ [Öppen källkod](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Öppen källkod](https://github.com/nunchuk-io/nunchuk-desktop) |
| Signerade utgåvor | ✅ [Signerade utgåvor]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Signerade kontrollsummor](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Reproducerbara byggen | 🟡 [Linux; Windows (signaturen borttagen)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS omfattas inte | 🟡 [Linux-instruktioner](https://github.com/nunchuk-io/nunchuk-desktop) |
| Oberoende verifiering | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): blandade resultat |
{ .table .table-striped .align-middle }

</div>

[Se alla plånboksjämförelser]({{< ref-fallback "library/wallet-comparisons" >}})
