---
title: "Bitcoin-Safe と Unchained の比較"
description: "マルチシグの設定、プライバシー、復元、コストの観点から Bitcoin-Safe と Unchained を比較します。"
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| 機能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| シングルシグの設定 | [セットアップウィザード]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | マルチシグを重視した導入 |
| マルチシグの設定とテスト | [受取と自分宛て送金のテスト]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [セットアップガイド](https://diy.unchained.com/build-a-vault)；テストは未検証 |
| 個別サポート | ガイドあり；サポートは自分で手配 | コンシェルジュサポートあり |
| プロバイダーが鍵を保有 | いいえ；鍵の保有者は自分で選択 | はい；ボールト鍵を1つ保有 |
| プロバイダーなしでの支出 | はい；選択した署名者が必要なしきい値を満たす | はい；クライアントが2つの鍵を保有 |
| プライベート同期 | [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}})；Electrumへの問い合わせなし | プロバイダーが公開鍵を受け取る |
| デフォルトでプライベート同期 | [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}) | 同期方式は未検証 |
| プライバシー | カストディアカウント不要 | アカウント、身分証明書、公開鍵が必要 |
| コスト | ソフトウェアは無料；ハードウェアは別途費用 | 有料ボールト；コンシェルジュは追加料金 |
| 相続 | [印刷可能な概要]({{< ref-fallback "library/inheritance-export" >}})；管理型サービスなし | [相続プロトコル](https://help.unchained.com/unchained-inheritance-materials) |
| 復元情報 | [Descriptor PDF]({{< ref-fallback "library/pdf-export" >}}) と[相続の概要]({{< ref-fallback "library/inheritance-export" >}}) | 設定ファイルと[Caravan](https://help.unchained.com/what-is-caravan) |
| オープンソース | [オープンソース](https://github.com/andreasgriffin/bitcoin-safe) | ホスト型プラットフォーム；[Caravan](https://help.unchained.com/what-is-caravan)はオープンソース |
| 署名付きリリース | [署名付きリリース]({{< ref-fallback "library/reproducibility-and-security" >}}) | — ホスト型サービス |
| 再現可能なビルド | [Linux；Windows（署名は削除済み）]({{< ref-fallback "library/reproducibility-and-security" >}})；macOSは対象外 | — ホスト型サービス |
| 独立検証 | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — ホスト型サービス |
{ .table .table-striped .align-middle }

</div>

[ウォレット比較をすべて見る]({{< ref-fallback "library/wallet-comparisons" >}})
