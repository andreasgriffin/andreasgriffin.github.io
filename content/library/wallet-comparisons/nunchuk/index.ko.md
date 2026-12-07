---
title: "Bitcoin-Safe와 Nunchuk 비교"
description: "지갑 설정, 보안 및 지원 기능 측면에서 Bitcoin-Safe와 Nunchuk을 비교합니다."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| 기능 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| 단일 서명 설정 | ✅ [설정 마법사]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 지갑 설정 |
| 다중 서명 설정 및 테스트 | ✅ [수신 및 자기 자신에게 보내기 테스트]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [다중 서명 설정](https://resources.nunchuk.io/getting-started/multidevicemultisig/); 테스트는 검증되지 않음 |
| 키 보관 | ✅ [하드웨어 서명 장치]({{< ref-fallback "library/hardware-signer-only" >}}) 메인넷에서 필요함 | 🟡 하드웨어 또는 소프트웨어 키 |
| 하드웨어 지원 | ✅ [여러 제조업체]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [여러 방식 지원](https://nunchuk.io/learn/multi-vendor-multisig-guide); 기기에 따라 다름 |
| 다중 서명 백업 PDF | ✅ [인쇄 가능한 디스크립터]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [설정 내보내기](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ 기본 정책 미지원 | 🟡 [온체인 상속](https://nunchuk.io/en/faq) |
| 공동 서명자 협업 | ✅ [동기화 및 채팅]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [앱 내 채팅](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}); Electrum 쿼리 없음 | 🟡 [Electrum을 통한 자체 노드](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| 기본적으로 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ 확인되지 않음 |
| 지원형 다중 서명 | ❌ 지원 서비스 없음; [인쇄 가능한 개요]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [유료 지원 플랜](https://nunchuk.io/en/faq); 무료 자체 관리 옵션 |
| 플러그인 | ✅ [플러그인]({{< ref-fallback "plugins" >}}) | ❓ 문서화되지 않음 |
| 오픈 소스 | ✅ [오픈 소스](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [오픈 소스](https://github.com/nunchuk-io/nunchuk-desktop) |
| 서명된 릴리스 | ✅ [서명된 릴리스]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [서명된 체크섬](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| 재현 가능한 빌드 | 🟡 [Linux; Windows(서명 제거됨)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS는 해당 없음 | 🟡 [Linux 안내](https://github.com/nunchuk-io/nunchuk-desktop) |
| 독립 검증 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): 결과가 엇갈림 |
{ .table .table-striped .align-middle }

</div>

[모든 지갑 비교 보기]({{< ref-fallback "library/wallet-comparisons" >}})
