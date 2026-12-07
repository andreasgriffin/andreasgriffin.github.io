---
title: "Bitcoin-Safe jämfört med Electrum"
description: "Jämför Bitcoin-Safe och Electrum när det gäller plånboksinställning, säkerhet och funktioner som stöds."
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| Konfiguration med en signatur | ✅ [Installationsguide]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Plånboksguide |
| Multisig-konfiguration och tester | ✅ [Tester för att ta emot och skicka till sig själv]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [Manuell konfiguration](https://electrum.readthedocs.io/en/latest/multisig.html): en plånbok per signerare; utbyt publika nycklar |
| Hårdvara och multisig | ✅ [Hårdvara och multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Hårdvara och multisig |
| Nyckellagring | ✅ [Hårdvarusignerare]({{< ref-fallback "library/hardware-signer-only" >}}) krävs på mainnet | 🟡 Hårdvaru- eller mjukvarunycklar |
| Lightning-betalningar | ❌ Endast on-chain | ✅ Lightning |
| Delning mellan medundertecknare | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Pluginer för medundertecknare |
| Etikettsynkronisering | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ LabelSync-plugin |
| Pluginer | ✅ [Pluginer]({{< ref-fallback "plugins" >}}) | ✅ [Pluginer](https://plugins.electrum.org/) |
| Privat synkronisering | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); inga Electrum-förfrågningar | 🟡 Egen Electrum-server |
| Privat synkronisering som standard | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 Offentlig server som standard |
| Öppen källkod | ✅ [Öppen källkod](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Öppen källkod |
| Signerade utgåvor | ✅ [Signerade utgåvor]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Signerad](https://electrum.org/download.html) |
| Reproducerbara byggen | 🟡 [Linux; Windows (signaturen borttagen)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS omfattas inte | ✅ [Releasebyggen](https://electrum.org/download.html) |
| Oberoende verifiering | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[Se alla plånboksjämförelser]({{< ref-fallback "library/wallet-comparisons" >}})
