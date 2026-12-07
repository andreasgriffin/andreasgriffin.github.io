---
title: "Bitcoin-Safe vs Liana"
description: "Bitcoin-Safe와 Liana의 지갑 설정, 보안 및 지원 기능을 비교합니다."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| 기능 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| 단일 서명 설정 | ✅ [설정 마법사]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ 지갑 설정 |
| 다중 서명 설정 및 테스트 | ✅ [수신 및 자기 자신에게 보내기 테스트]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 정책 설정; 테스트 검증되지 않음 |
| 키 저장 | ✅ [하드웨어 서명 장치]({{< ref-fallback "library/hardware-signer-only" >}}) 메인넷에서 필수 | 🟡 하드웨어 또는 소프트웨어 키 |
| 하드웨어 지원 | ✅ [여러 제조업체]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Miniscript 호환 장치 |
| 다중 서명 백업 PDF | ✅ [인쇄 가능한 디스크립터]({{< ref-fallback "library/pdf-export" >}}) | 🟡 암호화된 디스크립터 파일 |
| Miniscript | ❌ 기본 정책 없음 | ✅ [지출 정책](https://lianawallet.com/) |
| 시간 잠금 복구 | ❌ 상속 개요만 제공 | ✅ 복구 경로 |
| 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}); Electrum 쿼리 없음 | 🟡 자체 노드; 다른 백엔드는 선택 사항 |
| 기본적으로 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ 확인되지 않음 |
| 플러그인 | ✅ [플러그인]({{< ref-fallback "plugins" >}}) | ❓ 문서화되지 않음 |
| 오픈 소스 | ✅ [오픈 소스](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [오픈 소스](https://github.com/wizardsardine/liana) |
| 서명된 릴리스 | ✅ [서명된 릴리스]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [서명된 체크섬](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| 재현 가능한 빌드 | 🟡 [Linux; Windows (서명 제거됨)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS는 해당되지 않음 | 🟡 [Linux 빌드](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); 서명되지 않은 Windows 및 macOS |
| 독립적 검증 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[모든 지갑 비교 보기]({{< ref-fallback "library/wallet-comparisons" >}})
