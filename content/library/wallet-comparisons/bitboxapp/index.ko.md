---
title: "Bitcoin-Safe와 BitBoxApp 비교"
description: "지갑 설정, 보안 및 지원 기능 측면에서 Bitcoin-Safe와 BitBoxApp을 비교합니다."
draft: false
logo_url: "https://bitbox.swiss/assets/favicons/favicon-196-be2bf1dec26f852b949102c2bac31743.png"
logo_name: "BitBox"
---

# {{< page-title >}}

<div class="table-responsive">

| 기능 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BitBoxApp |
| --- | --- | --- |
| 단일 서명 설정 | ✅ [설정 마법사]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 앱 내 안내 |
| 다중 서명 설정 및 테스트 | ✅ [수신 및 자기 자신에게 보내기 테스트]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 타사 앱 필요 |
| 키 저장 | ✅ [하드웨어 서명기]({{< ref-fallback "library/hardware-signer-only" >}}) 메인넷에서 필수 | ✅ BitBox에 저장된 키 |
| 하드웨어 지원 | ✅ [여러 제조업체]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 BitBox 기기 |
| 멀티시그 백업 PDF | ✅ [인쇄 가능한 디스크립터]({{< ref-fallback "library/pdf-export" >}}) | — 타사 앱 필요 |
| 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}); Electrum 쿼리 없음 | 🟡 [자체 Electrum 서버](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing); 다른 서버 제거 |
| 기본 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [BitBox 서버](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing) |
| 플러그인 | ✅ [플러그인]({{< ref-fallback "plugins" >}}) | ❓ 문서화되지 않음 |
| 오픈 소스 | ✅ [오픈 소스](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [오픈 소스](https://bitbox.swiss/bitbox02/security-features/) |
| 서명된 릴리스 | ✅ [서명된 릴리스]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 검증되지 않음 |
| 재현 가능한 빌드 | 🟡 [Linux; Windows(서명 제거됨)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS는 해당 없음 | ❓ 검증되지 않음 |
| 독립 검증 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ 검증되지 않음 |
{ .table .table-striped .align-middle }

</div>

[모든 지갑 비교 보기]({{< ref-fallback "library/wallet-comparisons" >}})
