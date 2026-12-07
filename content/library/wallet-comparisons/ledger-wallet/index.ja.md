---
title: "Bitcoin-SafeとLedger Walletの比較"
description: "ウォレットの設定、セキュリティ、対応機能の観点からBitcoin-SafeとLedger Walletを比較します。"
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| 機能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| シングルシグの設定 | ✅ [セットアップウィザード]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ デバイスとアカウントの設定 |
| マルチシグの設定とテスト | ✅ [受取と自分宛て送金のテスト]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 サードパーティ製アプリが必要 |
| 鍵の保管 | ✅ [ハードウェア署名デバイス]({{< ref-fallback "library/hardware-signer-only" >}}) メインネットで必須 | ✅ Ledgerに保管された鍵 |
| ハードウェア対応 | ✅ [複数メーカー]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Ledgerデバイス |
| マルチシグのバックアップPDF | ✅ [印刷可能なディスクリプター]({{< ref-fallback "library/pdf-export" >}}) | — サードパーティ製アプリが必要 |
| プライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}); Electrumへの問い合わせなし | ❌ [Ledgerのエクスプローラー](https://support.ledger.com/article/360012207759-zd); [自前ノードは非対応](https://support.ledger.com/article/360017551659-zd) |
| デフォルトでプライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Ledgerのエクスプローラー](https://support.ledger.com/article/360012207759-zd) |
| プラグイン | ✅ [プラグイン]({{< ref-fallback "plugins" >}}) | ❓ ドキュメントに記載なし |
| オープンソース | ✅ [オープンソース](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [ソースコード公開](https://github.com/LedgerHQ/ledger-live); ライセンス未確認 |
| 署名付きリリース | ✅ [署名付きリリース]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ 未検証 |
| 再現可能なビルド | 🟡 [Linux、Windows（署名は削除済み）]({{< ref-fallback "library/reproducibility-and-security" >}}); macOSは対象外 | ❓ 未検証 |
| 独立した検証 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ 未検証 |
{ .table .table-striped .align-middle }

</div>

[すべてのウォレット比較を見る]({{< ref-fallback "library/wallet-comparisons" >}})
