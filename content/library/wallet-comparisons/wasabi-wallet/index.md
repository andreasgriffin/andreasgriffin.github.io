---
aliases:
  - "/library/wallet-comparisons/wasabi-wallet/"
title: "Bitcoin-Safe vs Wasabi Wallet"
description: "Compare Bitcoin-Safe and Wasabi Wallet on wallet setup, security, and supported features."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Feature | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| Singlesig setup | ✅ [Setup wizard]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Wallet & hardware setup |
| Multisig setup & tests | ✅ [Receive & self-send tests]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ No native multisig |
| Key storage | ✅ [Hardware signer]({{< ref-fallback "library/hardware-signer-only" >}}) required on mainnet | 🟡 Hardware or [hot keys for CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Hardware support | ✅ [Multiple manufacturers]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); USB only |
| Multisig backup PDF | ✅ [Printable descriptor]({{< ref-fallback "library/pdf-export" >}}) | — No native multisig |
| Private sync | ✅ [Compact filters]({{< ref-fallback "library/compact-block-filters" >}}); no Electrum queries | ✅ [Compact filters](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| Private sync by default | ✅ [Compact filters]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ Compact filters |
| CoinJoin | ❌ Not included | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Hardware-key CoinJoin | — No CoinJoin | ❌ [Hot keys required](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Not documented |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Open source |
| Signed releases | ✅ [Signed releases]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Not verified |
| Reproducible builds | 🟡 [Linux; Windows (signature removed)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS not covered | 🟡 [Build instructions](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| Independent verification | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): mixed results |
{ .table .table-striped .align-middle }

</div>

[See all wallet comparisons]({{< ref-fallback "library/wallet-comparisons" >}})
