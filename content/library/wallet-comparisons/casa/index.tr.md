---
title: "Bitcoin-Safe ve Casa karşılaştırması"
description: "Bitcoin-Safe ve Casa'yı çoklu imza kurulumu, gizlilik, kurtarma ve maliyet açısından karşılaştırın."
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| Özellik | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| Tek imzalı kurulum | ✅ [Kurulum sihirbazı]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| Çoklu imza kurulumu ve testleri | ✅ [Alma ve kendine gönderme testleri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Rehberli kurulum; testler doğrulanmadı |
| Kişisel destek | 🟡 Kılavuzlar; yardımı kendiniz ayarlayın | ✅ Dahil; plana göre değişir |
| Sağlayıcı bir anahtar tutuyor | ✅ Hayır; anahtar sahiplerini siz seçersiniz | 🟡 Evet; kurtarma anahtarı |
| Sağlayıcı olmadan harcama | ✅ Evet; seçilen imzacılar eşiği karşılar | ✅ Evet, bireysel kasalar için |
| Gizli eşitleme | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}); Electrum sorgusu yok | ❓ Sağlayıcı cüzdan verilerini işler |
| Varsayılan olarak gizli eşitleme | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Eşitleme yöntemi doğrulanmadı |
| Gizlilik | ✅ Saklama hesabı gerekmez | 🟡 Hesap ve cüzdan verileri paylaşılır |
| Maliyet | ✅ Ücretsiz yazılım; donanım ek ücrete tabidir | 🟡 Ücretli kasa; Casa Pay ücretsiz |
| Miras | 🟡 [Yazdırılabilir genel bakış]({{< ref-fallback "library/inheritance-export" >}}); yönetilen hizmet yok | ✅ [Miras hizmeti](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv); plana göre değişir |
| Kurtarma bilgileri | ✅ [Tanımlayıcı PDF]({{< ref-fallback "library/pdf-export" >}}) ve [miras genel bakışı]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Egemen kurtarma](https://casa.io/vault) |
| Açık kaynak | ✅ [Açık kaynak](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [Kapalı kaynaklı uygulama](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| İmzalı sürümler | ✅ [İmzalı sürümler]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Doğrulanmadı |
| Yeniden üretilebilir derlemeler | 🟡 [Linux; Windows (imza kaldırıldı)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS kapsam dışı | ❓ Doğrulanmadı |
| Bağımsız doğrulama | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[Tüm cüzdan karşılaştırmalarını görün]({< ref "library/wallet-comparisons" >})
