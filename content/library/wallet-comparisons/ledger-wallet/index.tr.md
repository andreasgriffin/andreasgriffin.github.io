---
title: "Bitcoin-Safe ve Ledger Wallet karşılaştırması"
description: "Bitcoin-Safe ile Ledger Wallet'ı cüzdan kurulumu, güvenlik ve desteklenen özellikler açısından karşılaştırın."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| Özellik | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| Tek imzalı kurulum | ✅ [Kurulum sihirbazı]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Cihaz ve hesap kurulumu |
| Çoklu imza kurulumu ve testleri | ✅ [Alma ve kendine gönderme testleri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Üçüncü taraf uygulama gerekir |
| Anahtarların saklanması | ✅ [Donanım imzalayıcı]({{< ref-fallback "library/hardware-signer-only" >}}) mainnet'te zorunludur | ✅ Ledger'da saklanan anahtarlar |
| Donanım desteği | ✅ [Birden çok üretici]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Ledger cihazları |
| Çoklu imza yedekleme PDF'si | ✅ [Yazdırılabilir tanımlayıcı]({{< ref-fallback "library/pdf-export" >}}) | — Üçüncü taraf uygulama gerekir |
| Özel senkronizasyon | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}); Electrum sorgusu yok | ❌ [Ledger gezginleri](https://support.ledger.com/article/360012207759-zd); [Kendi düğümü desteklenmiyor](https://support.ledger.com/article/360017551659-zd) |
| Varsayılan olarak özel senkronizasyon | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Ledger gezginleri](https://support.ledger.com/article/360012207759-zd) |
| Eklentiler | ✅ [Eklentiler]({{< ref-fallback "plugins" >}}) | ❓ Belgelenmemiş |
| Açık kaynak | ✅ [Açık kaynak](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [Kaynak kodu mevcut](https://github.com/LedgerHQ/ledger-live); Lisans kontrol edilmedi |
| İmzalı sürümler | ✅ [İmzalı sürümler]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Doğrulanmadı |
| Yeniden üretilebilir derlemeler | 🟡 [Linux; Windows (imza kaldırılmıştır)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS kapsam dışıdır | ❓ Doğrulanmadı |
| Bağımsız doğrulama | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Doğrulanmadı |
{ .table .table-striped .align-middle }

</div>

[Tüm cüzdan karşılaştırmalarını görün]({{< ref-fallback "library/wallet-comparisons" >}})
