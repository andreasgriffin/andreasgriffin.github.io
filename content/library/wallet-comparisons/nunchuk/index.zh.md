---
title: "Bitcoin-Safe 与 Nunchuk 对比"
description: "比较 Bitcoin-Safe 和 Nunchuk 在钱包设置、安全性和支持功能方面的表现。"
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| 功能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| 单签名设置 | ✅ [设置向导]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 钱包设置 |
| 多重签名设置与测试 | ✅ [接收和向自己发送测试]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [多重签名设置](https://resources.nunchuk.io/getting-started/multidevicemultisig/); 测试尚未验证 |
| 密钥存储 | ✅ [硬件签名器]({{< ref-fallback "library/hardware-signer-only" >}}) 在主网上必须使用 | 🟡 硬件或软件密钥 |
| 硬件支持 | ✅ [多家制造商]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [多种方式](https://nunchuk.io/learn/multi-vendor-multisig-guide); 因设备而异 |
| 多重签名备份 PDF | ✅ [可打印的描述符]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [导出配置](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ 不支持原生策略 | 🟡 [链上继承](https://nunchuk.io/en/faq) |
| 联合签名者协作 | ✅ [同步与聊天]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [应用内聊天](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| 私密同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}); 不进行 Electrum 查询 | 🟡 [通过 Electrum 使用自己的节点](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| 默认启用私密同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ 未经验证 |
| 辅助式多重签名 | ❌ 不提供辅助服务; [可打印的概览]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [付费辅助计划](https://nunchuk.io/en/faq); 免费自主管理选项 |
| 插件 | ✅ [插件]({{< ref-fallback "plugins" >}}) | ❓ 未记录 |
| 开源 | ✅ [开源](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [开源](https://github.com/nunchuk-io/nunchuk-desktop) |
| 已签名的发行版本 | ✅ [已签名的发行版本]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [已签名的校验和](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| 可复现构建 | 🟡 [Linux；Windows（已移除签名）]({{< ref-fallback "library/reproducibility-and-security" >}}); 不涵盖 macOS | 🟡 [Linux 说明](https://github.com/nunchuk-io/nunchuk-desktop) |
| 独立验证 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): 结果不一 |
{ .table .table-striped .align-middle }

</div>

[查看所有钱包比较]({{< ref-fallback "library/wallet-comparisons" >}})
