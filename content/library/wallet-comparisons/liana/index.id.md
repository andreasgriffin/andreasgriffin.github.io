---
title: "Bitcoin-Safe vs Liana"
description: "Bandingkan Bitcoin-Safe dan Liana dalam hal penyiapan dompet, keamanan, dan fitur yang didukung."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| Fitur | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| Penyiapan tanda tangan tunggal | ✅ [Panduan penyiapan]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Penyiapan dompet |
| Penyiapan multisig dan pengujian | ✅ [Uji penerimaan dan pengiriman ke diri sendiri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Penyiapan kebijakan; pengujian belum diverifikasi |
| Penyimpanan kunci | ✅ [Perangkat penanda tangan perangkat keras]({{< ref-fallback "library/hardware-signer-only" >}}) wajib di mainnet | 🟡 Kunci perangkat keras atau perangkat lunak |
| Dukungan perangkat keras | ✅ [Beberapa produsen]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Perangkat yang kompatibel dengan Miniscript |
| PDF cadangan multisig | ✅ [Deskriptor yang dapat dicetak]({{< ref-fallback "library/pdf-export" >}}) | 🟡 File deskriptor terenkripsi |
| Miniscript | ❌ Tidak ada kebijakan bawaan | ✅ [Kebijakan pengeluaran](https://lianawallet.com/) |
| Pemulihan dengan kunci waktu | ❌ Ringkasan pewarisan saja | ✅ Jalur pemulihan |
| Sinkronisasi privat | ✅ [Filter ringkas]({{< ref-fallback "library/compact-block-filters" >}}); tanpa kueri Electrum | 🟡 Node sendiri; backend lain opsional |
| Sinkronisasi privat secara default | ✅ [Filter ringkas]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Belum diverifikasi |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ❓ Tidak didokumentasikan |
| Sumber terbuka | ✅ [Sumber terbuka](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Sumber terbuka](https://github.com/wizardsardine/liana) |
| Rilis bertanda tangan | ✅ [Rilis bertanda tangan]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Checksum bertanda tangan](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Build yang dapat direproduksi | 🟡 [Linux; Windows (tanda tangan dihapus)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS tidak tercakup | 🟡 [Build Linux](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Windows dan macOS tanpa tanda tangan |
| Verifikasi independen | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[Lihat semua perbandingan dompet]({{< ref-fallback "library/wallet-comparisons" >}})
