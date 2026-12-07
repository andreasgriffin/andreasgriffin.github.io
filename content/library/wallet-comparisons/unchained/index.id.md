---
title: "Perbandingan Bitcoin-Safe dan Unchained"
description: "Bandingkan Bitcoin-Safe dan Unchained dalam hal penyiapan multisig, privasi, pemulihan, dan biaya."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| Fitur | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| Penyiapan tanda tangan tunggal | [Wizard penyiapan]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | Proses awal yang berfokus pada multisig |
| Penyiapan dan pengujian multisig | [Pengujian penerimaan dan pengiriman ke alamat sendiri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [Panduan penyiapan](https://diy.unchained.com/build-a-vault); pengujian belum diverifikasi |
| Bantuan pribadi | Panduan; atur bantuan sendiri | Dukungan concierge tersedia |
| Penyedia memegang satu kunci | Tidak; Anda memilih pemegang kunci | Ya; satu kunci vault |
| Membelanjakan tanpa penyedia | Ya; para penanda tangan yang dipilih memenuhi ambang batas | Ya; klien memegang dua kunci |
| Sinkronisasi privat | [Filter ringkas]({{< ref-fallback "library/compact-block-filters" >}}); tanpa kueri Electrum | Penyedia menerima kunci publik |
| Sinkronisasi privat secara default | [Filter ringkas]({{< ref-fallback "library/compact-block-filters" >}}) | Metode sinkronisasi belum diverifikasi |
| Privasi | Tidak memerlukan akun kustodian | Akun, identitas, dan kunci publik |
| Biaya | Perangkat lunak gratis; perangkat keras dikenai biaya tambahan | Vault berbayar; layanan concierge dikenai biaya tambahan |
| Pewarisan | [Ringkasan yang dapat dicetak]({{< ref-fallback "library/inheritance-export" >}}); tidak ada layanan terkelola | [Protokol pewarisan](https://help.unchained.com/unchained-inheritance-materials) |
| Informasi pemulihan | [PDF descriptor]({{< ref-fallback "library/pdf-export" >}}) dan [ringkasan pewarisan]({{< ref-fallback "library/inheritance-export" >}}) | File konfigurasi dan [Caravan](https://help.unchained.com/what-is-caravan) |
| Sumber terbuka | [Sumber terbuka](https://github.com/andreasgriffin/bitcoin-safe) | Platform terhosting; [Caravan](https://help.unchained.com/what-is-caravan) bersifat sumber terbuka |
| Rilis bertanda tangan | [Rilis bertanda tangan]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Layanan terhosting |
| Build yang dapat direproduksi | [Linux; Windows (tanda tangan dihapus)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS tidak tercakup | — Layanan terhosting |
| Verifikasi independen | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Layanan terhosting |
{ .table .table-striped .align-middle }

</div>

[Lihat semua perbandingan dompet]({{< ref-fallback "library/wallet-comparisons" >}})
