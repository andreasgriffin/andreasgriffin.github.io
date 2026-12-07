---
title: "Bitcoin-Safe ve Wasabi Wallet karşılaştırması"
description: "Bitcoin-Safe ve Wasabi Wallet'ı cüzdan kurulumu, güvenlik ve desteklenen özellikler açısından karşılaştırın."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Özellik | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| Tek imzalı kurulum | ✅ [Kurulum sihirbazı]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Cüzdan ve donanım kurulumu |
| Çoklu imza kurulumu ve testleri | ✅ [Alma ve kendine gönderme testleri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ Yerel çoklu imza desteği yok |
| Anahtarların saklanması | ✅ [Donanım imzalayıcısı]({{< ref-fallback "library/hardware-signer-only" >}}) ana ağda gereklidir | 🟡 CoinJoin için donanım veya sıcak anahtarlar |
| Donanım desteği | ✅ [Birden fazla üretici]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); yalnızca USB |
| Çoklu imza yedekleme PDF'si | ✅ [Yazdırılabilir tanımlayıcı]({{< ref-fallback "library/pdf-export" >}}) | — Yerel çoklu imza desteği yok |
| Gizlilik odaklı eşitleme | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}); Electrum sorgusu yok | ✅ [Kompakt filtreler](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| Varsayılan olarak gizlilik odaklı eşitleme | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ Kompakt filtreler |
| CoinJoin | ❌ Dahil değil | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Donanım anahtarıyla CoinJoin | — CoinJoin yok | ❌ [Sıcak anahtarlar gereklidir](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Eklentiler | ✅ [Eklentiler]({{< ref-fallback "plugins" >}}) | ❓ Belgelenmemiş |
| Açık kaynak | ✅ [Açık kaynak](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Açık kaynak |
| İmzalı sürümler | ✅ [İmzalı sürümler]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Doğrulanmadı |
| Yeniden üretilebilir derlemeler | 🟡 [Linux; Windows (imza kaldırılmıştır); macOS kapsam dışıdır]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [Derleme talimatları](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| Bağımsız doğrulama | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): karma sonuçlar |
{ .table .table-striped .align-middle }

</div>

[Tüm cüzdan karşılaştırmalarını görün]({{< ref-fallback "library/wallet-comparisons" >}})
