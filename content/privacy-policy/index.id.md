---
title: "Kebijakan Privasi"
description: "Kebijakan Privasi – Aplikasi Bitcoin-Safe, Situs Web"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/id/code-signing-policy/"
  - "/id/bitcoin-safe-privacy-policy/"
---

# Kebijakan Privasi

## Aplikasi Bitcoin-Safe

Program ini secara default menggunakan
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) untuk mengambil dan memindai data blockchain dari peer Bitcoin tanpa menanyakan alamat dompet ke server Electrum
- mengambil informasi biaya mempool dari [mempool.space](https://mempool.space/)

Anda dapat mengatur server Electrum, Esplora, atau RPC sendiri di pengaturan jaringan. Dompet yang sudah ada dapat mempertahankan pengaturan jaringan sebelumnya.

Saat mengaktifkan fitur Sync&Chat [default relays](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) digunakan untuk mentransmisikan data terenkripsi ke perangkat tepercaya yang Anda setujui. Anda dapat menentukan relay Anda sendiri di pengaturan Sync&Chat.

Peer Bitcoin dan layanan jaringan dapat melihat metadata koneksi seperti alamat IP Anda. Blok yang diminta serta server atau relay yang Anda pilih juga dapat memengaruhi privasi.

## Situs Web

Situs web ini tidak mengumpulkan data atau menyetel kuki.
