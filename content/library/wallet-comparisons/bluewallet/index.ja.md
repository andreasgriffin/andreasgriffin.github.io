---
title: "Bitcoin-Safe vs BlueWallet"
description: "ウォレットの設定、セキュリティ、対応機能の観点から Bitcoin-Safe と BlueWallet を比較します。"
draft: false
logo_url: "https://bluewallet.io/uploads/favicon.png"
logo_name: "BlueWallet"
---

# {{< page-title >}}

<div class="table-responsive">

| 機能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BlueWallet |
| --- | --- | --- |
| シングルシグ設定 | ✅ [セットアップウィザード]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ ウォレット設定 |
| マルチシグ設定とテスト | ✅ [受取と自分宛て送金のテスト]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Vault の設定](https://bluewallet.io/docs/multisig-wallet/); テストは未検証 |
| 鍵の保管 | ✅ [ハードウェア署名デバイス]({{< ref-fallback "library/hardware-signer-only" >}}) メインネットで必須 | 🟡 ソフトウェア鍵またはハードウェア鍵 |
| ハードウェア対応 | ✅ [複数メーカー]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [PSBT 署名デバイス](https://bluewallet.io/docs/multisig-wallet/) |
| マルチシグのバックアップ PDF | ✅ [印刷可能なディスクリプター]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Vault とウォッチオンリーのバックアップ |
| プライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}); Electrum への問い合わせなし | 🟡 [独自の Electrum サーバー](https://bluewallet.io/desktop-bitcoin-wallet/) |
| デフォルトでプライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ 未検証 |
| プラグイン | ✅ [プラグイン]({{< ref-fallback "plugins" >}}) | ❓ 記載なし |
| オープンソース | ✅ [オープンソース](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [オープンソース](https://github.com/BlueWallet/BlueWallet) |
| 署名済みリリース | ✅ [署名済みリリース]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未検証 |
| 再現可能なビルド | 🟡 [Linux；Windows（署名は削除済み）]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS は対象外 | 🟡 Android：配布元によって異なる |
| 独立検証 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/mobile/io.bluewallet.bluewallet/): 結果はまちまち |
{ .table .table-striped .align-middle }

</div>

[すべてのウォレット比較を見る]({{< ref-fallback "library/wallet-comparisons" >}})

