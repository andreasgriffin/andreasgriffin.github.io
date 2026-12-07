---
title: "Bitcoin-Safe ve Trezor Suite karşılaştırması"
description: "Bitcoin-Safe ile Trezor Suite'i cüzdan kurulumu, güvenlik ve desteklenen özellikler açısından karşılaştırın."
draft: false
logo_url: "https://trezor.io/favicon/android-chrome-512x512.png"
logo_name: "Trezor"
---

# {{< page-title >}}

<div class="table-responsive">

| Özellik | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Trezor Suite |
| --- | --- | --- |
| Tek imzalı kurulum | ✅ [Kurulum sihirbazı]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Cihaz ve hesap kurulumu |
| Çoklu imza kurulumu ve testleri | ✅ [Alma ve kendine gönderme testleri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Üçüncü taraf uygulama gerekli |
| Anahtar depolama | ✅ [Donanım imzalayıcı]({{< ref-fallback "library/hardware-signer-only" >}}) mainnet'te gereklidir | ✅ Trezor'daki anahtarlar |
| Donanım desteği | ✅ [Birden fazla üretici]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Trezor cihazları |
| Çoklu imza yedekleme PDF'si | ✅ [Yazdırılabilir tanımlayıcı]({{< ref-fallback "library/pdf-export" >}}) | — Üçüncü taraf uygulama gerekli |
| Gizli eşitleme | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}); Electrum sorgusu yok | 🟡 [Kendi Electrum veya Blockbook'unuz](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) |
| Varsayılan olarak gizli eşitleme | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Trezor sunucuları](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) |
| Eklentiler | ✅ [Eklentiler]({{< ref-fallback "plugins" >}}) | ❓ Belgelenmemiş |
| Açık kaynak | ✅ [Açık kaynak](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Kaynak kodu mevcut](https://github.com/trezor/trezor-suite) |
| İmzalı sürümler | ✅ [İmzalı sürümler]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Doğrulanmadı |
| Yeniden üretilebilir derlemeler | 🟡 [Linux; Windows (imza kaldırıldı)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS kapsam dışı | ❓ Doğrulanmadı |
| Bağımsız doğrulama | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Doğrulanmadı |
{ .table .table-striped .align-middle }

</div>

[Tüm cüzdan karşılaştırmalarını görün]({{< ref-fallback "library/wallet-comparisons" >}})
