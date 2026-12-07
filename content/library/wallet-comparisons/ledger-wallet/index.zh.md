---
title: "Bitcoin-Safe 与 Ledger Wallet 对比"
description: "比较 Bitcoin-Safe 和 Ledger Wallet 在钱包设置、安全性及支持功能方面的差异。"
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| 功能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| 单签名设置 | ✅ [设置向导]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 设备和账户设置 |
| 多重签名设置与测试 | ✅ [接收和向自己发送测试]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 需要第三方应用 |
| 密钥存储 | ✅ [硬件签名器]({{< ref-fallback "library/hardware-signer-only" >}}) 主网上必须使用 | ✅ 密钥存储在 Ledger 上 |
| 硬件支持 | ✅ [多家制造商]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Ledger 设备 |
| 多重签名备份 PDF | ✅ [可打印描述符]({{< ref-fallback "library/pdf-export" >}}) | — 需要第三方应用 |
| 隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}); 不进行 Electrum 查询 | ❌ [Ledger 区块浏览器](https://support.ledger.com/article/360012207759-zd); [不支持自建节点](https://support.ledger.com/article/360017551659-zd) |
| 默认启用隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Ledger 区块浏览器](https://support.ledger.com/article/360012207759-zd) |
| 插件 | ✅ [插件]({{< ref-fallback "plugins" >}}) | ❓ 未提供文档说明 |
| 开源 | ✅ [开源](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [源代码可用](https://github.com/LedgerHQ/ledger-live); 尚未检查许可证 |
| 已签名的发布版本 | ✅ [已签名的发布版本]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未经验证 |
| 可复现构建 | 🟡 [Linux；Windows（已移除签名）]({{< ref-fallback "library/reproducibility-and-security" >}}); 不涵盖 macOS | ❓ 未经验证 |
| 独立验证 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ 未经验证 |
{ .table .table-striped .align-middle }

</div>

[查看所有钱包对比]({{< ref-fallback "library/wallet-comparisons" >}})
