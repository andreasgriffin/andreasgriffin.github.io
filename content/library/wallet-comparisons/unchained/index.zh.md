---
title: "Bitcoin-Safe 与 Unchained 对比"
description: "比较 Bitcoin-Safe 和 Unchained 在多重签名设置、隐私、恢复和成本方面的差异。"
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| 功能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| 单签名设置 | [设置向导]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | 以多重签名为重点的引导流程 |
| 多重签名设置与测试 | [接收和自发送测试]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [设置指南](https://diy.unchained.com/build-a-vault)；测试尚未验证 |
| 个人协助 | 提供指南；需自行安排帮助 | 提供专属顾问支持 |
| 服务提供方是否持有密钥 | 否；由你选择密钥持有人 | 是；一个金库密钥 |
| 无需服务提供方即可支出 | 是；所选签名者达到阈值 | 是；客户持有两个密钥 |
| 隐私同步 | [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}})；不进行 Electrum 查询 | 服务提供方会收到公钥 |
| 默认启用隐私同步 | [紧凑过滤器]({{< ref-fallback "library/compact-block-filters" >}}) | 同步方式尚未验证 |
| 隐私 | 无需托管账户 | 账户、身份证件和公钥 |
| 成本 | 软件免费；硬件需额外付费 | 付费金库；专属顾问服务另收费 |
| 继承 | [可打印的概览]({{< ref-fallback "library/inheritance-export" >}})；无托管服务 | [继承协议](https://help.unchained.com/unchained-inheritance-materials) |
| 恢复信息 | [描述符 PDF]({{< ref-fallback "library/pdf-export" >}})和[继承概览]({{< ref-fallback "library/inheritance-export" >}}) | 配置文件和 [Caravan](https://help.unchained.com/what-is-caravan) |
| 开源 | [开源](https://github.com/andreasgriffin/bitcoin-safe) | 托管平台；[Caravan](https://help.unchained.com/what-is-caravan) 是开源项目 |
| 已签名版本 | [已签名版本]({{< ref-fallback "library/reproducibility-and-security" >}}) | — 托管服务 |
| 可复现构建 | [Linux；Windows（签名已移除）]({{< ref-fallback "library/reproducibility-and-security" >}})；不涵盖 macOS | — 托管服务 |
| 独立验证 | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — 托管服务 |
{ .table .table-striped .align-middle }

</div>

[查看所有钱包比较]({{< ref-fallback "library/wallet-comparisons" >}})
