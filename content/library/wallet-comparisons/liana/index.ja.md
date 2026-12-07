---
title: "Bitcoin-Safe vs Liana"
description: "Bitcoin-SafeとLianaを、ウォレットのセットアップ、セキュリティ、対応機能の観点から比較します。"
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| 機能 | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| シングルシグ設定 | ✅ [セットアップウィザード]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ ウォレットのセットアップ |
| マルチシグの設定とテスト | ✅ [受取および自分宛て送金のテスト]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 ポリシー設定；テストは未検証 |
| 鍵の保管 | ✅ [ハードウェア署名デバイス]({{< ref-fallback "library/hardware-signer-only" >}}) メインネットで必須 | 🟡 ハードウェアまたはソフトウェアの鍵 |
| ハードウェア対応 | ✅ [複数メーカー]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Miniscript対応デバイス |
| マルチシグのバックアップPDF | ✅ [印刷可能なディスクリプター]({{< ref-fallback "library/pdf-export" >}}) | 🟡 暗号化されたディスクリプターファイル |
| Miniscript | ❌ ネイティブポリシーなし | ✅ [支出ポリシー](https://lianawallet.com/) |
| タイムロック付きリカバリー | ❌ 相続の概要のみ | ✅ リカバリーパス |
| プライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}); Electrumへのクエリなし | 🟡 自分のノード；他のバックエンドは任意 |
| デフォルトでプライベート同期 | ✅ [コンパクトフィルター]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ 未検証 |
| プラグイン | ✅ [プラグイン]({{< ref-fallback "plugins" >}}) | ❓ 未記載 |
| オープンソース | ✅ [オープンソース](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [オープンソース](https://github.com/wizardsardine/liana) |
| 署名済みリリース | ✅ [署名済みリリース]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [署名済みチェックサム](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| 再現可能なビルド | 🟡 [Linux；Windows（署名削除済み）]({{< ref-fallback "library/reproducibility-and-security" >}}); macOSは対象外 | 🟡 [Linuxビルド](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); 署名なしのWindowsおよびmacOS |
| 独立した検証 | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[すべてのウォレット比較を見る]({{< ref-fallback "library/wallet-comparisons" >}})
