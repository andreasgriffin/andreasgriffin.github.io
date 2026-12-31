---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0: Proof-of-Keys 릴리스"
date: "2026-12-30"
draft: false
description: "더 명확해진 지갑 대시보드, 간편해진 결제, 키를 관리하는 새로운 방법, 그리고 2027년 비트코인 자기 보관을 향한 비전."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">릴리스 안내</p>
    <h2 class="display-6 mb-3">내 비트코인을 더 명확하게. 자기 보관을 위한 더 큰 비전.</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0은 일상적인 지갑 작업을 한층 더 자연스럽게 만들어 줍니다. 개인과 가족, 기업이 콜드 스토리지를 자신 있게 관리할 수 있는 미래에도 한 걸음 더 가까워집니다.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Bitcoin-Safe 다운로드</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">이번 릴리스 살펴보기</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">새로워진 지갑 화면</h2><p class="mb-0">새롭게 디자인된 대시보드와 간소화된 송금 흐름으로 필요한 정보에 더 쉽게 집중할 수 있습니다.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">함께 성장하는 도구</h2><p class="mb-0">무료 자기 보관 플러그인과 유료 비즈니스 도구가 다양한 비트코인 활용 방식을 지원합니다.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">2027년을 바라보며</h2><p class="mb-0">공개적으로 개발되고 커뮤니티의 지원으로 지속되는 장기 콜드 스토리지의 보금자리.</p></div></div></a></div>
</div>

## 집처럼 편안한 지갑 {#dashboard}

콜드 스토리지는 장기적인 사용을 위해 설계되었지만, 지갑을 열 때마다 편안함을 느낄 수 있어야 합니다. 새롭게 디자인된 대시보드는 잔액, 거래 내역, 수신 주소를 한눈에 더 명확하게 보여줍니다. 카테고리를 사용하면 숫자에 맥락을 더할 수 있습니다. 가족의 저축 목표와 기업의 준비금도 각각 별도의 항목으로 관리할 수 있습니다.

![잔액 차트, 카테고리, 수신 주소 및 거래 내역을 보여주는 새롭게 디자인된 Bitcoin-Safe 지갑 대시보드](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

송금도 한결 간편해졌습니다. 보내기 화면에서 바로 지출 카테고리를 선택하고, 깔끔한 결제 흐름을 원할 때는 입력 패널을 접어 둘 수 있습니다. 개별 코인을 선택하려면 패널을 펼쳐 세부 UTXO 선택 기능을 사용하면 됩니다. 지갑 목록, 주소 조회, 카테고리 제어 기능도 더 빨라졌습니다.

## 작은 변화가 모여 큰 차이를 만듭니다

더 매끄러운 스캔이나 더 명확한 백업은 대단한 변화처럼 들리지 않을 수 있습니다. 하지만 이런 순간들이 실제 사용에서 자기 보관을 더 편안하게 만들어 줍니다.

- **향상된 QR 스캔:** 테스트에서 인식률은 25%에서 46%로 향상되었고 CPU 사용량은 44% 감소했습니다.
- **더 다양한 하드웨어 선택지:** 이제 [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}})와 [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}})를 지원합니다. 서명 장치 메뉴에서 서명 장치 펌웨어와 사용 가능한 업데이트도 확인할 수 있습니다.
- **새롭게 디자인된 [PDF 백업 시트]({{< ref-fallback "library/pdf-export" >}}):** 지갑을 복구할 때 필요할 수 있는 정보를 담은 새 양식입니다. 상속인이 지갑을 이해하는 데 도움을 주는 [상속 내보내기]({{< ref-fallback "library/inheritance-export" >}})와 잔액의 PDF 개요를 제공하는 [잔액 명세서]({{< ref-fallback "library/balance-statement" >}})를 보완합니다.
- **macOS에서 더 쉬워진 설치:** [Homebrew]({{< ref-fallback "download" >}}#macos)를 사용하면 기존 다운로드 방식에 더해 한 번의 명령으로 Bitcoin-Safe를 간편하게 설치할 수 있습니다.

## 비트코인 사용 방식에 맞춘 도구 상자 {#plugins}

[2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}})에서 플러그인을 위한 기반을 마련했습니다. 이제 그 기반이 도구 상자로 발전하고 있습니다. 자신에게 도움이 되는 기능을 골라 사용하고, 필요가 바뀌면 Bitcoin-Safe가 그에 맞춰 적응하도록 하세요.

일상적인 자기 보관을 위한 무료 플러그인에는 서명 장치 활동을 추적하고 기기가 서명할 수 있는지 테스트하는 [Key Health]({{< ref-fallback "plugins/key-health" >}})와, 신뢰할 수 있는 기기끼리 라벨, 메시지, 거래를 공유해 공동 서명을 돕는 [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}})가 있습니다. [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}})는 보유 코인의 이력을 살펴볼 수 있는 또 다른 방법을 제공합니다.

더 복잡한 업무 흐름을 사용하는 기업과 개인은 유료 플러그인도 선택할 수 있습니다. [Schedule]({{< ref-fallback "plugins/schedule" >}})은 일회성 또는 정기 결제를 구성하는 데 도움을 줍니다. 결제 시점이 되면 사용자가 직접 검토하고 서명한 뒤 네트워크에 전파합니다. [Notifications]({{< ref-fallback "plugins/notifications" >}})는 선택한 지갑 및 앱 알림을 이메일, 캘린더, Nostr, 웹훅 등의 채널로 보낼 수 있습니다. 이 도구들은 사용자의 통제권을 유지하면서 비트코인을 업무 루틴에 자연스럽게 포함하도록 도와줍니다.

## 필요할 때 나누는 사람과의 대화

자기 보관을 하다 보면 브라우저 탭 하나를 더 여는 것만으로는 해결되지 않는 질문이 생길 수 있습니다. 이제 비트코인, 지갑 보안, Bitcoin-Safe에 관해 일대일 맞춤 안내를 제공하는 [컨설팅]({{< ref-fallback "consulting" >}})을 시작했습니다. 처음 시작하는 분부터 고급 멀티시그 구성을 고민하는 분까지 이용할 수 있습니다.

## 앞으로의 여정: 2027년과 그 이후 {#vision}

우리의 비전은 Bitcoin-Safe를 콜드 스토리지 관리를 위한 중심 공간으로 만드는 것입니다. 개인이 이해할 수 있고, 가족이 함께 사용할 수 있으며, 기업이 자체 업무 절차에 통합할 수 있는 도구를 지향합니다. 사용자가 보유 자산을 파악하고, 행동이 필요할 때 서로 조율하며, 자기 보관을 가능하게 하는 키와 백업을 잘 관리하도록 도와야 합니다.

2027년에는 일상 작업을 더 명확하게 만들고, 장기적인 키 관리와 협업 도구를 강화하며, 조직을 위한 실용적인 업무 흐름을 개발해 이 비전을 향해 계속 나아가고자 합니다. 또한 더 많은 사람이 자신의 언어로 Bitcoin-Safe를 이용할 수 있기를 바랍니다. 이는 여정의 방향이지 특정 기능이나 일정에 대한 약속은 아닙니다. 여러분의 경험과 피드백이 다음 단계를 만들어 가는 데 도움이 될 것입니다.

## 공개적으로 만들고, 함께 지원합니다

무료 오픈 소스 소프트웨어가 오래 지속되려면 좋은 의도만으로는 부족합니다. 개발, 검토, 유지 관리, 번역, 그리고 사람들을 돕는 꾸준한 노력에 시간이 필요합니다. 유료 플러그인과 컨설팅은 Bitcoin-Safe와 핵심 자기 보관 도구를 계속 이용하기 쉽게 유지하면서 이러한 작업을 지속 가능하게 만들기 위한 노력의 일부입니다.

함께할 수 있는 방법은 다양합니다. 누군가의 시작을 돕거나, [개선할 점을 알려 주거나](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [버그를 신고하거나](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [번역을 개선하거나](https://hosted.weblate.org/engage/bitcoin-safe/), [프로젝트를 후원할 수 있습니다]({{< ref-fallback "donate" >}}). 모든 기여가 다음 장을 가능하게 합니다.

Bitcoin-Safe를 테스트하고, 번역하고, 기여하고, 후원하고, 공유해 주신 모든 분께 감사드립니다. 함께 자기 보관을 조금 더 쉽게 만들어 갑시다.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Bitcoin-Safe 2.5.0을 살펴볼 준비가 되셨나요?</h2>
  <p class="mb-3">새 대시보드를 직접 사용해 보고 나만의 콜드 스토리지 여정에 맞는 도구를 찾아보세요.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Bitcoin-Safe 다운로드</a>
</div>
