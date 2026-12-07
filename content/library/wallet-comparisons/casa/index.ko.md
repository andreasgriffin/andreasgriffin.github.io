---
title: "Bitcoin-Safe와 Casa 비교"
description: "Bitcoin-Safe와 Casa의 멀티시그 설정, 개인정보 보호, 복구 및 비용을 비교합니다."
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| 기능 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| 단일 서명 설정 | ✅ [설정 마법사]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| 멀티시그 설정 및 테스트 | ✅ [받기 및 자기 자신에게 보내기 테스트]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 안내형 설정; 테스트는 검증되지 않음 |
| 개인 지원 | 🟡 가이드 제공; 도움은 직접 마련해야 함 | ✅ 포함; 요금제에 따라 다름 |
| 서비스 제공자가 키를 보유함 | ✅ 아니요; 키 보유자를 직접 선택합니다 | 🟡 예; 복구 키 |
| 제공자 없이 지출 | ✅ 예; 선택한 서명자들이 임계값을 충족함 | ✅ 예, 개별 볼트의 경우 |
| 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}); Electrum 쿼리 없음 | ❓ 제공자가 지갑 데이터를 처리함 |
| 기본 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ 동기화 방식은 검증되지 않음 |
| 개인정보 보호 | ✅ 커스터디 계정이 필요하지 않음 | 🟡 계정 및 지갑 데이터가 공유됨 |
| 비용 | ✅ 무료 소프트웨어; 하드웨어는 추가 비용 | 🟡 유료 볼트; Casa Pay는 무료 |
| 상속 | 🟡 [인쇄 가능한 개요]({{< ref-fallback "library/inheritance-export" >}}); 관리형 서비스 없음 | ✅ [상속 서비스](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv); 요금제에 따라 다름 |
| 복구 정보 | ✅ [디스크립터 PDF]({{< ref-fallback "library/pdf-export" >}}) 및 [상속 개요]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [자기주권 복구](https://casa.io/vault) |
| 오픈 소스 | ✅ [오픈 소스](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [클로즈드 소스 앱](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| 서명된 릴리스 | ✅ [서명된 릴리스]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 검증되지 않음 |
| 재현 가능한 빌드 | 🟡 [Linux; Windows(서명 제거됨)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS는 다루지 않음 | ❓ 검증되지 않음 |
| 독립 검증 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[모든 지갑 비교 보기]({< ref "library/wallet-comparisons" >})
