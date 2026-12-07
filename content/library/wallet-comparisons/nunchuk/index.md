---
aliases:
  - "/library/wallet-comparisons/nunchuk/"
title: "Bitcoin-Safe vs Nunchuk"
description: "Compare Bitcoin-Safe and Nunchuk on wallet setup, security, and supported features."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| Feature | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| Singlesig setup | ✅ [Setup wizard]({{< ref "library/setup-singlesig-wallet" >}}) | ✅ Wallet setup |
| Multisig setup & tests | ✅ [Receive & self-send tests]({{< ref "library/setup-multisig-wallet" >}}) | 🟡 [Multisig setup](https://resources.nunchuk.io/getting-started/multidevicemultisig/); tests unverified |
| Setup verification | ✅ Receive & send tests | ❓ Not verified |
| Key storage | ✅ [Hardware signer]({{< ref "library/hardware-signer-only" >}}) required on mainnet | 🟡 Hardware or software keys |
| Hardware support | ✅ [Multiple manufacturers]({{< ref "library/supported-hardware-signers" >}}) | ✅ [Multiple methods](https://nunchuk.io/learn/multi-vendor-multisig-guide); varies by device |
| Multisig backup PDF | ✅ [Printable descriptor]({{< ref "library/pdf-export" >}}) | 🟡 [Config export](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ No native policies | 🟡 [On-chain inheritance](https://nunchuk.io/en/faq) |
| Cosigner collaboration | ✅ [Sync & Chat]({{< ref "plugins/sync-chat" >}}) | ✅ [In-app chat](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Private sync | ✅ [Compact filters]({{< ref "library/compact-block-filters" >}}); no Electrum queries | 🟡 [Own node](https://nunchuk.io/learn/multi-vendor-multisig-guide) via Electrum |
| Private sync by default | ✅ [Compact filters]({{< ref "library/compact-block-filters" >}}) | ❓ Not verified |
| Assisted multisig | ❌ No assisted service; [printable overview]({{< ref "library/inheritance-export" >}}) | ✅ [Paid assisted plans](https://nunchuk.io/en/faq); free self-managed option |
| Plugins | ✅ [Plugins]({{< ref "plugins" >}}) | ❓ Not documented |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open source](https://github.com/nunchuk-io/nunchuk-desktop) |
| Signed releases | ✅ [Signed releases]({{< ref "library/reproducibility-and-security" >}}) | ✅ [Signed checksums](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Reproducible builds | 🟡 [Linux; Windows (signature removed)]({{< ref "library/reproducibility-and-security" >}}); macOS not covered | 🟡 [Linux instructions](https://github.com/nunchuk-io/nunchuk-desktop) |
| Independent verification | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): mixed results |
{ .table .table-striped .align-middle }

</div>

[See all wallet comparisons]({{< ref "library/wallet-comparisons" >}})
