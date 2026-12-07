---
title: "Bitcoin-Safe와 Unchained 비교"
description: "멀티시그 설정, 개인정보 보호, 복구 및 비용 측면에서 Bitcoin-Safe와 Unchained를 비교합니다."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| 기능 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| 단일 서명 설정 | [설정 마법사]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | 멀티시그 중심 온보딩 |
| 멀티시그 설정 및 테스트 | [수신 및 자체 전송 테스트]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [설정 가이드](https://diy.unchained.com/build-a-vault); 테스트는 검증되지 않음 |
| 개인 지원 | 가이드 제공; 도움은 직접 마련해야 함 | 컨시어지 지원 제공 |
| 서비스 제공자가 키를 보유하는가 | 아니요; 키 보유자를 직접 선택 | 예; 볼트 키 하나 |
| 서비스 제공자 없이 지출 | 예; 선택한 서명자가 임계값 충족 | 예; 고객이 키 두 개 보유 |
| 비공개 동기화 | [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}); Electrum 쿼리 없음 | 제공자가 공개 키를 수신 |
| 기본 비공개 동기화 | [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}) | 동기화 방식은 검증되지 않음 |
| 개인정보 보호 | 수탁 계정 불필요 | 계정, 신분증 및 공개 키 |
| 비용 | 무료 소프트웨어; 하드웨어 비용 별도 | 유료 볼트; 컨시어지 서비스 별도 |
| 상속 | [인쇄 가능한 개요]({{< ref-fallback "library/inheritance-export" >}}); 관리형 서비스 없음 | [상속 프로토콜](https://help.unchained.com/unchained-inheritance-materials) |
| 복구 정보 | [디스크립터 PDF]({{< ref-fallback "library/pdf-export" >}}) 및 [상속 개요]({{< ref-fallback "library/inheritance-export" >}}) | 구성 파일 및 [Caravan](https://help.unchained.com/what-is-caravan) |
| 오픈 소스 | [오픈 소스](https://github.com/andreasgriffin/bitcoin-safe) | 호스팅 플랫폼; [Caravan](https://help.unchained.com/what-is-caravan)은 오픈 소스 |
| 서명된 릴리스 | [서명된 릴리스]({{< ref-fallback "library/reproducibility-and-security" >}}) | — 호스팅 서비스 |
| 재현 가능한 빌드 | [Linux; Windows(서명 제거됨)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS는 포함되지 않음 | — 호스팅 서비스 |
| 독립적 검증 | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — 호스팅 서비스 |
{ .table .table-striped .align-middle }

</div>

[모든 지갑 비교 보기]({{< ref-fallback "library/wallet-comparisons" >}})
