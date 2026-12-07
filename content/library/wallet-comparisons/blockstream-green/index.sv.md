---
title: "Bitcoin-Safe jämfört med Blockstream Green"
description: "Jämför Bitcoin-Safe och Blockstream Green när det gäller plånboksinstallation, säkerhet och funktioner som stöds."
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Blockstream-appen |
| --- | --- | --- |
| Konfiguration med enkel signatur | ✅ [Installationsguide]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Konfiguration av plånbok och Jade |
| Multisig-konfiguration och tester | ✅ [Tester för mottagning och självöverföring]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [2FA-konfiguration](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account); tester ej verifierade |
| Nyckellagring | ✅ [hårdvarusignerare]({{< ref-fallback "library/hardware-signer-only" >}}) krävs på mainnet | 🟡 Jade eller programvarunycklar |
| Hårdvarustöd | ✅ [Flera tillverkare]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade; varierar beroende på plattform |
| Multisig-säkerhetskopia i PDF | ✅ [utskrivbar deskriptor]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Beror på kontotyp |
| Privat synkronisering | ✅ [kompakta filter]({{< ref-fallback "library/compact-block-filters" >}}); inga Electrum-förfrågningar | 🟡 [egen Electrum-server](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) för enkel signatur |
| Privat synkronisering som standard | ✅ [kompakta filter]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ Konfiguration krävs |
| Tillägg | ✅ [Tillägg]({{< ref-fallback "plugins" >}}) | ❓ Inte dokumenterat |
| Öppen källkod | ✅ [Öppen källkod](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Öppen källkod](https://github.com/Blockstream/green_qt) |
| Signerade versioner | ✅ [Signerade versioner]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Inte verifierat |
| Reproducerbara byggen | 🟡 [Linux; Windows (signaturen borttagen)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS omfattas inte | ❌ Vissa Linux-byggen skiljer sig |
| Oberoende verifiering | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[Se alla plånboksjämförelser]({{< ref-fallback "library/wallet-comparisons" >}})
