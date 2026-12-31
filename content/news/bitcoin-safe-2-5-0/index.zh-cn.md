---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0：密钥证明版本"
date: "2026-12-30"
draft: false
description: "更清晰的钱包仪表板、更便捷的支付方式、全新的密钥管理方式，以及对 2027 年比特币自主托管的愿景。"
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">版本发布公告</p>
    <h2 class="display-6 mb-3">更清晰地了解您的比特币，更广阔的自主托管愿景。</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0 让日常钱包操作更加顺畅自然，也让个人、家庭和企业能够更有信心地管理冷存储。</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">下载 Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">了解本次更新</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">焕然一新的钱包视图</h2><p class="mb-0">重新设计的仪表板和更简单的发送流程，让您所需的信息一目了然。</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">伴随您不断成长的工具</h2><p class="mb-0">免费的自主托管插件和付费商务工具，满足不同的比特币使用方式。</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">展望 2027 年</h2><p class="mb-0">一个面向长期冷存储的家园，以开放方式构建，并由社区共同支持。</p></div></div></a></div>
</div>

## 让您倍感熟悉的钱包 {#dashboard}

冷存储着眼于长远，但每次打开钱包时，您仍应感到熟悉自在。重新设计的仪表板将余额、历史记录和收款地址集中呈现，让信息更加清晰。分类功能为这些数字提供背景：家庭储蓄目标和企业储备金，都可以在视图中拥有各自的位置。

![重新设计的 Bitcoin-Safe 钱包仪表板，显示余额图表、分类、收款地址和交易历史记录](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

发送操作也变得更加简单。您可以直接在“发送”页面选择支出分类；如果希望支付流程更加简洁，可以将输入面板保持折叠。需要选择单个币时，再展开面板进行详细的 UTXO 选择。钱包列表、地址查询和分类控件也都变得更快。

## 细节汇聚成更好的体验

扫描更流畅、备份信息更清晰，听起来或许不起眼，但正是这些细节让实际的自主托管体验更加轻松。

- **更出色的二维码扫描：** 测试中的识别率从 25% 提升至 46%，同时 CPU 使用率降低了 44%。
- **更多硬件选择：** [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) 和 [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}) 现已获得支持。您还可以在签名器菜单中查看签名器固件及可用更新。
- **重新设计的 [PDF 备份表]({{< ref-fallback "library/pdf-export" >}})：** 更新后的表格汇集了恢复钱包时可能需要的信息。它与[继承导出]({{< ref-fallback "library/inheritance-export" >}})相辅相成，后者可帮助继承人了解您的钱包；而[余额报表]({{< ref-fallback "library/balance-statement" >}})则以 PDF 形式提供余额概览。
- **更便捷的 macOS 安装方式：** [Homebrew]({{< ref-fallback "download" >}}#macos)除了现有下载方式外，Homebrew 还支持通过一条命令轻松安装 Bitcoin-Safe。

## 适合您比特币使用方式的工具箱 {#plugins}

在 [2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}) 中，我们为插件奠定了基础。如今，这一基础正在发展为一个工具箱：保留对您有帮助的功能，让 Bitcoin-Safe 随着您的需求变化而调整。

日常自主托管可使用多款免费插件，包括 [Key Health]({{< ref-fallback "plugins/key-health" >}})，帮助您跟踪签名器活动并测试设备是否能够签名；还有 [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}})，让可信设备共享标签、消息和交易，以便协作签名。[Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) 则提供了另一种探索币历史记录的方式。

企业和工作流程更复杂的用户也可以选择付费插件。[Schedule]({{< ref-fallback "plugins/schedule" >}}) 帮助安排一次性或定期付款；付款到期时，由您自行审核、签名并广播交易。[Notifications]({{< ref-fallback "plugins/notifications" >}}) 可以将选定的钱包和应用提醒发送到电子邮件、日历、Nostr 或 Webhook 等渠道。这些工具让比特币融入日常工作，同时始终由您掌控。

## 需要时，与真人交流

自主托管过程中可能会出现一些问题，值得进行深入交流，而不只是再打开一个浏览器标签页。我们推出了[consulting]({{< ref-fallback "consulting" >}})服务，提供关于比特币、钱包安全和 Bitcoin-Safe 的一对一指导，无论您刚刚入门，还是正在考虑更高级的多重签名配置。

## 前方之路：2027 年及以后 {#vision}

我们的愿景是让 Bitcoin-Safe 成为管理冷存储的中心：个人能够轻松理解，家庭能够共同使用，企业也能将其融入自身流程。它应帮助人们了解自己持有什么资产、在需要行动时协调配合，并妥善管理实现自主托管所需的密钥和备份。

在 2027 年，我们希望继续朝这一愿景迈进：让日常操作更加清晰，强化长期密钥管理与协作工具，并为组织开发实用的工作流程。我们也希望 Bitcoin-Safe 能以更多人的母语触达他们。这些是未来的发展方向，并非对特定功能或日期的承诺；您的体验和反馈将帮助我们决定下一步的发展。

## 开放构建，携手支持

自由开源软件要长期发展，光有良好愿望还不够。它需要投入时间进行开发、审查、维护、翻译，以及耐心帮助用户。付费插件和咨询服务是我们让这项工作得以持续的一部分努力，同时我们也会继续让 Bitcoin-Safe 及其核心自主托管工具保持易于使用。

参与这项工作有很多方式：帮助他人入门，[告诉我们哪些地方可以改进](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [报告错误](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [改进翻译](https://hosted.weblate.org/engage/bitcoin-safe/)，或[支持项目]({{< ref-fallback "donate" >}})。每一份贡献都让项目的下一篇章成为可能。

感谢所有测试、翻译、贡献、捐赠和分享 Bitcoin-Safe 的朋友。让我们携手努力，让自主托管变得更加平易近人。

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">准备好探索 Bitcoin-Safe 2.5.0 了吗？</h2>
  <p class="mb-3">试用全新的仪表板，探索适合您冷存储之旅的工具。</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">下载 Bitcoin-Safe</a>
</div>
