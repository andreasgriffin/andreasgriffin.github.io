---
aliases:
  - "/library/wallet-comparisons/liana/"
title: "Bitcoin-Safe vs Liana"
description: "Compare Bitcoin-Safe and Liana on wallet setup, security, and supported features."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| Feature | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| Singlesig setup | ✅ [Setup wizard]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Wallet setup |
| Multisig setup & tests | ✅ [Receive & self-send tests]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Policy setup; tests unverified |
| Key storage | ✅ [Hardware signer]({{< ref-fallback "library/hardware-signer-only" >}}) required on mainnet | 🟡 Hardware or software keys |
| Hardware support | ✅ [Multiple manufacturers]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Miniscript-compatible devices |
| Multisig backup PDF | ✅ [Printable descriptor]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Encrypted descriptor file |
| Miniscript | ❌ No native policies | ✅ [Spending policies](https://lianawallet.com/) |
| Timelocked recovery | ❌ Inheritance overview only | ✅ Recovery paths |
| Private sync | ✅ [Compact filters]({{< ref-fallback "library/compact-block-filters" >}}); no Electrum queries | 🟡 Own node; other backends optional |
| Private sync by default | ✅ [Compact filters]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Not verified |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Not documented |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open source](https://github.com/wizardsardine/liana) |
| Signed releases | ✅ [Signed releases]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Signed checksums](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Reproducible builds | 🟡 [Linux; Windows (signature removed)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS not covered | 🟡 [Linux builds](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); unsigned Windows & macOS |
| Independent verification | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[See all wallet comparisons]({{< ref-fallback "library/wallet-comparisons" >}})
