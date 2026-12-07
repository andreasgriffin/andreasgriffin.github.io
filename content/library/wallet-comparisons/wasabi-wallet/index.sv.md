---
title: "Jämförelse mellan Bitcoin-Safe och Wasabi Wallet"
description: "Jämför Bitcoin-Safe och Wasabi Wallet när det gäller plånboksinställningar, säkerhet och funktioner som stöds."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| Konfiguration med enkel signatur | ✅ [Installationsguide]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Konfiguration av plånbok och hårdvara |
| Konfiguration och tester för multisignatur | ✅ [Tester för mottagning och egenöverföring]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ Ingen inbyggd multisignatur |
| Nyckelförvaring | ✅ [Hårdvarusignerare]({{< ref-fallback "library/hardware-signer-only" >}}) krävs på mainnet | 🟡 Hårdvara eller heta nycklar för CoinJoin |
| Hårdvarustöd | ✅ [Flera tillverkare]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); endast USB |
| PDF för multisignaturbackup | ✅ [Utskrivbar deskriptor]({{< ref-fallback "library/pdf-export" >}}) | — Ingen inbyggd multisignatur |
| Privat synkronisering | ✅ [Kompakta filter]({{< ref-fallback "library/compact-block-filters" >}}); inga Electrum-förfrågningar | ✅ [Kompakta filter](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| Privat synkronisering som standard | ✅ [Kompakta filter]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ Kompakta filter |
| CoinJoin | ❌ Ingår inte | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin med hårdvarunyckel | — Ingen CoinJoin | ❌ [Heta nycklar krävs](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Tillägg | ✅ [Tillägg]({{< ref-fallback "plugins" >}}) | ❓ Inte dokumenterat |
| Öppen källkod | ✅ [Öppen källkod](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Öppen källkod |
| Signerade versioner | ✅ [Signerade versioner]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Inte verifierat |
| Reproducerbara byggen | 🟡 [Linux; Windows (signaturen borttagen); macOS omfattas inte]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [Bygginstruktioner](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| Oberoende verifiering | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): blandade resultat |
{ .table .table-striped .align-middle }

</div>

[Se alla plånboksjämförelser]({{< ref-fallback "library/wallet-comparisons" >}})
