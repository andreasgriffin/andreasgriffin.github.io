---
title: "Bitcoin-Safe와 Electrum 비교"
description: "지갑 설정, 보안 및 지원 기능 측면에서 Bitcoin-Safe와 Electrum을 비교합니다."
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| 기능 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| 단일 서명 설정 | ✅ [설정 마법사]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 지갑 마법사 |
| 다중 서명 설정 및 테스트 | ✅ [수신 및 자신에게 보내기 테스트]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [수동 설정](https://electrum.readthedocs.io/en/latest/multisig.html): 서명자마다 지갑 하나씩 사용하고 공개 키 교환 |
| 하드웨어 및 다중 서명 | ✅ [하드웨어 및 다중 서명]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ 하드웨어 및 다중 서명 |
| 키 보관 | ✅ [하드웨어 서명 장치]({{< ref-fallback "library/hardware-signer-only" >}}) 메인넷에서 필수 | 🟡 하드웨어 또는 소프트웨어 키 |
| Lightning 결제 | ❌ 온체인만 지원 | ✅ Lightning |
| 공동 서명자 공유 | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ 공동 서명자 플러그인 |
| 라벨 동기화 | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ LabelSync 플러그인 |
| 플러그인 | ✅ [플러그인]({{< ref-fallback "plugins" >}}) | ✅ [플러그인](https://plugins.electrum.org/) |
| 비공개 동기화 | ✅ [압축 필터]({{< ref-fallback "library/compact-block-filters" >}}); Electrum에 쿼리하지 않음 | 🟡 자체 Electrum 서버 |
| 기본 비공개 동기화 | ✅ [압축 필터]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 기본적으로 공개 서버 사용 |
| 오픈 소스 | ✅ [오픈 소스](https://github.com/andreasgriffin/bitcoin-safe) | ✅ 오픈 소스 |
| 서명된 릴리스 | ✅ [서명된 릴리스]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [서명됨](https://electrum.org/download.html) |
| 재현 가능한 빌드 | 🟡 [Linux; Windows(서명 제거됨)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS는 해당 없음 | ✅ [릴리스 빌드](https://electrum.org/download.html) |
| 독립 검증 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[모든 지갑 비교 보기]({{< ref-fallback "library/wallet-comparisons" >}})
