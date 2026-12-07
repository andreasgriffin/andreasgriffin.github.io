---
title: "Bitcoin-Safe vs Liana"
description: "Bitcoin-Safe ve Liana'yı cüzdan kurulumu, güvenlik ve desteklenen özellikler açısından karşılaştırın."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| Özellik | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| Tek imzalı kurulum | ✅ [Kurulum sihirbazı]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Cüzdan kurulumu |
| Çoklu imza kurulumu ve testleri | ✅ [Alma ve kendine gönderme testleri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Politika kurulumu; testler doğrulanmadı |
| Anahtar saklama | ✅ [Donanım imzalayıcı]({{< ref-fallback "library/hardware-signer-only" >}}) mainnet'te zorunludur | 🟡 Donanım veya yazılım anahtarları |
| Donanım desteği | ✅ [Birden çok üretici]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Miniscript uyumlu cihazlar |
| Çoklu imza yedekleme PDF'si | ✅ [Yazdırılabilir tanımlayıcı]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Şifrelenmiş tanımlayıcı dosyası |
| Miniscript | ❌ Yerel politika desteği yok | ✅ [Harcama politikaları](https://lianawallet.com/) |
| Zaman kilitli kurtarma | ❌ Yalnızca mirasa genel bakış | ✅ Kurtarma yolları |
| Özel eşitleme | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}); Electrum sorgusu yok | 🟡 Kendi düğümü; diğer arka uçlar isteğe bağlı |
| Varsayılan olarak özel eşitleme | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Doğrulanmadı |
| Eklentiler | ✅ [Eklentiler]({{< ref-fallback "plugins" >}}) | ❓ Belgelenmemiş |
| Açık kaynak | ✅ [Açık kaynak](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Açık kaynak](https://github.com/wizardsardine/liana) |
| İmzalı sürümler | ✅ [İmzalı sürümler]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [İmzalı sağlama toplamları](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Yeniden üretilebilir derlemeler | 🟡 [Linux; Windows (imza kaldırılmış)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS kapsam dışı | 🟡 [Linux derlemeleri](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); İmzasız Windows ve macOS |
| Bağımsız doğrulama | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[Tüm cüzdan karşılaştırmalarını gör]({{< ref-fallback "library/wallet-comparisons" >}})
