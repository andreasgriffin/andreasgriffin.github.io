---
title: "Bitcoin-Safe vs BlueWallet"
description: "比较 Bitcoin-Safe 和 BlueWallet 的钱包设置、安全性及支持的功能。"
draft: false
logo_url: "https://bluewallet.io/uploads/favicon.png"
logo_name: "BlueWallet"
---

# {{< page-title >}}

<div class="table-responsive">

| 功能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BlueWallet |
| --- | --- | --- |
| 单签名设置 | ✅ [设置向导]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 钱包设置 |
| 多重签名设置与测试 | ✅ [接收和自发送测试]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Vault 设置](https://bluewallet.io/docs/multisig-wallet/); 测试未经验证 |
| 密钥存储 | ✅ [硬件签名器]({{< ref-fallback "library/hardware-signer-only" >}}) 主网上必须使用 | 🟡 软件或硬件密钥 |
| 硬件支持 | ✅ [多家制造商]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [PSBT 签名器](https://bluewallet.io/docs/multisig-wallet/) |
| 多重签名备份 PDF | ✅ [可打印的描述符]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Vault 和观察钱包备份 |
| 隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}); 不查询 Electrum | 🟡 [自有 Electrum 服务器](https://bluewallet.io/desktop-bitcoin-wallet/) |
| 默认启用隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ 未经验证 |
| 插件 | ✅ [插件]({{< ref-fallback "plugins" >}}) | ❓ 未记录 |
| 开源 | ✅ [开源](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [开源](https://github.com/BlueWallet/BlueWallet) |
| 已签名版本 | ✅ [已签名版本]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未经验证 |
| 可复现构建 | 🟡 [Linux；Windows（签名已移除）]({{< ref-fallback "library/reproducibility-and-security" >}}); 未涵盖 macOS | 🟡 Android：因来源而异 |
| 独立验证 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/mobile/io.bluewallet.bluewallet/): 结果不一 |
{ .table .table-striped .align-middle }

</div>

[查看所有钱包比较]({{< ref-fallback "library/wallet-comparisons" >}})

