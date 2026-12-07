---
title: "Bitcoin-Safe와 Blockstream Green 비교"
description: "Bitcoin-Safe와 Blockstream Green의 지갑 설정, 보안 및 지원 기능을 비교합니다."
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| 기능 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Blockstream 앱 |
| --- | --- | --- |
| 단일 서명 설정 | ✅ [설정 마법사]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 지갑 및 Jade 설정 |
| 다중 서명 설정 및 테스트 | ✅ [수신 및 자기 자신에게 보내기 테스트]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [2FA 설정](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account); 테스트 검증 안 됨 |
| 키 보관 | ✅ [하드웨어 서명 장치]({{< ref-fallback "library/hardware-signer-only" >}}) 메인넷에서 필수 | 🟡 Jade 또는 소프트웨어 키 |
| 하드웨어 지원 | ✅ [여러 제조업체]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade; 플랫폼에 따라 다름 |
| 다중 서명 백업 PDF | ✅ [인쇄 가능한 디스크립터]({{< ref-fallback "library/pdf-export" >}}) | 🟡 계정 유형에 따라 다름 |
| 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}); Electrum 쿼리 없음 | 🟡 [자체 Electrum 서버](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) 단일 서명용 |
| 기본 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ 설정 필요 |
| 플러그인 | ✅ [플러그인]({{< ref-fallback "plugins" >}}) | ❓ 문서화되지 않음 |
| 오픈 소스 | ✅ [오픈 소스](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [오픈 소스](https://github.com/Blockstream/green_qt) |
| 서명된 릴리스 | ✅ [서명된 릴리스]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 검증되지 않음 |
| 재현 가능한 빌드 | 🟡 [Linux; Windows (서명 제거됨)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS는 해당 범위에 포함되지 않음 | ❌ 일부 Linux 빌드는 차이가 있음 |
| 독립 검증 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[모든 지갑 비교 보기]({{< ref-fallback "library/wallet-comparisons" >}})
