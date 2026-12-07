---
title: "Perbandingan Bitcoin-Safe dan Wasabi Wallet"
description: "Bandingkan Bitcoin-Safe dan Wasabi Wallet dalam hal penyiapan dompet, keamanan, dan fitur yang didukung."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Fitur | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| Penyiapan tanda tangan tunggal | ✅ [Wizard penyiapan]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Penyiapan dompet dan perangkat keras |
| Penyiapan dan pengujian multisig | ✅ [Tes penerimaan dan pengiriman ke alamat sendiri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ Tidak ada multisig bawaan |
| Penyimpanan kunci | ✅ [Penanda tangan perangkat keras]({{< ref-fallback "library/hardware-signer-only" >}}) wajib di mainnet | 🟡 Perangkat keras atau hot key untuk CoinJoin |
| Dukungan perangkat keras | ✅ [Berbagai produsen]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); hanya USB |
| PDF cadangan multisig | ✅ [Deskriptor yang dapat dicetak]({{< ref-fallback "library/pdf-export" >}}) | — Tidak ada multisig bawaan |
| Sinkronisasi privat | ✅ [Filter ringkas]({{< ref-fallback "library/compact-block-filters" >}}); tanpa kueri Electrum | ✅ [Filter ringkas](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| Sinkronisasi privat secara default | ✅ [Filter ringkas]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ Filter ringkas |
| CoinJoin | ❌ Tidak disertakan | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin dengan kunci perangkat keras | — Tidak ada CoinJoin | ❌ [Hot key diperlukan](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ❓ Tidak didokumentasikan |
| Sumber terbuka | ✅ [Sumber terbuka](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Sumber terbuka |
| Rilis bertanda tangan | ✅ [Rilis bertanda tangan]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Belum diverifikasi |
| Build yang dapat direproduksi | 🟡 [Linux; Windows (tanda tangan dihapus); macOS tidak tercakup]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [Petunjuk build](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| Verifikasi independen | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): hasil beragam |
{ .table .table-striped .align-middle }

</div>

[Lihat semua perbandingan dompet]({{< ref-fallback "library/wallet-comparisons" >}})
