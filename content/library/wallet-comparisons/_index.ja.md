---
title: "Bitcoin-Safeウォレットの比較"
description: "Bitcoin-Safeを他のビットコインウォレットやサポート付きマルチシグサービスと比較できます。"
draft: false
bucket: features
images: ["logo.png"]
keywords: ["ビットコインウォレットの比較", "ビットコインのマルチシグウォレット", "ハードウェアウォレットソフトウェア"]
---

# {{< page-title >}}

Bitcoin-Safeは、ハードウェアで保護されたビットコインの貯蓄向けの無料オープンソース・デスクトップウォレットです。ガイド付きのマルチシグ設定、印刷可能なバックアップ、他の署名者と連携するためのツールを備えています。

Bitcoin-Safeは、Bitcoin.orgに掲載されているマルチシグ対応ウォレット4つのうちの1つです。

<a href="https://bitcoin.org/en/choose-your-wallet?step=5&amp;platform=windows&amp;features=taproot,hardware_wallet,multisig,segwit"><img src="{{< page-resource-url "comparisions 1.png" >}}" class="img-fluid" alt="Bitcoin.orgによるWindows向けBitcoin Core、Bitcoin-Safe、Sparrow、Specterの比較。最新の比較を開く。"></a>

## ウォレットとサービスを比較

{{< wallet-comparison-list >}}

サポート付きの選択肢には、[Unchained]({{< ref-fallback "library/wallet-comparisons/unchained" >}})、[Casa]({{< ref-fallback "library/wallet-comparisons/casa" >}})、[Nunchukの有料プラン]({{< ref-fallback "library/wallet-comparisons/nunchuk" >}})があります。Nunchukでは、無料のセルフマネージド型マルチシグも利用できます。

## セキュリティ

[WalletScrutinyによるBitcoin-Safeのレビュー](https://walletscrutiny.com/desktop/bitcoin.safe/)では、資産の保管、ソースコードの公開状況、独立して再現されたビルドが扱われています。テスト対象の成果物と手法については、検証記録を確認してください。ビルドの検証はテストされた成果物にのみ適用され、セキュリティ監査ではありません。当社の[セキュリティと再現性のページ]({{< ref-fallback "library/reproducibility-and-security" >}})では、リリースの検証とセキュリティ対策について説明しています。

## よくある質問

<details>
<summary>Bitcoin-SafeはSparrowやElectrumの代わりになりますか？</summary>

はい。いずれもハードウェアウォレットとマルチシグを使ってビットコインを管理できます。Bitcoin-Safeは、ハードウェアで保護された貯蓄のガイド機能と共同作業を重視しています。Sparrowは詳細なトランザクションツールを提供し、ElectrumはLightningにも対応し、ハードウェア署名デバイスまたはソフトウェアキーを使用できます。

</details>

<details>
<summary>Bitcoin-Safeを使うにはハードウェアウォレットが必要ですか？</summary>

Bitcoin-Safeでは、メインネットのシードを保管するために別個のハードウェア署名デバイスが必要です。

</details>

<details>
<summary>Bitcoin-Safeはどのハードウェアウォレットに対応していますか？</summary>

対応デバイスとUSB、QR、ファイルによる接続方法については、[対応ハードウェアウォレットと署名デバイス]({{< ref-fallback "library/supported-hardware-signers" >}})をご覧ください。

</details>

<details>
<summary>Bitcoin-SafeはWindows、macOS、Linuxで利用できますか？</summary>

はい。Bitcoin-Safeは3つすべてのデスクトッププラットフォームで利用できます。最新のビルドとシステム要件については、[ダウンロードページ]({{< ref-fallback "download" >}})をご覧ください。

</details>

[Bitcoin-Safeのすべての機能を見る]({{< ref-fallback "features" >}})

<section class="plugin-cta-band border rounded-4 bg-body-tertiary p-4 mt-5 text-center">
<h2 class="h4 mb-2">Bitcoin-Safeを入手</h2>
<p class="text-muted mb-3">Bitcoin-Safeをダウンロードして、ハードウェアで保護された貯蓄を始めましょう。</p>
<div class="plugin-cta d-flex flex-column align-items-center gap-1">
<a class="btn btn-primary px-4" href="{{< ref-fallback "download" >}}">Bitcoin-Safeをダウンロード</a>
<small class="text-muted">無料・オープンソース · Windows、macOS、Linux</small>
</div>
</section>
