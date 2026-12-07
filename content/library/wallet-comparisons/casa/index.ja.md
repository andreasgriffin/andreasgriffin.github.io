---
title: "Bitcoin-Safe と Casa の比較"
description: "マルチシグの設定、プライバシー、復元、費用について Bitcoin-Safe と Casa を比較します。"
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| 機能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| 単一署名のセットアップ | ✅ [セットアップウィザード]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| マルチシグのセットアップとテスト | ✅ [受取と自分宛て送金のテスト]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 ガイド付きセットアップ；テストは未検証 |
| 個別サポート | 🟡 ガイドあり；サポートは自分で手配 | ✅ 含まれる；プランによって異なる |
| プロバイダーが鍵を保有 | ✅ いいえ；鍵の保有者は自分で選択 | 🟡 はい；復元用キー |
| プロバイダーを介さずに支出 | ✅ はい；選択した署名者が必要な閾値を満たす | ✅ はい。個別の保管庫の場合 |
| プライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}})；Electrum への問い合わせなし | ❓ プロバイダーがウォレットデータを扱う |
| デフォルトでプライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ 同期方式は未検証 |
| プライバシー | ✅ カストディ口座は不要 | 🟡 アカウントとウォレットデータを共有 |
| 費用 | ✅ ソフトウェアは無料；ハードウェアは別途費用 | 🟡 有料の保管庫；Casa Pay は無料 |
| 相続 | 🟡 [印刷可能な概要]({{< ref-fallback "library/inheritance-export" >}})；管理サービスなし | ✅ [相続サービス](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv)；プランによって異なる |
| 復元情報 | ✅ [ディスクリプター PDF]({{< ref-fallback "library/pdf-export" >}}) と [相続の概要]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [自己主権型リカバリー](https://casa.io/vault) |
| オープンソース | ✅ [オープンソース](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [クローズドソースアプリ](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| 署名済みリリース | ✅ [署名済みリリース]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未検証 |
| 再現可能ビルド | 🟡 [Linux；Windows（署名削除済み）]({{< ref-fallback "library/reproducibility-and-security" >}})；macOS は対象外 | ❓ 未検証 |
| 独立検証 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[すべてのウォレット比較を見る]({< ref "library/wallet-comparisons" >})
