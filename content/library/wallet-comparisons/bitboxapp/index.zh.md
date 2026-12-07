---
title: "Bitcoin-Safe 与 BitBoxApp 对比"
description: "比较 Bitcoin-Safe 和 BitBoxApp 在钱包设置、安全性和支持功能方面的表现。"
draft: false
logo_url: "https://bitbox.swiss/assets/favicons/favicon-196-be2bf1dec26f852b949102c2bac31743.png"
logo_name: "BitBox"
---

# {{< page-title >}}

<div class="table-responsive">

| 功能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BitBoxApp |
| --- | --- | --- |
| 单签设置 | ✅ [设置向导]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 应用内指导 |
| 多重签名设置与测试 | ✅ [接收和向自己发送测试]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 需要第三方应用 |
| 密钥存储 | ✅ [硬件签名器]({{< ref-fallback "library/hardware-signer-only" >}}) 主网上必须使用 | ✅ BitBox 上的密钥 |
| 硬件支持 | ✅ [多个制造商]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 BitBox 设备 |
| 多重签名备份 PDF | ✅ [可打印的描述符]({{< ref-fallback "library/pdf-export" >}}) | — 需要第三方应用 |
| 隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}); 不进行 Electrum 查询 | 🟡 [自有 Electrum 服务器](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing); 移除其他服务器 |
| 默认启用隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [BitBox 服务器](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing) |
| 插件 | ✅ [插件]({{< ref-fallback "plugins" >}}) | ❓ 未记录 |
| 开源 | ✅ [开源](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [开源](https://bitbox.swiss/bitbox02/security-features/) |
| 已签名的发行版本 | ✅ [已签名的发行版本]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未经验证 |
| 可复现构建 | 🟡 [Linux；Windows（签名已移除）]({{< ref-fallback "library/reproducibility-and-security" >}}); 不涵盖 macOS | ❓ 未经验证 |
| 独立验证 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ 未经验证 |
{ .table .table-striped .align-middle }

</div>

[查看所有钱包比较]({{< ref-fallback "library/wallet-comparisons" >}})
