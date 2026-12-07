---
title: "Bitcoin-Safe 与 Casa 对比"
description: "比较 Bitcoin-Safe 和 Casa 在多重签名设置、隐私、恢复和成本方面的差异。"
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| 功能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| 单签设置 | ✅ [设置向导]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| 多重签名设置与测试 | ✅ [接收和向自己发送测试]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 引导式设置；测试未经验证 |
| 个人协助 | 🟡 指南；需自行安排帮助 | ✅ 已包含；因套餐而异 |
| 服务提供商持有一个密钥 | ✅ 否；由你选择密钥持有人 | 🟡 是；恢复密钥 |
| 无需服务提供商即可支出 | ✅ 是；所选签名者满足阈值要求 | ✅ 是，适用于独立金库 |
| 隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}})；不查询 Electrum | ❓ 服务提供商处理钱包数据 |
| 默认启用隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ 同步方式未经验证 |
| 隐私 | ✅ 无需托管账户 | 🟡 账户和钱包数据会被共享 |
| 成本 | ✅ 软件免费；硬件需额外付费 | 🟡 付费金库；Casa Pay 免费 |
| 继承 | 🟡 [可打印的概览]({{< ref-fallback "library/inheritance-export" >}})；不提供托管服务 | ✅ [继承服务](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv)；因套餐而异 |
| 恢复信息 | ✅ [描述符 PDF]({{< ref-fallback "library/pdf-export" >}}) 和 [继承概览]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [自主恢复](https://casa.io/vault) |
| 开源 | ✅ [开源](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [闭源应用](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| 已签名发布版本 | ✅ [已签名发布版本]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未经验证 |
| 可复现构建 | 🟡 [Linux；Windows（已移除签名）]({{< ref-fallback "library/reproducibility-and-security" >}})；不涵盖 macOS | ❓ 未经验证 |
| 独立验证 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[查看所有钱包对比]({{< ref-fallback "library/wallet-comparisons" >}})
