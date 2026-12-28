---
title: "개인정보 처리방침"
description: "개인정보 처리방침 – Bitcoin-Safe 앱, 웹사이트"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/ko/code-signing-policy/"
  - "/ko/bitcoin-safe-privacy-policy/"
---

# 개인정보 처리방침

## Bitcoin-Safe 앱

이 프로그램은 기본적으로 다음을 사용합니다:
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}})를 사용해 Bitcoin 피어에서 받은 블록체인 데이터를 로컬에서 검색하며, Electrum 서버에 지갑 주소를 질의하지 않습니다
- [mempool.space](https://mempool.space/)에서 mem풀 수수료 정보를 가져옵니다

네트워크 설정에서 자체 Electrum, Esplora 또는 RPC 서버를 설정할 수 있습니다. 기존 지갑은 이전 네트워크 설정을 유지할 수 있습니다.

Sync&Chat 기능을 활성화하면 승인된 신뢰할 수 있는 기기들로 암호화된 데이터를 전송하기 위해 [default relays](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py)가 사용됩니다. Sync&Chat 설정에서 자신의 릴레이를 지정할 수 있습니다.

Bitcoin 피어와 네트워크 서비스는 IP 주소와 같은 연결 메타데이터를 볼 수 있습니다. 요청한 블록과 선택한 서버 또는 릴레이도 개인정보 보호에 영향을 줄 수 있습니다.

## 웹사이트

이 웹사이트는 데이터를 수집하지 않으며 쿠키를 설정하지 않습니다.
