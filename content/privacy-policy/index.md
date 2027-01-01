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

### Wallet and financial-account metadata

Bitcoin-Safe stores wallet state and related metadata in a local wallet database on your device. Depending on the wallets and features you use, this can include:

- Wallet and account names and account structure.
- Output descriptors, extended public keys (xpubs), master fingerprints, derivation paths, and signer configuration.
- Receive and change addresses, transaction IDs and history, unspent transaction outputs (UTXOs), balances, and related blockchain state.
- Address and transaction labels, coin categories, notes or memos, and other wallet metadata.
- Public account metadata imported from supported wallet applications or wallet backup files.

This information can reveal wallet ownership, balances, financial activity, or relationships between addresses. It can be sensitive financial information even when it consists of public keys or public blockchain data rather than private keys or recovery phrases.

### Local wallet database and encryption

The wallet database stays on your device. **Bitcoin-Safe never uploads the wallet database itself to a website.** The database is not sent to Bitcoin-Safe's website or uploaded as a database file to another website.

If you set a wallet password, the wallet data stored on your device is encrypted using that password. If you do not set a wallet password, this password-based encryption is not enabled. Keep your device and any exported wallet files or backups secure.

The fact that the database is not uploaded does not mean that no individual wallet-related information is ever transmitted. Some network connections and optional features send specific requests or encrypted messages, as described below. Those transmissions are separate from uploading the local wallet database.

### Network services and optional features

- **Bitcoin peers and fee information:** Bitcoin-Safe uses Bitcoin peers to retrieve and scan blockchain data with Compact Block Filters, without querying an Electrum server for wallet addresses by default. It also requests fee information from [mempool.space](https://mempool.space/). These services can observe connection metadata such as your IP address and the network requests they receive.
- **Custom servers:** If you configure an Electrum, Esplora, or RPC server, Bitcoin-Safe sends that server the requests needed for the wallet functions you use. Depending on the server and protocol, the operator may be able to see wallet-related information such as addresses, scripts, transaction IDs, or activity associated with your connection.
- **Sync & Chat:** If you enable Sync & Chat, Bitcoin-Safe sends separate encrypted synchronization and collaboration messages to the configured relay servers so that your approved devices can exchange information. This is not an upload of the wallet database. Relay operators may still observe connection metadata, such as IP addresses, connection times, and traffic patterns. You can configure your own relays in the feature's settings.
- **Third-party plugins:** Plugins may be granted access to wallet information, including labels, addresses, and transactions. A plugin may process or transmit information it can access according to its functionality and its publisher's practices. Install plugins only from publishers you trust and review their privacy information.
- **Imports and exports:** Files you choose to import are processed by Bitcoin-Safe for the requested import. Exported wallet files and backups are separate copies and may contain sensitive wallet or account metadata; protect them carefully.

The Bitcoin-Safe project does not control the privacy practices of external node operators, server providers, relay operators, or third-party plugin publishers. Their own policies and settings apply when you use their services.

## Website

This website collects no data and sets no cookies.
