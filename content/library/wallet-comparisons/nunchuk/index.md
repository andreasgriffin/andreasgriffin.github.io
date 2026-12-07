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
| Singlesig setup | ✅ [Setup wizard]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Wallet setup |
| Multisig setup & tests | ✅ [Receive & self-send tests]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Multisig setup](https://resources.nunchuk.io/getting-started/multidevicemultisig/); tests unverified |
| Key storage | ✅ [Hardware signer]({{< ref-fallback "library/hardware-signer-only" >}}) required on mainnet | 🟡 Hardware or software keys |
| Hardware support | ✅ [Multiple manufacturers]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Multiple methods](https://nunchuk.io/learn/multi-vendor-multisig-guide); varies by device |
| Multisig backup PDF | ✅ [Printable descriptor]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [Config export](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ No native policies | 🟡 [On-chain inheritance](https://nunchuk.io/en/faq) |
| Cosigner collaboration | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [In-app chat](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Private sync | ✅ [Compact filters]({{< ref-fallback "library/compact-block-filters" >}}); no Electrum queries | 🟡 [Own node](https://nunchuk.io/learn/multi-vendor-multisig-guide) via Electrum |
| Private sync by default | ✅ [Compact filters]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Not verified |
| Assisted multisig | ❌ No assisted service; [printable overview]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Paid assisted plans](https://nunchuk.io/en/faq); free self-managed option |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Not documented |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open source](https://github.com/nunchuk-io/nunchuk-desktop) |
| Signed releases | ✅ [Signed releases]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Signed checksums](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Reproducible builds | 🟡 [Linux; Windows (signature removed)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS not covered | 🟡 [Linux instructions](https://github.com/nunchuk-io/nunchuk-desktop) |
| Independent verification | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): mixed results |
{ .table .table-striped .align-middle }

</div>

[See all wallet comparisons]({{< ref-fallback "library/wallet-comparisons" >}})
