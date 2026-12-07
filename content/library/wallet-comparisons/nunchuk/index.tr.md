---
title: "Bitcoin-Safe ve Nunchuk karşılaştırması"
description: "Bitcoin-Safe ve Nunchuk'u cüzdan kurulumu, güvenlik ve desteklenen özellikler açısından karşılaştırın."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| Özellik | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| Tek imzalı kurulum | ✅ [Kurulum sihirbazı]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Cüzdan kurulumu |
| Çoklu imzalı kurulum ve testler | ✅ [Alma ve kendine gönderme testleri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Çoklu imzalı kurulum](https://resources.nunchuk.io/getting-started/multidevicemultisig/); testler doğrulanmadı |
| Anahtar saklama | ✅ [Donanım imzalayıcı]({{< ref-fallback "library/hardware-signer-only" >}}) ana ağda zorunludur | 🟡 Donanım veya yazılım anahtarları |
| Donanım desteği | ✅ [Birden fazla üretici]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Birden fazla yöntem](https://nunchuk.io/learn/multi-vendor-multisig-guide); cihaza göre değişir |
| Çoklu imza yedekleme PDF'si | ✅ [Yazdırılabilir tanımlayıcı]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [Yapılandırmayı dışa aktarma](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ Yerel politika desteği yok | 🟡 [Zincir üstü miras](https://nunchuk.io/en/faq) |
| Eş imzalayanlarla iş birliği | ✅ [Eşitleme ve Sohbet]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [Uygulama içi sohbet](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Özel eşitleme | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}); Electrum sorgusu yok | 🟡 [Electrum üzerinden kendi düğümünüz](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| Varsayılan olarak özel eşitleme | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Doğrulanmadı |
| Yardımlı çoklu imza | ❌ Yardımlı hizmet yok; [yazdırılabilir genel bakış]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Ücretli yardımlı planlar](https://nunchuk.io/en/faq); ücretsiz kendi kendine yönetim seçeneği |
| Eklentiler | ✅ [Eklentiler]({{< ref-fallback "plugins" >}}) | ❓ Belgelenmemiş |
| Açık kaynak | ✅ [Açık kaynak](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Açık kaynak](https://github.com/nunchuk-io/nunchuk-desktop) |
| İmzalı sürümler | ✅ [İmzalı sürümler]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [İmzalı sağlama toplamları](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Tekrarlanabilir derlemeler | 🟡 [Linux; Windows (imza kaldırılmıştır)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS kapsam dışıdır | 🟡 [Linux yönergeleri](https://github.com/nunchuk-io/nunchuk-desktop) |
| Bağımsız doğrulama | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): karışık sonuçlar |
{ .table .table-striped .align-middle }

</div>

[Tüm cüzdan karşılaştırmalarını gör]({{< ref-fallback "library/wallet-comparisons" >}})
