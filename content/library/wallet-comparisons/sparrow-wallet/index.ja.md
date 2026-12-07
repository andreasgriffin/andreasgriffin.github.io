---
title: "Bitcoin-Safe と Sparrow Wallet の比較"
description: "ウォレットのセットアップ、セキュリティ、対応機能の観点から Bitcoin-Safe と Sparrow Wallet を比較します。"
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| 機能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| シングルシグのセットアップ | ✅ [セットアップウィザード]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [ウォレットのセットアップ](https://sparrowwallet.com/docs/quick-start.html) |
| マルチシグのセットアップとテスト | ✅ [受取と自分宛て送金のテスト]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [ウォレットのセットアップ](https://sparrowwallet.com/features/); テストは未検証 |
| ハードウェアとマルチシグ | ✅ [ハードウェアとマルチシグ]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ ハードウェアとマルチシグ |
| 鍵の保管 | ✅ [ハードウェア署名デバイス]({{< ref-fallback "library/hardware-signer-only" >}}) メインネットではハードウェア署名デバイスが必須 | 🟡 ハードウェアキーまたはソフトウェアキー |
| マルチシグのバックアップPDF | ✅ [印刷可能なディスクリプタ]({{< ref-fallback "library/pdf-export" >}}) | ✅ 印刷可能なディスクリプタ |
| 共同署名者との共有 | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 PSBTファイルを個別に共有 |
| 開いているウォレットを検索 | ✅ [開いているウォレットを検索]({{< ref-fallback "library/search" >}}) | ✅ [開いているウォレットを検索](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| トランザクション分析 | ✅ コインコントロール, [資金の流れ]({{< ref-fallback "library/money-flow-diagram" >}}) と [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ コインコントロール と トランザクションエディター |
| プラグイン | ✅ [プラグイン]({{< ref-fallback "plugins" >}}) | ❌ 組み込み機能のみ |
| プライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}); Electrumへの問い合わせなし | 🟡 独自のBitcoin CoreまたはElectrum |
| デフォルトでプライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [パブリックサーバー](https://sparrowwallet.com/docs/quick-start.html); 独自ノードは任意 |
| 独自ノードのサポート | 🟡 [独自のピアまたはサーバー]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin CoreまたはElectrum](https://sparrowwallet.com/docs/connect-node.html) |
| フルノードによる検証 | 🟡 独自ノードは検証するが、フィルターは検証しない | ✅ 独自のBitcoin Coreノード経由 |
| オープンソース | ✅ [オープンソース](https://github.com/andreasgriffin/bitcoin-safe) | ✅ オープンソース |
| 署名済みリリース | ✅ [署名済みリリース]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [署名済みマニフェスト](https://sparrowwallet.com/download/) |
| 再現可能なビルド | 🟡 [Linux、Windows（署名削除済み）]({{< ref-fallback "library/reproducibility-and-security" >}}); macOSは対象外 | 🟡 [バイナリ](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); パッケージ化前 |
| 独立した検証 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ すべてのウォレット比較を見る]({{< ref-fallback "library/wallet-comparisons" >}})
