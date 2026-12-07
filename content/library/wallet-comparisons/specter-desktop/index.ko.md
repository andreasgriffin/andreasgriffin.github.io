---
title: "Bitcoin-Safe와 Specter Desktop 비교"
description: "지갑 설정, 보안 및 지원 기능 측면에서 Bitcoin-Safe와 Specter Desktop을 비교합니다."
draft: false
logo_url: "https://specter.solutions/assets/Specter_logo_1756046218246-Cuyd3_u2.png"
logo_name: "Specter Desktop"
---

# {{< page-title >}}

<div class="table-responsive">

| 기능 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Specter Desktop |
| --- | --- | --- |
| 단일 서명 설정 | ✅ [설정 마법사]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 기기 및 지갑 설정 |
| 다중 서명 설정 및 테스트 | ✅ [수신 및 자기 자신에게 보내기 테스트]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 지갑 및 백업 설정; 테스트는 검증되지 않음 |
| 하드웨어 및 다중 서명 | ✅ [하드웨어 및 다중 서명]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ 하드웨어 및 다중 서명 |
| 다중 서명 백업 PDF | ✅ [인쇄 가능한 디스크립터]({{< ref-fallback "library/pdf-export" >}}) | ✅ 인쇄 가능한 백업 |
| 공동 서명자 공유 | ✅ [동기화 및 채팅]({{< ref-fallback "plugins/sync-chat" >}}) | ❓ 채팅 문서화되지 않음 |
| 플러그인 | ✅ [플러그인]({{< ref-fallback "plugins" >}}) | ✅ [확장 기능](https://specter-desktop-docs.netlify.app/extensions/intro/) |
| 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}); Electrum 쿼리 없음 | 🟡 자체 노드 또는 Electrum 서버 |
| 기본 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ 백엔드에 따라 다름; Spectrum은 공개 서버 사용 |
| 자체 노드 지원 | 🟡 [자체 피어 또는 서버]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core 또는 Electrum](https://github.com/cryptoadvance/specter-desktop) |
| 풀 노드 검증 | 🟡 자체 노드는 검증하지만 필터는 검증하지 않음 | ✅ 자체 Bitcoin Core 노드를 통해 |
| 오픈 소스 | ✅ [오픈 소스](https://github.com/andreasgriffin/bitcoin-safe) | ✅ 오픈 소스 |
| 서명된 릴리스 | ✅ [서명된 릴리스]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 검증되지 않음 |
| 재현 가능한 빌드 | 🟡 [Linux; Windows(서명 제거됨)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS는 포함되지 않음 | ❌ 일부 Linux 빌드가 서로 다름 |
| 독립 검증 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/specter/) |
{ .table .table-striped .align-middle }

</div>

[모든 지갑 비교 보기]({{< ref-fallback "library/wallet-comparisons" >}})

