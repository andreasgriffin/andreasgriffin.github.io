---
title: "Bitcoin-Safe vs BlueWallet"
description: "지갑 설정, 보안 및 지원 기능 측면에서 Bitcoin-Safe와 BlueWallet을 비교합니다."
draft: false
logo_url: "https://bluewallet.io/uploads/favicon.png"
logo_name: "BlueWallet"
---

# {{< page-title >}}

<div class="table-responsive">

| 기능 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BlueWallet |
| --- | --- | --- |
| 단일 서명 설정 | ✅ [설정 마법사]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 지갑 설정 |
| 멀티시그 설정 및 테스트 | ✅ [수신 및 자기 자신에게 보내기 테스트]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Vault 설정](https://bluewallet.io/docs/multisig-wallet/); 테스트 검증 안 됨 |
| 키 저장 | ✅ [하드웨어 서명 장치]({{< ref-fallback "library/hardware-signer-only" >}}) 메인넷에서 필수 | 🟡 소프트웨어 또는 하드웨어 키 |
| 하드웨어 지원 | ✅ [여러 제조업체]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [PSBT 서명 장치](https://bluewallet.io/docs/multisig-wallet/) |
| 멀티시그 백업 PDF | ✅ [인쇄 가능한 디스크립터]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Vault 및 watch-only 백업 |
| 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}); Electrum 쿼리 없음 | 🟡 [자체 Electrum 서버](https://bluewallet.io/desktop-bitcoin-wallet/) |
| 기본 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ 검증되지 않음 |
| 플러그인 | ✅ [플러그인]({{< ref-fallback "plugins" >}}) | ❓ 문서화되지 않음 |
| 오픈 소스 | ✅ [오픈 소스](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [오픈 소스](https://github.com/BlueWallet/BlueWallet) |
| 서명된 릴리스 | ✅ [서명된 릴리스]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 검증되지 않음 |
| 재현 가능한 빌드 | 🟡 [Linux; Windows (서명 제거됨)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS는 대상에 포함되지 않음 | 🟡 Android: 배포 출처에 따라 다름 |
| 독립 검증 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/mobile/io.bluewallet.bluewallet/): 엇갈린 결과 |
{ .table .table-striped .align-middle }

</div>

[모든 지갑 비교 보기]({{< ref-fallback "library/wallet-comparisons" >}})

