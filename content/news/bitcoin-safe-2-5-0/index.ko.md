---
title: "Bitcoin-Safe 2.5.0: 키 증명 출시"
date: "2026-12-30"
draft: false
description: "더 명확한 지갑 대시보드, 더 쉬운 결제, 키를 관리하는 새로운 방법, 2027년 비트코인 ​​자체 보관에 대한 비전입니다."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
<p class="text-uppercase text-muted fw-semibold mb-2">출시 발표</p>
<h2 class="display-6 mb-3">비트코인을 더욱 명확하게 보여줍니다. 자기 양육권에 대한 더 큰 비전.</h2>
<p class="lead mb-4">Bitcoin-Safe 2.5.0은 일상적인 지갑 작업을 좀 더 자연스럽게 만듭니다. 또한 개인, 가족, 기업이 안심하고 냉장 보관을 관리할 수 있는 장소에 더 가까워졌습니다.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
<a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">비트코인 안전</a>다운로드
<a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button"></a>릴리스 살펴보기
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
<div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">지갑에 대한 새로운 시각</h2><p class="mb-0">새롭게 디자인된 대시보드와 더욱 단순해진 전송 흐름을 통해 필요한 사항에 집중할 수 있습니다.</p></div></div></a></div>
<div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">당신과 함께 성장하는 도구</h2><p class="mb-0">무료 자기 관리형 플러그인과 유료 비즈니스 도구는 비트코인을 사용하는 다양한 방법을 지원합니다.</p></div></div></a></div>
<div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">2027년을 기대하고 있습니다.</h2><p class="mb-0">개방형으로 구축되고 커뮤니티에 의해 유지되는 냉장 보관을 위한 장기 주택입니다.</p></div></div></a></div>
</div>

## 집처럼 느껴지는 지갑{#dashboard}

냉장 보관은 장기간 보관할 수 있도록 설계되었지만 지갑을 열 때마다 집에 있는 듯한 편안함을 느낄 수 있습니다. 새롭게 디자인된 대시보드는 잔액, 내역, 수신 주소를 더욱 명확하게 보여줍니다. 카테고리는 이러한 수치에 맥락을 제공하는 데 도움이 됩니다. 가족 저축 목표와 사업 준비금은 각각 그림에서 고유한 위치를 가질 수 있습니다.

![잔액 차트, 카테고리, 수신 주소 및 거래 내역을 표시하는 새롭게 디자인된 비트코인 ​​안전 지갑 대시보드](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

전송도 더욱 간편해졌습니다. 깔끔한 결제 흐름을 원할 경우 보내기 화면에서 직접 지출 카테고리를 선택하고 입력 패널을 접은 상태로 두세요. 개별 코인을 선택하고 싶다면 확장하여 상세한 UTXO 선택을 하세요. 지갑 목록, 주소 조회, 카테고리 관리도 더 빨라졌습니다.

## 작은 것들이 합쳐지면

보다 원활한 스캔이나 보다 명확한 백업은 드라마틱하게 들리지 않을 수도 있지만 실제로는 자체 보관을 더욱 편안하게 만드는 순간입니다.

-**향상된 QR 스캔:**감지는 테스트에서 25%에서 46%로 향상되었으며 CPU 사용량은 44% 감소했습니다.
-**더 많은 하드웨어 선택:**[Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}})및[Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}})가 이제 지원됩니다. 서명자 메뉴에서 서명자 펌웨어 및 사용 가능한 업데이트를 확인할 수도 있습니다.
-**새롭게 디자인된[PDF 백업 시트]({{< ref-fallback "library/pdf-export" >}}):**지갑을 복구할 때 필요할 수 있는 정보를 담은 새로워진 시트입니다. 상속인이 지갑을 이해하는 데 도움이 되는[상속 내보내기]({{< ref-fallback "library/inheritance-export" >}})와 잔액에 대한 PDF 개요를 제공하는[잔액 명세서]({{< ref-fallback "library/balance-statement" >}})를 보완합니다.
-**macOS에 설치하는 더 쉬운 방법:**[Homebrew]({{< ref-fallback "download" >}}#macos)는 기존 다운로드 옵션과 함께 Bitcoin-Safe의 원활한 단일 명령 설치를 제공합니다.

## 비트코인 ​​{#plugins}를 사용하는 방법을 위한 도구 상자

[2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}})에서는 플러그인의 기반을 도입했습니다. 그 기반은 도구 상자가 되고 있습니다. 귀하에게 도움이 되는 기능을 유지하고 귀하의 요구 사항 변화에 따라 Bitcoin-Safe가 적응할 수 있도록 하십시오.

일상적인 자체 관리를 위해 무료 플러그인에는 서명자 활동을 추적하고 장치가 서명할 수 있는지 테스트하는 데 도움이 되는[Key Health]({{< ref-fallback "plugins/key-health" >}})와 신뢰할 수 있는 장치가 공동 서명을 위해 레이블, 메시지 및 트랜잭션을 공유하는 데 도움이 되는[동기화 및 채팅]({{< ref-fallback "plugins/sync-chat" >}})가 포함됩니다.[지갑 그래프]({{< ref-fallback "plugins/wallet-graph" >}})는 코인의 역사를 탐색하는 또 다른 방법을 제공합니다.

더 복잡한 작업 흐름을 가진 기업과 사람들도 유료 플러그인을 선택할 수 있습니다.[일정]({{< ref-fallback "plugins/schedule" >}})는 일회성 또는 반복 지불을 구성하는 데 도움이 됩니다. 지불 기한이 되면 직접 검토하고 서명하고 방송합니다.[알림]({{< ref-fallback "plugins/notifications" >}})는 이메일, 달력, Nostr 또는 웹후크와 같은 채널에 선택한 지갑 및 앱 알림을 보낼 수 있습니다. 이들은 함께 비트코인을 업무 루틴의 일부로 만드는 동시에 귀하의 통제력을 유지하는 데 도움을 줍니다.

## 필요할 때 나누는 인간적인 대화

자기 보호권은 다른 브라우저 탭보다 더 가치 있는 질문을 제기할 수 있습니다. 우리는 귀하가 시작하든 고급 다중서명 설정을 고려하든 Bitcoin, 지갑 보안 및 Bitcoin-Safe에 대한 개인적이고 일대일 지침을 제공하기 위해[컨설팅]({{< ref-fallback "consulting" >}})를 도입했습니다.

## 앞으로의 길: 2027년 이후{#vision}

우리의 비전은 Bitcoin-Safe가 냉장 보관을 관리하는 중심 장소가 되는 것입니다. 개인이 이해할 수 있고 가족이 함께 사용할 수 있으며 기업이 자체 프로세스에 적합할 수 있는 도구입니다. 사람들이 자신이 가지고 있는 것을 확인하고, 조치가 필요한 시기를 조정하고, 자기 관리를 가능하게 하는 키와 백업을 관리하는 데 도움이 되어야 합니다.

2027년에도 우리는 일상 업무를 더욱 명확하게 하고, 장기적인 핵심 관리 및 협업을 위한 도구를 강화하고, 조직을 위한 실용적인 워크플로를 개발함으로써 그 비전을 향해 계속 전진하고자 합니다. 우리는 또한 Bitcoin-Safe가 더 많은 사람들에게 모국어로 다가가기를 원합니다. 이는 여행의 방향이지 특정 기능이나 날짜를 약속하는 것이 아닙니다. 귀하의 경험과 피드백은 다음 단계를 결정하는 데 도움이 될 것입니다.

## 개방형으로 구축되어 함께 지원됨

무료 오픈 소스 소프트웨어가 지속되려면 좋은 의도 이상의 것이 필요합니다. 개발, 검토, 유지 관리, 번역 및 사람들을 돕는 인내심 작업에는 시간이 필요합니다. 유료 플러그인과 컨설팅은 비트코인 ​​안전과 핵심 자체 보관 도구에 대한 접근성을 유지하면서 해당 작업을 지속 가능하게 만들기 위한 우리 노력의 일부입니다.

해당 작업에 참여할 수 있는 방법은 여러 가지가 있습니다. 누군가가 시작하도록 도와주고,[더 나은 것이 무엇인지 알려주세요.](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem),[버그를 신고하세요](https://github.com/andreasgriffin/bitcoin-safe/issues/new),[번역을 개선하세요](https://hosted.weblate.org/engage/bitcoin-safe/), 또는[프로젝트]({{< ref-fallback "donate" >}})를 지원하세요. 각 기여는 다음 장을 가능하게 하는 데 도움이 됩니다.

Bitcoin-Safe를 테스트하고, 번역하고, 기여하고, 기부하고 공유한 모든 분들께 감사드립니다. 함께 자기 양육권을 좀 더 접근하기 쉽게 만드는 방법은 다음과 같습니다.

<div class="alert alert-primary text-start my-5" role="alert">
<h2 class="h4 mb-2">비트코인 ​​안전 2.5.0을 살펴볼 준비가 되셨나요?</h2>
<p class="mb-3">새로운 대시보드를 이용해 자신의 냉장 보관 여정에 적합한 도구를 찾아보세요.</p>
<a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">비트코인 안전</a>다운로드
</div>
