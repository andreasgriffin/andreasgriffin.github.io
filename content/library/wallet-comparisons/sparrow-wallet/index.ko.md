---
title: "Bitcoin-Safe와 Sparrow Wallet 비교"
description: "지갑 설정, 보안 및 지원 기능 측면에서 Bitcoin-Safe와 Sparrow Wallet을 비교합니다."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| 기능 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| 단일 서명 설정 | ✅ [설정 마법사]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [지갑 설정](https://sparrowwallet.com/docs/quick-start.html) |
| 다중 서명 설정 및 테스트 | ✅ [수신 및 자기 자신에게 보내기 테스트]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [지갑 설정](https://sparrowwallet.com/features/); 테스트 검증 안 됨 |
| 하드웨어 및 다중 서명 | ✅ [하드웨어 및 다중 서명]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ 하드웨어 및 다중 서명 |
| 키 저장 | ✅ [하드웨어 서명기]({{< ref-fallback "library/hardware-signer-only" >}}) 메인넷에서는 하드웨어 서명기가 필요합니다 | 🟡 하드웨어 또는 소프트웨어 키 |
| 다중 서명 백업 PDF | ✅ [인쇄 가능한 디스크립터]({{< ref-fallback "library/pdf-export" >}}) | ✅ 인쇄 가능한 디스크립터 |
| 공동 서명자 공유 | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 PSBT 파일을 별도로 공유 |
| 열려 있는 지갑 검색 | ✅ [열려 있는 지갑 검색]({{< ref-fallback "library/search" >}}) | ✅ [열려 있는 지갑 검색](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| 트랜잭션 분석 | ✅ 코인 컨트롤, [자금 흐름]({{< ref-fallback "library/money-flow-diagram" >}}) 및 [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ 코인 컨트롤 및 트랜잭션 편집기 |
| 플러그인 | ✅ [플러그인]({{< ref-fallback "plugins" >}}) | ❌ 내장 기능만 제공 |
| 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}); Electrum 쿼리 없음 | 🟡 자체 Bitcoin Core 또는 Electrum |
| 기본적으로 비공개 동기화 | ✅ [컴팩트 필터]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [공개 서버](https://sparrowwallet.com/docs/quick-start.html); 자체 노드는 선택 사항 |
| 자체 노드 지원 | 🟡 [자체 피어 또는 서버]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core 또는 Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| 풀 노드 검증 | 🟡 자체 노드가 검증하며 필터는 검증하지 않습니다 | ✅ 자체 Bitcoin Core 노드를 통해 |
| 오픈 소스 | ✅ [오픈 소스](https://github.com/andreasgriffin/bitcoin-safe) | ✅ 오픈 소스 |
| 서명된 릴리스 | ✅ [서명된 릴리스]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [서명된 매니페스트](https://sparrowwallet.com/download/) |
| 재현 가능한 빌드 | 🟡 [Linux; Windows(서명 제거됨)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS는 해당되지 않음 | 🟡 [바이너리](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); 패키징 전 |
| 독립적인 검증 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ 모든 지갑 비교 보기]({{< ref-fallback "library/wallet-comparisons" >}})
