---
title: "Bitcoin-Safe ve Blockstream Green karşılaştırması"
description: "Bitcoin-Safe ve Blockstream Green'i cüzdan kurulumu, güvenlik ve desteklenen özellikler açısından karşılaştırın."
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| Özellik | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Blockstream uygulaması |
| --- | --- | --- |
| Tek imzalı kurulum | ✅ [Kurulum sihirbazı]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Cüzdan ve Jade kurulumu |
| Çoklu imza kurulumu ve testleri | ✅ [Alma ve kendine gönderme testleri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [2FA kurulumu](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account); testler doğrulanmadı |
| Anahtar saklama | ✅ [Donanım imzalayıcı]({{< ref-fallback "library/hardware-signer-only" >}}) mainnet'te zorunludur | 🟡 Jade veya yazılım anahtarları |
| Donanım desteği | ✅ [Birden fazla üretici]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade; platforma göre değişir |
| Multisig yedekleme PDF'si | ✅ [Yazdırılabilir tanımlayıcı]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Hesap türüne bağlıdır |
| Gizli senkronizasyon | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}); Electrum sorgusu yok | 🟡 [Kendi Electrum sunucusu](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) tek imzalı cüzdanlar için |
| Varsayılan olarak gizli senkronizasyon | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ Yapılandırma gerekir |
| Eklentiler | ✅ [Eklentiler]({{< ref-fallback "plugins" >}}) | ❓ Belgelenmemiş |
| Açık kaynak | ✅ [Açık kaynak](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Açık kaynak](https://github.com/Blockstream/green_qt) |
| İmzalı sürümler | ✅ [İmzalı sürümler]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Doğrulanmadı |
| Yeniden üretilebilir derlemeler | 🟡 [Linux; Windows (imza kaldırılmış)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS kapsam dışı | ❌ Bazı Linux derlemeleri farklıdır |
| Bağımsız doğrulama | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[Tüm cüzdan karşılaştırmalarını görün]({{< ref-fallback "library/wallet-comparisons" >}})
