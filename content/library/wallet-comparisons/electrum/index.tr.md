---
title: "Bitcoin-Safe ve Electrum karşılaştırması"
description: "Bitcoin-Safe ile Electrum'u cüzdan kurulumu, güvenlik ve desteklenen özellikler açısından karşılaştırın."
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| Özellik | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| Tek imzalı kurulum | ✅ [Kurulum sihirbazı]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Cüzdan sihirbazı |
| Çoklu imza kurulumu ve testleri | ✅ [Alma ve kendine gönderme testleri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [Elle kurulum](https://electrum.readthedocs.io/en/latest/multisig.html): her imzalayan için bir cüzdan; herkese açık anahtarları değiş tokuş edin |
| Donanım ve çoklu imza | ✅ [Donanım ve çoklu imza]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Donanım ve çoklu imza |
| Anahtar saklama | ✅ [Donanım imzalayıcısı]({{< ref-fallback "library/hardware-signer-only" >}}) mainnet'te gereklidir | 🟡 Donanım veya yazılım anahtarları |
| Lightning ödemeleri | ❌ Yalnızca zincir üstü | ✅ Lightning |
| Ortak imzacı paylaşımı | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Ortak imzacı eklentileri |
| Etiket senkronizasyonu | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ LabelSync eklentisi |
| Eklentiler | ✅ [Eklentiler]({{< ref-fallback "plugins" >}}) | ✅ [Eklentiler](https://plugins.electrum.org/) |
| Özel senkronizasyon | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}); Electrum'a sorgu gönderilmez | 🟡 Kendi Electrum sunucusu |
| Varsayılan olarak özel senkronizasyon | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 Varsayılan olarak genel sunucu |
| Açık kaynak | ✅ [Açık kaynak](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Açık kaynak |
| İmzalı sürümler | ✅ [İmzalı sürümler]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [İmzalı](https://electrum.org/download.html) |
| Yeniden üretilebilir derlemeler | 🟡 [Linux; Windows (imza kaldırıldı)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS kapsam dışı | ✅ [Sürüm derlemeleri](https://electrum.org/download.html) |
| Bağımsız doğrulama | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[Tüm cüzdan karşılaştırmalarını görün]({{< ref-fallback "library/wallet-comparisons" >}})
