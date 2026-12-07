---
title: "Bitcoin-SafeとElectrumの比較"
description: "ウォレットの設定、セキュリティ、対応機能についてBitcoin-SafeとElectrumを比較します。"
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| 機能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| 単一署名のセットアップ | ✅ [セットアップウィザード]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ ウォレットウィザード |
| マルチシグの設定とテスト | ✅ [受取と自分宛て送金のテスト]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [手動設定](https://electrum.readthedocs.io/en/latest/multisig.html): 署名者ごとにウォレットを1つ作成し、公開鍵を交換 |
| ハードウェアとマルチシグ | ✅ [ハードウェアとマルチシグ]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ ハードウェアとマルチシグ |
| 鍵の保管 | ✅ [ハードウェア署名デバイス]({{< ref-fallback "library/hardware-signer-only" >}}) メインネットでは必須 | 🟡 ハードウェアまたはソフトウェアの鍵 |
| Lightning 決済 | ❌ オンチェーンのみ | ✅ Lightning |
| 共同署名者との共有 | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ 共同署名者用プラグイン |
| ラベルの同期 | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ LabelSync プラグイン |
| プラグイン | ✅ [プラグイン]({{< ref-fallback "plugins" >}}) | ✅ [プラグイン](https://plugins.electrum.org/) |
| プライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}); Electrumへの問い合わせなし | 🟡 独自のElectrumサーバー |
| デフォルトでプライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 デフォルトでパブリックサーバー |
| オープンソース | ✅ [オープンソース](https://github.com/andreasgriffin/bitcoin-safe) | ✅ オープンソース |
| 署名済みリリース | ✅ [署名済みリリース]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [署名済み](https://electrum.org/download.html) |
| 再現可能なビルド | 🟡 [Linux；Windows（署名は削除済み）]({{< ref-fallback "library/reproducibility-and-security" >}}); macOSは対象外 | ✅ [リリースビルド](https://electrum.org/download.html) |
| 独立した検証 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[すべてのウォレット比較を見る]({{< ref-fallback "library/wallet-comparisons" >}})
