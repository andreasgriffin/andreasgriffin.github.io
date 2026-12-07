---
title: "Bitcoin-Safe と Specter Desktop の比較"
description: "ウォレットのセットアップ、セキュリティ、対応機能について Bitcoin-Safe と Specter Desktop を比較します。"
draft: false
logo_url: "https://specter.solutions/assets/Specter_logo_1756046218246-Cuyd3_u2.png"
logo_name: "Specter Desktop"
---

# {{< page-title >}}

<div class="table-responsive">

| 機能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Specter Desktop |
| --- | --- | --- |
| 単一署名のセットアップ | ✅ [セットアップウィザード]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ デバイスとウォレットのセットアップ |
| マルチシグのセットアップとテスト | ✅ [受信および自分宛て送信テスト]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 ウォレットとバックアップのセットアップ。テストは未検証 |
| ハードウェアとマルチシグ | ✅ [ハードウェアとマルチシグ]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ ハードウェアとマルチシグ |
| マルチシグのバックアップ PDF | ✅ [印刷可能なディスクリプター]({{< ref-fallback "library/pdf-export" >}}) | ✅ 印刷可能なバックアップ |
| 共同署名者との共有 | ✅ [同期とチャット]({{< ref-fallback "plugins/sync-chat" >}}) | ❓ チャットのドキュメントなし |
| プラグイン | ✅ [プラグイン]({{< ref-fallback "plugins" >}}) | ✅ [拡張機能](https://specter-desktop-docs.netlify.app/extensions/intro/) |
| プライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}})（Electrum への問い合わせなし） | 🟡 自分のノードまたは Electrum サーバー |
| デフォルトでプライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ バックエンドによる。Spectrum は公開サーバーを使用 |
| 自分のノードへの対応 | 🟡 [自分のピアまたはサーバー]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core または Electrum](https://github.com/cryptoadvance/specter-desktop) |
| フルノードによる検証 | 🟡 自分のノードは検証するが、フィルターは検証しない | ✅ 自分の Bitcoin Core ノード経由 |
| オープンソース | ✅ [オープンソース](https://github.com/andreasgriffin/bitcoin-safe) | ✅ オープンソース |
| 署名済みリリース | ✅ [署名済みリリース]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未検証 |
| 再現可能なビルド | 🟡 [Linux、Windows（署名削除済み）]({{< ref-fallback "library/reproducibility-and-security" >}})。macOS は対象外 | ❌ 一部の Linux ビルドは異なる |
| 独立した検証 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/specter/) |
{ .table .table-striped .align-middle }

</div>

[すべてのウォレット比較を見る]({{< ref-fallback "library/wallet-comparisons" >}})

