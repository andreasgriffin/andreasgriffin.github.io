---
title: "Bitcoin-SafeとBitBoxAppの比較"
description: "ウォレットのセットアップ、セキュリティ、対応機能の観点からBitcoin-SafeとBitBoxAppを比較します。"
draft: false
logo_url: "https://bitbox.swiss/assets/favicons/favicon-196-be2bf1dec26f852b949102c2bac31743.png"
logo_name: "BitBox"
---

# {{< page-title >}}

<div class="table-responsive">

| 機能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BitBoxApp |
| --- | --- | --- |
| 単一署名のセットアップ | ✅ [セットアップウィザード]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ アプリ内ガイダンス |
| マルチシグのセットアップとテスト | ✅ [受取および自分宛て送金のテスト]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 サードパーティ製アプリが必要 |
| 鍵の保管 | ✅ [ハードウェア署名デバイス]({{< ref-fallback "library/hardware-signer-only" >}}) メインネットでは必須 | ✅ BitBox上の鍵 |
| ハードウェア対応 | ✅ [複数メーカー]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 BitBoxデバイス |
| マルチシグバックアップPDF | ✅ [印刷可能なディスクリプター]({{< ref-fallback "library/pdf-export" >}}) | — サードパーティ製アプリが必要 |
| プライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}); Electrumへの問い合わせなし | 🟡 [独自のElectrumサーバー](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing); 他のサーバーを削除 |
| デフォルトでプライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [BitBoxサーバー](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing) |
| プラグイン | ✅ [プラグイン]({{< ref-fallback "plugins" >}}) | ❓ ドキュメントに記載なし |
| オープンソース | ✅ [オープンソース](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [オープンソース](https://bitbox.swiss/bitbox02/security-features/) |
| 署名済みリリース | ✅ [署名済みリリース]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未検証 |
| 再現可能なビルド | 🟡 [Linux；Windows（署名は削除済み）]({{< ref-fallback "library/reproducibility-and-security" >}}); macOSは対象外 | ❓ 未検証 |
| 独立した検証 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ 未検証 |
{ .table .table-striped .align-middle }

</div>

[すべてのウォレット比較を見る]({{< ref-fallback "library/wallet-comparisons" >}})
