---
title: "Bitcoin-Safe 与 Specter Desktop 对比"
description: "比较 Bitcoin-Safe 和 Specter Desktop 的钱包设置、安全性及支持的功能。"
draft: false
logo_url: "https://specter.solutions/assets/Specter_logo_1756046218246-Cuyd3_u2.png"
logo_name: "Specter Desktop"
---

# {{< page-title >}}

<div class="table-responsive">

| 功能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Specter Desktop |
| --- | --- | --- |
| 单签名设置 | ✅ [设置向导]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 设备和钱包设置 |
| 多重签名设置与测试 | ✅ [接收和向自己发送测试]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 钱包与备份设置；测试尚未验证 |
| 硬件与多重签名 | ✅ [硬件与多重签名]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ 硬件与多重签名 |
| 多重签名备份 PDF | ✅ [可打印的描述符]({{< ref-fallback "library/pdf-export" >}}) | ✅ 可打印的备份 |
| 共同签名者共享 | ✅ [同步与聊天]({{< ref-fallback "plugins/sync-chat" >}}) | ❓ 未记录聊天功能 |
| 插件 | ✅ [插件]({{< ref-fallback "plugins" >}}) | ✅ [扩展](https://specter-desktop-docs.netlify.app/extensions/intro/) |
| 隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}})；不查询 Electrum | 🟡 自有节点或 Electrum 服务器 |
| 默认启用隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ 取决于后端；Spectrum 使用公共服务器 |
| 支持自有节点 | 🟡 [自有节点或服务器]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core 或 Electrum](https://github.com/cryptoadvance/specter-desktop) |
| 全节点验证 | 🟡 自有节点负责验证；过滤器不负责验证 | ✅ 通过自己的 Bitcoin Core 节点 |
| 开源 | ✅ [开源](https://github.com/andreasgriffin/bitcoin-safe) | ✅ 开源 |
| 已签名的发布版本 | ✅ [已签名的发布版本]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未经验证 |
| 可复现构建 | 🟡 [Linux；Windows（签名已移除）]({{< ref-fallback "library/reproducibility-and-security" >}})；不涵盖 macOS | ❌ 部分 Linux 构建版本存在差异 |
| 独立验证 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/specter/) |
{ .table .table-striped .align-middle }

</div>

[查看所有钱包对比]({{< ref-fallback "library/wallet-comparisons" >}})

