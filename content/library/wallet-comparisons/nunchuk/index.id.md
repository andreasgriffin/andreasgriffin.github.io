---
title: "Perbandingan Bitcoin-Safe dan Nunchuk"
description: "Bandingkan Bitcoin-Safe dan Nunchuk dari segi penyiapan dompet, keamanan, dan fitur yang didukung."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| Fitur | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| Penyiapan tanda tangan tunggal | ✅ [Wizard penyiapan]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Penyiapan dompet |
| Penyiapan multisig dan pengujian | ✅ [Pengujian menerima dan mengirim ke alamat sendiri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Penyiapan multisig](https://resources.nunchuk.io/getting-started/multidevicemultisig/); pengujian belum diverifikasi |
| Penyimpanan kunci | ✅ [Penanda tangan perangkat keras]({{< ref-fallback "library/hardware-signer-only" >}}) wajib di mainnet | 🟡 Kunci perangkat keras atau perangkat lunak |
| Dukungan perangkat keras | ✅ [Beberapa produsen]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Beberapa metode](https://nunchuk.io/learn/multi-vendor-multisig-guide); bergantung pada perangkat |
| PDF cadangan multisig | ✅ [Deskriptor yang dapat dicetak]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [Ekspor konfigurasi](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ Tidak ada kebijakan bawaan | 🟡 [Pewarisan on-chain](https://nunchuk.io/en/faq) |
| Kolaborasi penanda tangan bersama | ✅ [Sinkronisasi dan Obrolan]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [Obrolan dalam aplikasi](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Sinkronisasi privat | ✅ [Filter ringkas]({{< ref-fallback "library/compact-block-filters" >}}); tanpa kueri Electrum | 🟡 [Node sendiri melalui Electrum](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| Sinkronisasi privat secara default | ✅ [Filter ringkas]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Belum diverifikasi |
| Multisig berbantuan | ❌ Tidak ada layanan berbantuan; [ringkasan yang dapat dicetak]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Paket bantuan berbayar](https://nunchuk.io/en/faq); opsi kelola sendiri gratis |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ❓ Tidak didokumentasikan |
| Sumber terbuka | ✅ [Sumber terbuka](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Sumber terbuka](https://github.com/nunchuk-io/nunchuk-desktop) |
| Rilis bertanda tangan | ✅ [Rilis bertanda tangan]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Checksum bertanda tangan](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Build yang dapat direproduksi | 🟡 [Linux; Windows (tanda tangan dihapus)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS tidak tercakup | 🟡 [Petunjuk Linux](https://github.com/nunchuk-io/nunchuk-desktop) |
| Verifikasi independen | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): hasil beragam |
{ .table .table-striped .align-middle }

</div>

[Lihat semua perbandingan dompet]({{< ref-fallback "library/wallet-comparisons" >}})
