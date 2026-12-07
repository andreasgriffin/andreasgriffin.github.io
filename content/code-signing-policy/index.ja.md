---
title: "コード署名ポリシーと Bitcoin-Safe プライバシーポリシー"
description: "コード署名ポリシー"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
---


## コード署名ポリシー


無料のコード署名は [SignPath.io](https://about.signpath.io/) により提供され、証明書は [SignPath Foundation](https://signpath.org/) によって発行されます。


## プライバシーポリシー
このプログラムはデフォルトで以下を使用します
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) を使い、Bitcoin ピアから取得したデータをローカルでスキャンします。ウォレットのアドレスを Electrum サーバーに問い合わせません
- [mempool.space](https://mempool.space/) からメンプールの手数料情報を取得します

ネットワーク設定では独自の Electrum、Esplora、RPC サーバーを設定できます。既存のウォレットには以前のネットワーク設定が残る場合があります。

Sync&Chat 機能を有効にすると、[デフォルトのリレー](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) が暗号化されたデータを承認済みの信頼できるデバイスに送信するために使用されます。自身のリレーは Sync&Chat 設定で指定できます。

Bitcoin ピアやネットワークサービスは、IP アドレスなどの接続メタデータを確認できます。要求したブロックや選択したサーバー・リレーもプライバシーに影響する場合があります。
