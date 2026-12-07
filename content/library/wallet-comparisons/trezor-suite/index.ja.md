---
title: "Bitcoin-Safe と Trezor Suite の比較"
description: "ウォレットのセットアップ、セキュリティ、対応機能について Bitcoin-Safe と Trezor Suite を比較します。"
draft: false
logo_url: "https://trezor.io/favicon/android-chrome-512x512.png"
logo_name: "Trezor"
---

# {{< page-title >}}

<div class="table-responsive">

| 機能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Trezor Suite |
| --- | --- | --- |
| 単一署名の設定 | ✅ [セットアップウィザード]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ デバイスとアカウントの設定 |
| マルチシグの設定とテスト | ✅ [受取と自分宛て送金のテスト]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 サードパーティ製アプリが必要 |
| 鍵の保管 | ✅ [ハードウェア署名デバイス]({{< ref-fallback "library/hardware-signer-only" >}}) メインネットで必須 | ✅ Trezor 上の鍵 |
| ハードウェア対応 | ✅ [複数のメーカー]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Trezor デバイス |
| マルチシグのバックアップ PDF | ✅ [印刷可能なディスクリプター]({{< ref-fallback "library/pdf-export" >}}) | — サードパーティ製アプリが必要 |
| プライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}); Electrum への問い合わせなし | 🟡 [自分の Electrum または Blockbook](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) |
| デフォルトでプライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Trezor のサーバー](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) |
| プラグイン | ✅ [プラグイン]({{< ref-fallback "plugins" >}}) | ❓ ドキュメントなし |
| オープンソース | ✅ [オープンソース](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [ソースコード公開](https://github.com/trezor/trezor-suite) |
| 署名済みリリース | ✅ [署名済みリリース]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未検証 |
| 再現可能なビルド | 🟡 [Linux、Windows（署名削除済み）]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS は対象外 | ❓ 未検証 |
| 独立した検証 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ 未検証 |
{ .table .table-striped .align-middle }

</div>

[すべてのウォレット比較を見る]({{< ref-fallback "library/wallet-comparisons" >}})
