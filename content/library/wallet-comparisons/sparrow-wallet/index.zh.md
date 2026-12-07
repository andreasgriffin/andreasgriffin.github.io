---
title: "Bitcoin-Safe 与 Sparrow Wallet 对比"
description: "比较 Bitcoin-Safe 和 Sparrow Wallet 的钱包设置、安全性及支持的功能。"
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| 功能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| 单签名设置 | ✅ [设置向导]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [钱包设置](https://sparrowwallet.com/docs/quick-start.html) |
| 多重签名设置与测试 | ✅ [接收和向自己发送测试]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [钱包设置](https://sparrowwallet.com/features/); 测试未经验证 |
| 硬件与多重签名 | ✅ [硬件与多重签名]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ 硬件与多重签名 |
| 密钥存储 | ✅ [硬件签名器]({{< ref-fallback "library/hardware-signer-only" >}}) 主网上必须使用硬件签名器 | 🟡 硬件密钥或软件密钥 |
| 多重签名备份 PDF | ✅ [可打印的描述符]({{< ref-fallback "library/pdf-export" >}}) | ✅ 可打印的描述符 |
| 共同签名者共享 | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 分别共享 PSBT 文件 |
| 搜索已打开的钱包 | ✅ [搜索已打开的钱包]({{< ref-fallback "library/search" >}}) | ✅ [搜索已打开的钱包](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| 交易分析 | ✅ 币控制, [资金流向]({{< ref-fallback "library/money-flow-diagram" >}}) 和 [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ 币控制 和 交易编辑器 |
| 插件 | ✅ [插件]({{< ref-fallback "plugins" >}}) | ❌ 仅提供内置功能 |
| 隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}); 不查询 Electrum | 🟡 自有 Bitcoin Core 或 Electrum |
| 默认启用隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [公共服务器](https://sparrowwallet.com/docs/quick-start.html); 可选择使用自己的节点 |
| 支持自有节点 | 🟡 [自己的对等节点或服务器]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core 或 Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| 全节点验证 | 🟡 自己的节点负责验证；过滤器不验证 | ✅ 通过自己的 Bitcoin Core 节点 |
| 开源 | ✅ [开源](https://github.com/andreasgriffin/bitcoin-safe) | ✅ 开源 |
| 已签名版本 | ✅ [已签名版本]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [已签名清单](https://sparrowwallet.com/download/) |
| 可复现构建 | 🟡 [Linux；Windows（签名已移除）]({{< ref-fallback "library/reproducibility-and-security" >}}); 不涵盖 macOS | 🟡 [二进制文件](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); 打包前 |
| 独立验证 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ 查看所有钱包对比]({{< ref-fallback "library/wallet-comparisons" >}})
