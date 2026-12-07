---
title: "Bitcoin-Safe ve BitBoxApp karşılaştırması"
description: "Bitcoin-Safe ve BitBoxApp'i cüzdan kurulumu, güvenlik ve desteklenen özellikler açısından karşılaştırın."
draft: false
logo_url: "https://bitbox.swiss/assets/favicons/favicon-196-be2bf1dec26f852b949102c2bac31743.png"
logo_name: "BitBox"
---

# {{< page-title >}}

<div class="table-responsive">

| Özellik | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BitBoxApp |
| --- | --- | --- |
| Tek imzalı kurulum | ✅ [Kurulum sihirbazı]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Uygulama içi yönlendirme |
| Çoklu imza kurulumu ve testleri | ✅ [Alma ve kendine gönderme testleri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Üçüncü taraf uygulama gerekir |
| Anahtar depolama | ✅ [Donanım imzalayıcı]({{< ref-fallback "library/hardware-signer-only" >}}) ana ağda gereklidir | ✅ BitBox'taki anahtarlar |
| Donanım desteği | ✅ [Birden fazla üretici]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 BitBox cihazları |
| Çoklu imza yedekleme PDF'i | ✅ [Yazdırılabilir tanımlayıcı]({{< ref-fallback "library/pdf-export" >}}) | — Üçüncü taraf uygulama gerekir |
| Özel eşitleme | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}); Electrum sorgusu yok | 🟡 [Kendi Electrum sunucunuz](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing); diğer sunucuları kaldırın |
| Varsayılan olarak özel eşitleme | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [BitBox sunucuları](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing) |
| Eklentiler | ✅ [Eklentiler]({{< ref-fallback "plugins" >}}) | ❓ Belgelenmemiş |
| Açık kaynak | ✅ [Açık kaynak](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Açık kaynak](https://bitbox.swiss/bitbox02/security-features/) |
| İmzalı sürümler | ✅ [İmzalı sürümler]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Doğrulanmadı |
| Yeniden üretilebilir derlemeler | 🟡 [Linux; Windows (imza kaldırılmış)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS kapsam dışı | ❓ Doğrulanmadı |
| Bağımsız doğrulama | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Doğrulanmadı |
{ .table .table-striped .align-middle }

</div>

[Tüm cüzdan karşılaştırmalarını görün]({{< ref-fallback "library/wallet-comparisons" >}})
