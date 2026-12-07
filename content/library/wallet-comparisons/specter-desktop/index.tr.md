---
title: "Bitcoin-Safe ve Specter Desktop karşılaştırması"
description: "Bitcoin-Safe ve Specter Desktop'ı cüzdan kurulumu, güvenlik ve desteklenen özellikler açısından karşılaştırın."
draft: false
logo_url: "https://specter.solutions/assets/Specter_logo_1756046218246-Cuyd3_u2.png"
logo_name: "Specter Desktop"
---

# {{< page-title >}}

<div class="table-responsive">

| Özellik | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Specter Desktop |
| --- | --- | --- |
| Tek imzalı kurulum | ✅ [Kurulum sihirbazı]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Aygıt ve cüzdan kurulumu |
| Çoklu imza kurulumu ve testleri | ✅ [Alma ve kendine gönderme testleri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Cüzdan ve yedekleme kurulumu; testler doğrulanmadı |
| Donanım ve çoklu imza | ✅ [Donanım ve çoklu imza]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Donanım ve çoklu imza |
| Çoklu imza yedekleme PDF'i | ✅ [Yazdırılabilir tanımlayıcı]({{< ref-fallback "library/pdf-export" >}}) | ✅ Yazdırılabilir yedek |
| Eş imzacı paylaşımı | ✅ [Eşitleme ve Sohbet]({{< ref-fallback "plugins/sync-chat" >}}) | ❓ Sohbet belgelenmemiş |
| Eklentiler | ✅ [Eklentiler]({{< ref-fallback "plugins" >}}) | ✅ [Uzantılar](https://specter-desktop-docs.netlify.app/extensions/intro/) |
| Gizli senkronizasyon | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}); Electrum sorgusu yok | 🟡 Kendi düğümü veya Electrum sunucusu |
| Varsayılan olarak gizli senkronizasyon | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Arka uca bağlıdır; Spectrum genel sunucu kullanır |
| Kendi düğümünü destekleme | 🟡 [Kendi eş düğümü veya sunucusu]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core veya Electrum](https://github.com/cryptoadvance/specter-desktop) |
| Tam düğüm doğrulaması | 🟡 Kendi düğümü doğrular; filtreler doğrulamaz | ✅ Kendi Bitcoin Core düğümü üzerinden |
| Açık kaynak | ✅ [Açık kaynak](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Açık kaynak |
| İmzalı sürümler | ✅ [İmzalı sürümler]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Doğrulanmadı |
| Yeniden üretilebilir derlemeler | 🟡 [Linux; Windows (imza kaldırılmıştır)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS kapsanmıyor | ❌ Bazı Linux derlemeleri farklıdır |
| Bağımsız doğrulama | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/specter/) |
{ .table .table-striped .align-middle }

</div>

[Tüm cüzdan karşılaştırmalarını gör]({{< ref-fallback "library/wallet-comparisons" >}})

