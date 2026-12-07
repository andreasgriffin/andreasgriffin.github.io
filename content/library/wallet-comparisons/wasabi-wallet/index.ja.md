---
title: "Bitcoin-Safe と Wasabi Wallet の比較"
description: "ウォレットの設定、セキュリティ、対応機能の観点から Bitcoin-Safe と Wasabi Wallet を比較します。"
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| 機能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| シングルシグ設定 | ✅ [セットアップウィザード]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ ウォレットとハードウェアの設定 |
| マルチシグの設定とテスト | ✅ [受取と自分宛て送金のテスト]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ ネイティブのマルチシグには非対応 |
| 鍵の保管 | ✅ [ハードウェア署名デバイス]({{< ref-fallback "library/hardware-signer-only" >}}) メインネットでは必須 | 🟡 CoinJoin にはハードウェアまたはホットキーが必要 |
| ハードウェア対応 | ✅ [複数のメーカー]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); USB のみ |
| マルチシグのバックアップ PDF | ✅ [印刷可能なディスクリプター]({{< ref-fallback "library/pdf-export" >}}) | — ネイティブのマルチシグには非対応 |
| プライバシーを保護した同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}); Electrum への問い合わせなし | ✅ [コンパクトフィルター](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| デフォルトでプライバシーを保護して同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ コンパクトフィルター |
| CoinJoin | ❌ 含まれない | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| ハードウェアキーによる CoinJoin | — CoinJoin なし | ❌ [ホットキーが必要](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| プラグイン | ✅ [プラグイン]({{< ref-fallback "plugins" >}}) | ❓ ドキュメントなし |
| オープンソース | ✅ [オープンソース](https://github.com/andreasgriffin/bitcoin-safe) | ✅ オープンソース |
| 署名付きリリース | ✅ [署名付きリリース]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未検証 |
| 再現可能なビルド | 🟡 [Linux；Windows（署名削除済み）；macOS は対象外]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [ビルド手順](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| 独立検証 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): 結果はまちまち |
{ .table .table-striped .align-middle }

</div>

[すべてのウォレット比較を見る]({{< ref-fallback "library/wallet-comparisons" >}})
