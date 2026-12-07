---
title: "Bitcoin-Safe 与 Trezor Suite 对比"
description: "比较 Bitcoin-Safe 和 Trezor Suite 在钱包设置、安全性及支持功能方面的表现。"
draft: false
logo_url: "https://trezor.io/favicon/android-chrome-512x512.png"
logo_name: "Trezor"
---

# {{< page-title >}}

<div class="table-responsive">

| 功能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Trezor Suite |
| --- | --- | --- |
| 单签名设置 | ✅ [设置向导]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 设备和账户设置 |
| 多重签名设置与测试 | ✅ [接收和向自己发送的测试]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 需要第三方应用 |
| 密钥存储 | ✅ [硬件签名设备]({{< ref-fallback "library/hardware-signer-only" >}}) 主网上必需 | ✅ Trezor 上的密钥 |
| 硬件支持 | ✅ [多个制造商]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Trezor 设备 |
| 多重签名备份 PDF | ✅ [可打印的描述符]({{< ref-fallback "library/pdf-export" >}}) | — 需要第三方应用 |
| 隐私同步 | ✅ [紧凑区块过滤器]({{< ref-fallback "library/compact-block-filters" >}}); 不查询 Electrum | 🟡 [自己的 Electrum 或 Blockbook](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) |
| 默认启用隐私同步 | ✅ [紧凑区块过滤器]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Trezor 服务器](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) |
| 插件 | ✅ [插件]({{< ref-fallback "plugins" >}}) | ❓ 未提供文档 |
| 开源 | ✅ [开源](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [可获取源代码](https://github.com/trezor/trezor-suite) |
| 已签名的发布版本 | ✅ [已签名的发布版本]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未经验证 |
| 可复现构建 | 🟡 [Linux；Windows（已移除签名）]({{< ref-fallback "library/reproducibility-and-security" >}}); 未涵盖 macOS | ❓ 未经验证 |
| 独立验证 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ 未经验证 |
{ .table .table-striped .align-middle }

</div>

[查看所有钱包对比]({{< ref-fallback "library/wallet-comparisons" >}})
