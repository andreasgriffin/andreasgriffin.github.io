---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0：Proof-of-Keys リリース"
date: "2026-12-30"
draft: false
description: "より見やすいウォレットダッシュボード、簡単になった送金、鍵を守るための新しい方法、そして2027年に向けたビットコインの自己管理のビジョン。"
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">リリースのお知らせ</p>
    <h2 class="display-6 mb-3">ビットコインをもっと分かりやすく。自己管理には、もっと大きなビジョンを。</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0では、日々のウォレット操作がより自然で簡単になりました。また、個人、家族、企業が安心してコールドストレージを管理できる環境の実現にも一歩近づきます。</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Bitcoin-Safeをダウンロード</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">リリース内容を見る</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">ウォレットを新しい視点で</h2><p class="mb-0">刷新されたダッシュボードと、よりシンプルな送金フローで、必要な情報がひと目で分かります。</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">使い方に合わせて広がるツール</h2><p class="mb-0">無料の自己管理プラグインと有料のビジネス向けツールで、さまざまなビットコインの使い方を支援します。</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">2027年を見据えて</h2><p class="mb-0">オープンに開発され、コミュニティに支えられる、コールドストレージの長期的な拠点を目指します。</p></div></div></a></div>
</div>

## いつでも戻りたくなるウォレットへ {#dashboard}

コールドストレージは長期利用を前提に設計されていますが、ウォレットを開くたびに迷わず使えることも大切です。新しいダッシュボードでは、残高、履歴、受取アドレスを、より分かりやすい画面にまとめました。カテゴリーによって数字の意味も把握しやすくなります。たとえば、家族の貯蓄目標と事業用の準備金を、それぞれ独立した項目として管理できます。

![残高チャート、カテゴリー、受取アドレス、取引履歴を表示する新しいBitcoin-Safeウォレットダッシュボード](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

送金もさらに簡単になりました。送金画面で支出カテゴリーを直接選択でき、すっきりした支払いフローにしたい場合は入力パネルを折りたたんだままにできます。個々のコインを選びたいときはパネルを展開し、UTXOを詳細に選択できます。ウォレット一覧、アドレス検索、カテゴリー操作も高速化しました。

## 小さな改善が大きな違いに

スキャンが滑らかになったり、バックアップが分かりやすくなったりすることは、劇的な変化には聞こえないかもしれません。しかし、こうした一つひとつの改善が、日々の自己管理をより快適にします。

- **QRコードの読み取りを改善：** テストでは検出率が25%から46%に向上し、CPU使用率は44%低下しました。
- **対応ハードウェアを拡充：** [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}})と[Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}})に対応しました。Signerメニューから、署名デバイスのファームウェアや利用可能なアップデートも確認できます。
- **新しいデザインの[PDFバックアップシート]({{< ref-fallback "library/pdf-export" >}})：** ウォレットの復元時に必要となる可能性のある情報をまとめたシートを刷新しました。相続人がウォレットを理解するのに役立つ[相続用エクスポート]({{< ref-fallback "library/inheritance-export" >}})や、残高をPDFで確認できる[残高明細]({{< ref-fallback "library/balance-statement" >}})を補完します。
- **macOSへのインストールを簡単に：** [Homebrew]({{< ref-fallback "download" >}}#macos)を使えば、従来のダウンロード方法に加えて、1つのコマンドでBitcoin-Safeをスムーズにインストールできます。

## ビットコインの使い方に合わせたツールボックス {#plugins}

[2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}})では、プラグインの基盤を導入しました。その基盤が、今ではツールボックスへと発展しています。役立つ機能を選んで使い、ニーズの変化に合わせてBitcoin-Safeを柔軟に調整できます。

日常的な自己管理向けの無料プラグインには、Signerの稼働状況を追跡し、デバイスが署名できるかをテストする[Key Health]({{< ref-fallback "plugins/key-health" >}})があります。[Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}})を使うと、信頼できるデバイス間でラベル、メッセージ、取引情報を共有し、共同署名を行えます。[Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}})では、コインの履歴を別の方法でたどることができます。

より複雑なワークフローを持つ企業やユーザーは、有料プラグインも選択できます。[Schedule]({{< ref-fallback "plugins/schedule" >}})は、単発または定期的な支払いの管理に役立ちます。支払期日になると、自分で内容を確認し、署名してブロードキャストします。[Notifications]({{< ref-fallback "plugins/notifications" >}})は、選択したウォレットやアプリの通知を、メール、カレンダー、Nostr、Webhookなどのチャンネルに送信できます。これらの機能により、管理権を自分の手元に保ちながら、ビットコインを日々の業務に組み込めます。

## 必要なときに人と直接話せる

自己管理では、ブラウザーのタブをもう1つ開くだけでは解決しない疑問が生まれることもあります。そこで、ビットコイン、ウォレットのセキュリティ、Bitcoin-Safeについて、個別に相談できる[コンサルティング]({{< ref-fallback "consulting" >}})を開始しました。初めての方も、より高度なマルチシグ構成を検討している方もご利用いただけます。

## これからの道のり：2027年、そしてその先へ {#vision}

私たちのビジョンは、Bitcoin-Safeをコールドストレージ管理の中心となる場所にすることです。個人が理解でき、家族が一緒に使え、企業が独自の業務プロセスに組み込めるツールを目指しています。保有資産を把握し、必要なときに行動を調整し、自己管理を可能にする鍵やバックアップを大切にできるよう支援します。

2027年には、日常的な操作をさらに分かりやすくし、鍵の長期的な管理と共同作業のためのツールを強化し、組織向けの実用的なワークフローを開発することで、このビジョンに近づきたいと考えています。また、より多くの人が自分の言語でBitcoin-Safeを使えるようにしたいと思っています。これは今後の方向性を示すものであり、特定の機能や日程を約束するものではありません。皆さんの体験やフィードバックが、次の展開を形づくります。

## オープンに開発し、みんなで支える

フリーでオープンソースのソフトウェアを長く続けるには、善意だけでは足りません。開発、レビュー、メンテナンス、翻訳、そして利用者を根気強く支援するための時間が必要です。有料プラグインとコンサルティングは、Bitcoin-Safeと中核となる自己管理ツールを引き続き利用しやすく保ちながら、こうした活動を持続可能にするための取り組みの一部です。

この活動に参加する方法はたくさんあります。誰かの利用開始を手伝う、[改善できる点を知らせる](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem)、[バグを報告する](https://github.com/andreasgriffin/bitcoin-safe/issues/new)、[翻訳を改善する](https://hosted.weblate.org/engage/bitcoin-safe/)、または[プロジェクトを支援する]({{< ref-fallback "donate" >}})。一つひとつの貢献が、次の章を可能にします。

Bitcoin-Safeをテストし、翻訳し、開発に貢献し、寄付し、共有してくださった皆さんに感謝します。自己管理を、みんなで少しずつ身近なものにしていきましょう。

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Bitcoin-Safe 2.5.0を試してみませんか？</h2>
  <p class="mb-3">新しいダッシュボードを試し、自分のコールドストレージの取り組みに合ったツールを見つけてください。</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Bitcoin-Safeをダウンロード</a>
</div>
