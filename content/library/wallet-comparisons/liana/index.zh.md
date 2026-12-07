---
title: "Bitcoin-Safe vs Liana"
description: "比较 Bitcoin-Safe 和 Liana 的钱包设置、安全性及支持的功能。"
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| 功能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| 单签设置 | ✅ [设置向导]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 钱包设置 |
| 多重签名设置与测试 | ✅ [接收和向自己发送测试]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 策略设置；测试未经验证 |
| 密钥存储 | ✅ [硬件签名设备]({{< ref-fallback "library/hardware-signer-only" >}}) 主网上必需 | 🟡 硬件或软件密钥 |
| 硬件支持 | ✅ [多家制造商]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 兼容 Miniscript 的设备 |
| 多重签名备份 PDF | ✅ [可打印的描述符]({{< ref-fallback "library/pdf-export" >}}) | 🟡 加密的描述符文件 |
| Miniscript | ❌ 没有原生策略 | ✅ [支出策略](https://lianawallet.com/) |
| 时间锁定恢复 | ❌ 仅提供继承概览 | ✅ 恢复路径 |
| 隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}); 不进行 Electrum 查询 | 🟡 自有节点；其他后端可选 |
| 默认启用隐私同步 | ✅ [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ 未经验证 |
| 插件 | ✅ [插件]({{< ref-fallback "plugins" >}}) | ❓ 未记录 |
| 开源 | ✅ [开源](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [开源](https://github.com/wizardsardine/liana) |
| 已签名版本 | ✅ [已签名版本]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [已签名校验和](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| 可复现构建 | 🟡 [Linux；Windows（签名已移除）]({{< ref-fallback "library/reproducibility-and-security" >}}); 不涵盖 macOS | 🟡 [Linux 构建](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); 未签名的 Windows 和 macOS |
| 独立验证 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[查看所有钱包比较]({{< ref-fallback "library/wallet-comparisons" >}})
