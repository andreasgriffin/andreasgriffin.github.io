---
title: "Bitcoin-Safe 与 Wasabi Wallet 对比"
description: "比较 Bitcoin-Safe 和 Wasabi Wallet 的钱包设置、安全性及支持的功能。"
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| 功能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| 单签名设置 | ✅ [设置向导]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 钱包与硬件设置 |
| 多重签名设置与测试 | ✅ [接收与自发送测试]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ 不支持原生多重签名 |
| 密钥存储 | ✅ [硬件签名设备]({{< ref-fallback "library/hardware-signer-only" >}}) 在主网上是必需的 | 🟡 CoinJoin 需要硬件设备或热密钥 |
| 硬件支持 | ✅ [多家制造商]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); 仅支持 USB |
| 多重签名备份 PDF | ✅ [可打印的描述符]({{< ref-fallback "library/pdf-export" >}}) | — 不支持原生多重签名 |
| 隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}); 不查询 Electrum | ✅ [紧凑过滤器](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| 默认启用隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ 紧凑过滤器 |
| CoinJoin | ❌ 不包含 | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| 硬件密钥 CoinJoin | — 不支持 CoinJoin | ❌ [需要热密钥](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| 插件 | ✅ [插件]({{< ref-fallback "plugins" >}}) | ❓ 未提供文档 |
| 开源 | ✅ [开源](https://github.com/andreasgriffin/bitcoin-safe) | ✅ 开源 |
| 已签名发布版本 | ✅ [已签名发布版本]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未经验证 |
| 可复现构建 | 🟡 [Linux；Windows（已移除签名）；不涵盖 macOS]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [构建说明](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| 独立验证 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): 结果不一 |
{ .table .table-striped .align-middle }

</div>

[查看所有钱包对比]({{< ref-fallback "library/wallet-comparisons" >}})
