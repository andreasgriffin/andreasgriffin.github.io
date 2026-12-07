---
title: "Bitcoin-Safe와 Ledger Wallet 비교"
description: "지갑 설정, 보안 및 지원 기능 측면에서 Bitcoin-Safe와 Ledger Wallet을 비교합니다."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| 기능 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| 단일 서명 설정 | ✅ [설정 마법사]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 기기 및 계정 설정 |
| 다중 서명 설정 및 테스트 | ✅ [수신 및 자기 주소로 보내기 테스트]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 타사 앱 필요 |
| 키 저장 | ✅ [하드웨어 서명 장치]({{< ref-fallback "library/hardware-signer-only" >}}) 메인넷에서 필수 | ✅ Ledger에 저장된 키 |
| 하드웨어 지원 | ✅ [여러 제조업체]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Ledger 기기 |
| 다중 서명 백업 PDF | ✅ [인쇄 가능한 디스크립터]({{< ref-fallback "library/pdf-export" >}}) | — 타사 앱 필요 |
| 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}); Electrum 쿼리 없음 | ❌ [Ledger 탐색기](https://support.ledger.com/article/360012207759-zd); [자체 노드 미지원](https://support.ledger.com/article/360017551659-zd) |
| 기본 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Ledger 탐색기](https://support.ledger.com/article/360012207759-zd) |
| 플러그인 | ✅ [플러그인]({{< ref-fallback "plugins" >}}) | ❓ 문서화되지 않음 |
| 오픈 소스 | ✅ [오픈 소스](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [소스 코드 제공](https://github.com/LedgerHQ/ledger-live); 라이선스 확인 안 됨 |
| 서명된 릴리스 | ✅ [서명된 릴리스]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 확인되지 않음 |
| 재현 가능한 빌드 | 🟡 [Linux; Windows(서명 제거됨)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS는 해당 없음 | ❓ 확인되지 않음 |
| 독립적인 검증 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ 확인되지 않음 |
{ .table .table-striped .align-middle }

</div>

[모든 지갑 비교 보기]({{< ref-fallback "library/wallet-comparisons" >}})
