---
title: "Bitcoin-Safe와 Wasabi Wallet 비교"
description: "지갑 설정, 보안 및 지원 기능 측면에서 Bitcoin-Safe와 Wasabi Wallet을 비교합니다."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| 기능 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| 단일 서명 설정 | ✅ [설정 마법사]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 지갑 및 하드웨어 설정 |
| 다중 서명 설정 및 테스트 | ✅ [수신 및 자기 자신에게 보내기 테스트]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ 기본 다중 서명 기능 없음 |
| 키 보관 | ✅ [하드웨어 서명 장치]({{< ref-fallback "library/hardware-signer-only" >}}) 메인넷에서 필요함 | 🟡 CoinJoin에는 하드웨어 또는 핫 키 필요 |
| 하드웨어 지원 | ✅ [여러 제조업체]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); USB만 지원 |
| 다중 서명 백업 PDF | ✅ [인쇄 가능한 디스크립터]({{< ref-fallback "library/pdf-export" >}}) | — 기본 다중 서명 기능 없음 |
| 프라이버시 보호 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}); Electrum 쿼리 없음 | ✅ [컴팩트 필터](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| 기본 프라이버시 보호 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ 컴팩트 필터 |
| CoinJoin | ❌ 포함되지 않음 | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| 하드웨어 키 CoinJoin | — CoinJoin 미포함 | ❌ [핫 키 필요](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| 플러그인 | ✅ [플러그인]({{< ref-fallback "plugins" >}}) | ❓ 문서화되지 않음 |
| 오픈 소스 | ✅ [오픈 소스](https://github.com/andreasgriffin/bitcoin-safe) | ✅ 오픈 소스 |
| 서명된 릴리스 | ✅ [서명된 릴리스]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 검증되지 않음 |
| 재현 가능한 빌드 | 🟡 [Linux; Windows(서명 제거됨); macOS는 다루지 않음]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [빌드 안내](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| 독립 검증 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): 결과가 엇갈림 |
{ .table .table-striped .align-middle }

</div>

[모든 지갑 비교 보기]({{< ref-fallback "library/wallet-comparisons" >}})
