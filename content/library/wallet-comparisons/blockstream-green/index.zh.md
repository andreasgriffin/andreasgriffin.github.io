---
title: "Bitcoin-Safe 与 Blockstream Green 对比"
description: "比较 Bitcoin-Safe 和 Blockstream Green 在钱包设置、安全性及支持功能方面的差异。"
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| 功能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Blockstream 应用 |
| --- | --- | --- |
| 单签名设置 | ✅ [设置向导]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 钱包和 Jade 设置 |
| 多重签名设置与测试 | ✅ [接收和自发送测试]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [双重身份验证（2FA）设置](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account)；测试尚未验证 |
| 密钥存储 | ✅ [硬件签名设备]({{< ref-fallback "library/hardware-signer-only" >}}) 主网上必须使用 | 🟡 Jade 或软件密钥 |
| 硬件支持 | ✅ [多家制造商]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade；因平台而异 |
| 多重签名备份 PDF | ✅ [可打印的描述符]({{< ref-fallback "library/pdf-export" >}}) | 🟡 取决于账户类型 |
| 隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}})；不查询 Electrum | 🟡 [自有 Electrum 服务器](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) 适用于单签名 |
| 默认启用隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ 需要配置 |
| 插件 | ✅ [插件]({{< ref-fallback "plugins" >}}) | ❓ 未有文档说明 |
| 开源 | ✅ [开源](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [开源](https://github.com/Blockstream/green_qt) |
| 已签名的发行版本 | ✅ [已签名的发行版本]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未经验证 |
| 可复现构建 | 🟡 [Linux；Windows（签名已移除）]({{< ref-fallback "library/reproducibility-and-security" >}})；不涵盖 macOS | ❌ 部分 Linux 构建版本存在差异 |
| 独立验证 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[查看所有钱包比较]({{< ref-fallback "library/wallet-comparisons" >}})
