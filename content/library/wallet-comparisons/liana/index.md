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
| Singlesig setup | ✅ [Setup wizard]({{< ref "library/setup-singlesig-wallet" >}}) | ✅ Wallet setup |
| Multisig setup & tests | ✅ [Receive & self-send tests]({{< ref "library/setup-multisig-wallet" >}}) | 🟡 Policy setup; tests unverified |
| Setup verification | ✅ Receive & send tests | ❓ Not verified |
| Key storage | ✅ [Hardware signer]({{< ref "library/hardware-signer-only" >}}) required on mainnet | 🟡 Hardware or software keys |
| Hardware support | ✅ [Multiple manufacturers]({{< ref "library/supported-hardware-signers" >}}) | 🟡 Miniscript-compatible devices |
| Multisig backup PDF | ✅ [Printable descriptor]({{< ref "library/pdf-export" >}}) | 🟡 Encrypted descriptor file |
| Miniscript | ❌ No native policies | ✅ [Spending policies](https://lianawallet.com/) |
| Timelocked recovery | ❌ Inheritance overview only | ✅ Recovery paths |
| Private sync | ✅ [Compact filters]({{< ref "library/compact-block-filters" >}}); no Electrum queries | 🟡 Own node; other backends optional |
| Private sync by default | ✅ [Compact filters]({{< ref "library/compact-block-filters" >}}) | ❓ Not verified |
| Plugins | ✅ [Plugins]({{< ref "plugins" >}}) | ❓ Not documented |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open source](https://github.com/wizardsardine/liana) |
| Signed releases | ✅ [Signed releases]({{< ref "library/reproducibility-and-security" >}}) | ✅ [Signed checksums](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Reproducible builds | 🟡 [Linux; Windows (signature removed)]({{< ref "library/reproducibility-and-security" >}}); macOS not covered | 🟡 [Linux builds](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); unsigned Windows & macOS |
| Independent verification | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[See all wallet comparisons]({{< ref "library/wallet-comparisons" >}})
