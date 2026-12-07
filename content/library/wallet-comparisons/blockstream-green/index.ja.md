---
title: "Bitcoin-Safe と Blockstream Green の比較"
description: "ウォレットのセットアップ、セキュリティ、対応機能について Bitcoin-Safe と Blockstream Green を比較します。"
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| 機能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Blockstream アプリ |
| --- | --- | --- |
| シングルシグの設定 | ✅ [セットアップウィザード]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ ウォレットと Jade の設定 |
| マルチシグの設定とテスト | ✅ [受取と自分宛て送金のテスト]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [2FA の設定](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account); テストは未検証 |
| 鍵の保管 | ✅ [ハードウェア署名デバイス]({{< ref-fallback "library/hardware-signer-only" >}}) メインネットで必須 | 🟡 Jade またはソフトウェア鍵 |
| ハードウェア対応 | ✅ [複数メーカー]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade；プラットフォームによって異なります |
| マルチシグのバックアップ PDF | ✅ [印刷可能なディスクリプター]({{< ref-fallback "library/pdf-export" >}}) | 🟡 アカウントの種類によります |
| プライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}); Electrum への問い合わせなし | 🟡 [独自の Electrum サーバー](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) シングルシグの場合 |
| デフォルトでプライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ 設定が必要 |
| プラグイン | ✅ [プラグイン]({{< ref-fallback "plugins" >}}) | ❓ ドキュメントに記載なし |
| オープンソース | ✅ [オープンソース](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [オープンソース](https://github.com/Blockstream/green_qt) |
| 署名付きリリース | ✅ [署名付きリリース]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未検証 |
| 再現可能なビルド | 🟡 [Linux、Windows（署名は削除済み）]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS は対象外 | ❌ 一部の Linux ビルドは異なります |
| 独立した検証 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[すべてのウォレット比較を見る]({{< ref-fallback "library/wallet-comparisons" >}})
