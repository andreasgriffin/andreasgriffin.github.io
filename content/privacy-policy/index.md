---
title: "Privacy Policy"
description: "Privacy Policy – Bitcoin-Safe app, Website"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/privacy-policy/"
  - "/code-signing-policy/"
  - "/bitcoin-safe-privacy-policy/"
  - "/en/code-signing-policy/"
  - "/en/bitcoin-safe-privacy-policy/"
---

# Privacy Policy

## Bitcoin-Safe app

This program uses by default
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) to fetch and scan blockchain data through Bitcoin peers, without querying an Electrum server for wallet addresses
- fetches mempool fee information from [mempool.space](https://mempool.space/)

You can configure your own Electrum, Esplora, or RPC server in "Network settings". Existing wallets may retain their previous network settings.

When enabling the Sync&Chat feature [default relays](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) are used to transmit encrypted data to your approved trusted devices. You can specify your own relay(s) in the Sync&Chat settings.

Bitcoin peers and network services can see connection metadata such as your IP address. Requested blocks and the servers or relays you choose can also affect privacy.

## Website

This website collects no data and sets no cookies.
