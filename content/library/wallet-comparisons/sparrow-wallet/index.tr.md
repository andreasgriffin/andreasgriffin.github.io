---
title: "Bitcoin-Safe ve Sparrow Wallet karşılaştırması"
description: "Bitcoin-Safe ve Sparrow Wallet'ı cüzdan kurulumu, güvenlik ve desteklenen özellikler açısından karşılaştırın."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Özellik | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| Tek imzalı kurulum | ✅ [Kurulum sihirbazı]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Cüzdan kurulumu](https://sparrowwallet.com/docs/quick-start.html) |
| Çoklu imza kurulumu ve testleri | ✅ [Alma ve kendine gönderim testleri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Cüzdan kurulumu](https://sparrowwallet.com/features/); testler doğrulanmamış |
| Donanım ve çoklu imza | ✅ [Donanım ve çoklu imza]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Donanım ve çoklu imza |
| Anahtar saklama | ✅ [Donanım imzalayıcı]({{< ref-fallback "library/hardware-signer-only" >}}) ana ağda donanım imzalayıcı gerekir | 🟡 Donanım veya yazılım anahtarları |
| Çoklu imza yedekleme PDF'si | ✅ [Yazdırılabilir tanımlayıcı]({{< ref-fallback "library/pdf-export" >}}) | ✅ Yazdırılabilir tanımlayıcı |
| Eş imzalayanlarla paylaşım | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 PSBT dosyalarını ayrı ayrı paylaşın |
| Açık cüzdanlarda arama | ✅ [Açık cüzdanlarda arama]({{< ref-fallback "library/search" >}}) | ✅ [Açık cüzdanlarda arama](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| İşlem analizi | ✅ Coin control (UTXO kontrolü), [Para akışı]({{< ref-fallback "library/money-flow-diagram" >}}) ve [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ Coin control (UTXO kontrolü) ve İşlem düzenleyici |
| Eklentiler | ✅ [Eklentiler]({{< ref-fallback "plugins" >}}) | ❌ Yalnızca yerleşik özellikler |
| Gizli eşitleme | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}); Electrum sorgusu yok | 🟡 Kendi Bitcoin Core veya Electrum düğümünüz |
| Varsayılan olarak gizli eşitleme | ✅ [Kompakt filtreler]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [Genel sunucu](https://sparrowwallet.com/docs/quick-start.html); Kendi düğümünüz isteğe bağlı |
| Kendi düğümünü destekleme | 🟡 [Kendi eşiniz veya sunucunuz]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core veya Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| Tam düğüm doğrulaması | 🟡 Kendi düğümünüz doğrular; filtreler doğrulamaz | ✅ Kendi Bitcoin Core düğümü üzerinden |
| Açık kaynak | ✅ [Açık kaynak](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Açık kaynak |
| İmzalı sürümler | ✅ [İmzalı sürümler]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [İmzalı manifest](https://sparrowwallet.com/download/) |
| Yeniden üretilebilir derlemeler | 🟡 [Linux; Windows (imza kaldırılmış)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS kapsam dışı | 🟡 [İkili dosyalar](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); paketleme öncesinde |
| Bağımsız doğrulama | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ Tüm cüzdan karşılaştırmalarını görün]({{< ref-fallback "library/wallet-comparisons" >}})
