---
title: "Bitcoin-SafeとNunchukの比較"
description: "ウォレットのセットアップ、セキュリティ、対応機能についてBitcoin-SafeとNunchukを比較します。"
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| 機能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| シングルシグのセットアップ | ✅ [セットアップウィザード]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ ウォレットのセットアップ |
| マルチシグのセットアップとテスト | ✅ [受取と自分宛て送金のテスト]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [マルチシグのセットアップ](https://resources.nunchuk.io/getting-started/multidevicemultisig/); テストは未検証 |
| 鍵の保管 | ✅ [ハードウェア署名デバイス]({{< ref-fallback "library/hardware-signer-only" >}}) メインネットでは必須 | 🟡 ハードウェア鍵またはソフトウェア鍵 |
| ハードウェア対応 | ✅ [複数メーカー]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [複数の方式](https://nunchuk.io/learn/multi-vendor-multisig-guide); デバイスによって異なります |
| マルチシグのバックアップPDF | ✅ [印刷可能なディスクリプター]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [設定のエクスポート](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ ネイティブポリシーには非対応 | 🟡 [オンチェーンでの相続](https://nunchuk.io/en/faq) |
| 共同署名者との連携 | ✅ [同期とチャット]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [アプリ内チャット](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| プライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}); Electrumへの問い合わせなし | 🟡 [Electrum経由の自分のノード](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| デフォルトでプライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ 未検証 |
| サポート付きマルチシグ | ❌ サポートサービスなし; [印刷可能な概要]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [有料サポートプラン](https://nunchuk.io/en/faq); 無料の自己管理オプション |
| プラグイン | ✅ [プラグイン]({{< ref-fallback "plugins" >}}) | ❓ ドキュメントなし |
| オープンソース | ✅ [オープンソース](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [オープンソース](https://github.com/nunchuk-io/nunchuk-desktop) |
| 署名済みリリース | ✅ [署名済みリリース]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [署名済みチェックサム](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| 再現可能なビルド | 🟡 [Linux；Windows（署名削除済み）]({{< ref-fallback "library/reproducibility-and-security" >}}); macOSは対象外 | 🟡 [Linuxの手順](https://github.com/nunchuk-io/nunchuk-desktop) |
| 独立検証 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): 評価結果はまちまち |
{ .table .table-striped .align-middle }

</div>

[すべてのウォレット比較を見る]({{< ref-fallback "library/wallet-comparisons" >}})
