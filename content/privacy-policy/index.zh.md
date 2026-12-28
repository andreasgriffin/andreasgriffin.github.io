---
title: "隐私政策"
description: "隐私政策 – Bitcoin-Safe 应用, 网站"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/zh/code-signing-policy/"
  - "/zh/bitcoin-safe-privacy-policy/"
---

# 隐私政策

## Bitcoin-Safe 应用

本程序默认使用：
- 使用 [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) 从比特币节点获取并在本地扫描区块链数据，无需向 Electrum 服务器查询钱包地址
- 从 [mempool.space](https://mempool.space/) 获取 mempool 费用信息

您可以在网络设置中配置自己的 Electrum、Esplora 或 RPC 服务器。现有钱包可能保留之前的网络设置。

启用 Sync&Chat 功能时，会使用 [默认中继](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) 将加密数据传输到您已批准的可信设备。您可以在 Sync&Chat 设置中指定您自己的中继。

比特币节点和网络服务可能看到您的 IP 地址等连接元数据。请求的区块以及您选择的服务器或中继也可能影响隐私。

## 网站

本网站不收集任何数据，也不设置 Cookie。
