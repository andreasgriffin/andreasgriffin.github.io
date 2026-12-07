---
title: "Perbandingan Bitcoin-Safe dan Casa"
description: "Bandingkan Bitcoin-Safe dan Casa dalam hal penyiapan multisig, privasi, pemulihan, dan biaya."
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| Fitur | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| Penyiapan tanda tangan tunggal | ✅ [Wizard penyiapan]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| Penyiapan dan pengujian multisig | ✅ [Tes menerima dan mengirim ke diri sendiri]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Penyiapan terpandu; tes belum diverifikasi |
| Bantuan pribadi | 🟡 Panduan; atur bantuan sendiri | ✅ Termasuk; bergantung pada paket |
| Penyedia memegang sebuah kunci | ✅ Tidak; Anda memilih pemegang kunci | 🟡 Ya; kunci pemulihan |
| Membelanjakan tanpa penyedia | ✅ Ya; penanda tangan yang dipilih memenuhi ambang batas | ✅ Ya, untuk vault individual |
| Sinkronisasi privat | ✅ [Filter ringkas]({{< ref-fallback "library/compact-block-filters" >}}); tanpa kueri Electrum | ❓ Penyedia menangani data dompet |
| Sinkronisasi privat secara default | ✅ [Filter ringkas]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Metode sinkronisasi belum diverifikasi |
| Privasi | ✅ Tidak memerlukan akun kustodian | 🟡 Akun dan data dompet dibagikan |
| Biaya | ✅ Perangkat lunak gratis; perangkat keras dikenakan biaya tambahan | 🟡 Vault berbayar; Casa Pay gratis |
| Pewarisan | 🟡 [Ringkasan yang dapat dicetak]({{< ref-fallback "library/inheritance-export" >}}); tidak ada layanan terkelola | ✅ [Layanan pewarisan](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv); bergantung pada paket |
| Informasi pemulihan | ✅ [PDF deskriptor]({{< ref-fallback "library/pdf-export" >}}) dan [ringkasan pewarisan]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Pemulihan berdaulat](https://casa.io/vault) |
| Sumber terbuka | ✅ [Sumber terbuka](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [Aplikasi sumber tertutup](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| Rilis bertanda tangan | ✅ [Rilis bertanda tangan]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Belum diverifikasi |
| Build yang dapat direproduksi | 🟡 [Linux; Windows (tanda tangan dihapus)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS tidak tercakup | ❓ Belum diverifikasi |
| Verifikasi independen | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[Lihat semua perbandingan dompet]({< ref "library/wallet-comparisons" >})
