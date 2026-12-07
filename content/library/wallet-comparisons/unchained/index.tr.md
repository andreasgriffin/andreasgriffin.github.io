---
title: "Bitcoin-Safe ve Unchained karşılaştırması"
description: "Bitcoin-Safe ile Unchained'i çoklu imza kurulumu, gizlilik, kurtarma ve maliyet açısından karşılaştırın."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| Özellik | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| Tek imzalı kurulum | [Kurulum sihirbazı]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | Çoklu imza odaklı başlangıç |
| Çoklu imza kurulumu ve testleri | [Alma ve kendine gönderme testleri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [Kurulum kılavuzu](https://diy.unchained.com/build-a-vault); testler doğrulanmadı |
| Kişisel destek | Kılavuzlar; yardımı kendiniz ayarlayın | Danışman desteği mevcut |
| Sağlayıcı bir anahtar tutar | Hayır; anahtar sahiplerini siz seçersiniz | Evet; bir kasa anahtarı |
| Sağlayıcı olmadan harcama | Evet; seçilen imzacılar eşiği karşılar | Evet; müşteri iki anahtar tutar |
| Özel senkronizasyon | [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}); Electrum sorgusu yok | Sağlayıcı açık anahtarları alır |
| Varsayılan olarak özel senkronizasyon | [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}) | Senkronizasyon yöntemi doğrulanmadı |
| Gizlilik | Saklama hesabı gerekmez | Hesap, kimlik belgesi ve açık anahtarlar |
| Maliyet | Ücretsiz yazılım; donanım ek ücrete tabidir | Ücretli kasa; danışmanlık ek ücrete tabidir |
| Miras | [Yazdırılabilir genel bakış]({{< ref-fallback "library/inheritance-export" >}}); yönetilen hizmet yok | [Miras protokolü](https://help.unchained.com/unchained-inheritance-materials) |
| Kurtarma bilgileri | [Tanımlayıcı PDF]({{< ref-fallback "library/pdf-export" >}}) ve [miras genel bakışı]({{< ref-fallback "library/inheritance-export" >}}) | Yapılandırma dosyası ve [Caravan](https://help.unchained.com/what-is-caravan) |
| Açık kaynak | [Açık kaynak](https://github.com/andreasgriffin/bitcoin-safe) | Barındırılan platform; [Caravan](https://help.unchained.com/what-is-caravan) açık kaynaklıdır |
| İmzalı sürümler | [İmzalı sürümler]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Barındırılan hizmet |
| Yeniden üretilebilir derlemeler | [Linux; Windows (imza kaldırılmıştır)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS kapsam dışıdır | — Barındırılan hizmet |
| Bağımsız doğrulama | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Barındırılan hizmet |
{ .table .table-striped .align-middle }

</div>

[Tüm cüzdan karşılaştırmalarını görün]({{< ref-fallback "library/wallet-comparisons" >}})
