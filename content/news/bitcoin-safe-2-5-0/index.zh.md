---
title: "Bitcoin-Safe 2.5.0：Proof-of-Keys 版本"
date: "2026-12-30"
draft: false
description: "更清晰的钱包仪表盘、更简单的支付流程、照顾密钥的新工具，以及对 2027 年比特币自托管的展望。"
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-0 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">发布公告</p>
    <h2 class="display-6 mb-3">更清晰地了解你的比特币，展望更广阔的自托管未来。</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0 让钱包的日常操作更加顺手，也让我们离这样一个目标更近了一步：让个人、家庭和企业都能安心管理自己的冷存储。</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">下载 Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">了解新版本</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">钱包焕然一新</h2><p class="mb-0">重新设计的仪表盘和更简单的发送流程，让你需要的信息更加醒目。</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">与你一起成长的工具</h2><p class="mb-0">免费的自托管插件和付费商业工具，支持不同的比特币使用方式。</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">展望 2027</h2><p class="mb-0">为冷存储打造一个长期的家园，以开放方式开发，由社区共同支持。</p></div></div></a></div>
</div>

## 让你感到熟悉的钱包 {#dashboard}

冷存储是为了长期保存而设计的，但每次打开钱包时，你也应该感到得心应手。重新设计的仪表盘将余额、历史记录和收款地址汇集在更清晰的界面中。分类让这些数字更有意义：家庭储蓄目标和企业储备都可以在这里拥有自己的位置。

![重新设计的 Bitcoin-Safe 钱包仪表盘，显示余额图表、分类、收款地址和交易历史](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

发送也更简单了。你可以直接在发送页面选择支出分类；想要简洁的支付流程时，可以保持输入面板折叠。如果想选择具体的币，只需展开面板，即可详细选择 UTXO。钱包列表、地址查询和分类控件的响应速度也更快了。

## 点滴改进，积少成多

更顺畅的扫描或更清晰的备份听起来或许只是小事，但正是这些细节让自托管在实际使用中更加舒心。

- **更好的二维码扫描：**在测试中，识别率从 25% 提高到 46%，同时 CPU 使用率降低了 44%。
- <strong>更多硬件选择：</strong>现已支持 [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) 和 [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}})。你还可以从签名设备菜单中查看固件和可用更新。
- <strong>重新设计的 [PDF 备份表]({{< ref-fallback "library/pdf-export" >}})：</strong>更新后的备份表可帮助你保存恢复钱包时可能需要的信息。它与[继承导出]({{< ref-fallback "library/inheritance-export" >}})和[余额报表]({{< ref-fallback "library/balance-statement" >}})相辅相成：前者帮助继承人了解你的钱包，后者提供 PDF 格式的余额概览。
- <strong>更简单的 macOS 安装方式：</strong>除了现有的下载选项，现在还可以通过 [Homebrew]({{< ref-fallback "download" >}}#macos) 使用一条命令轻松安装 Bitcoin-Safe。

## 适合你使用方式的工具箱 {#plugins}

我们在 [2.0 版本]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}})中引入了插件基础架构。如今，它正逐渐成为一个工具箱：保留对你有帮助的功能，让 Bitcoin-Safe 随着你的需求变化而调整。

日常自托管的免费插件包括 [Key Health]({{< ref-fallback "plugins/key-health" >}})，它可以帮助你跟踪签名设备的活动并测试设备是否仍能签名；还有 [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}})，帮助受信任的设备共享标签、消息和交易，以便协作签名。[Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) 则提供了另一种探索币的历史记录的方式。

企业和工作流程更复杂的用户也可以选择付费插件。[Schedule]({{< ref-fallback "plugins/schedule" >}}) 帮助管理一次性或定期付款；付款到期时，仍由你亲自审核、签名并广播交易。[Notifications]({{< ref-fallback "plugins/notifications" >}}) 可以将选定的钱包和应用提醒发送到电子邮件、日历、Nostr 或 webhook 等渠道。它们共同帮助你将比特币融入日常工作，同时让控制权留在你手中。

## 需要时，有人与你交流

自托管可能带来一些值得深入讨论的问题。我们推出了[咨询服务]({{< ref-fallback "consulting" >}})，就比特币、钱包安全和 Bitcoin-Safe 提供一对一指导，无论你刚刚入门，还是正在考虑更复杂的多签设置。

## 前方的路：2027 年及以后 {#vision}

我们的愿景是让 Bitcoin-Safe 成为管理冷存储的中心：个人能够理解，家庭可以共同使用，企业也能将它融入自己的流程。它应该帮助人们了解自己拥有的资产，在需要行动时协调合作，并照顾好让自托管成为可能的密钥和备份。

在 2027 年，我们希望继续朝这个愿景前进：让日常操作更加清晰，加强长期密钥管理和协作工具，并为组织开发实用的工作流程。我们也希望让更多人能够用自己的语言使用 Bitcoin-Safe。这些是前进的方向，而不是对具体功能或日期的承诺；你的使用体验和反馈将帮助我们决定未来的方向。

## 开放开发，共同支持

自由及开源软件要持续发展，需要的不只是良好的愿望，还需要时间来进行开发、审查、维护、翻译，以及耐心帮助用户。付费插件和咨询服务是我们让这些工作保持可持续的一部分，同时让 Bitcoin-Safe 及其核心自托管工具保持易于获取。

你可以通过许多方式参与：告诉我们哪些地方可以改进、报告问题、帮助他人入门、[改进翻译](https://hosted.weblate.org/engage/bitcoin-safe/)，或[支持项目]({{< ref-fallback "donate" >}})。每一份贡献都在帮助我们开启下一篇章。

感谢所有测试、翻译、贡献、捐赠和分享 Bitcoin-Safe 的朋友。让我们一起，让自托管变得更容易上手。

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">准备好体验 Bitcoin-Safe 2.5.0 了吗？</h2>
  <p class="mb-3">试试全新的仪表盘，发现适合你冷存储之旅的工具。</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">下载 Bitcoin-Safe</a>
</div>
