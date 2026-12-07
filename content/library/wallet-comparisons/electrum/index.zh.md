---
title: "Bitcoin-Safe 与 Electrum 对比"
description: "比较 Bitcoin-Safe 和 Electrum 在钱包设置、安全性及支持功能方面的差异。"
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| 功能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| 单签设置 | ✅ [设置向导]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 钱包向导 |
| 多重签名设置与测试 | ✅ [接收和向自己发送测试]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [手动设置](https://electrum.readthedocs.io/en/latest/multisig.html): 每位签名者使用一个钱包；交换公钥 |
| 硬件与多重签名 | ✅ [硬件与多重签名]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ 硬件与多重签名 |
| 密钥存储 | ✅ [硬件签名设备]({{< ref-fallback "library/hardware-signer-only" >}}) 主网上必须使用 | 🟡 硬件或软件密钥 |
| Lightning 支付 | ❌ 仅支持链上交易 | ✅ Lightning |
| 协签者共享 | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ 协签者插件 |
| 标签同步 | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ LabelSync 插件 |
| 插件 | ✅ [插件]({{< ref-fallback "plugins" >}}) | ✅ [插件](https://plugins.electrum.org/) |
| 隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}); 不查询 Electrum | 🟡 自有 Electrum 服务器 |
| 默认启用隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 默认使用公共服务器 |
| 开源 | ✅ [开源](https://github.com/andreasgriffin/bitcoin-safe) | ✅ 开源 |
| 已签名版本 | ✅ [已签名版本]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [已签名](https://electrum.org/download.html) |
| 可复现构建 | 🟡 [Linux；Windows（已移除签名）]({{< ref-fallback "library/reproducibility-and-security" >}}); 不涵盖 macOS | ✅ [发布构建](https://electrum.org/download.html) |
| 独立验证 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[查看所有钱包比较]({{< ref-fallback "library/wallet-comparisons" >}})
