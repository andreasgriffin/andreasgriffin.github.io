---
title: "Kebijakan Privasi"
description: "Kebijakan Privasi – Aplikasi Bitcoin-Safe, Situs Web"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/id/code-signing-policy/"
  - "/id/bitcoin-safe-privacy-policy/"
---

# Kebijakan Privasi

## Aplikasi Bitcoin-Safe

Program ini secara default menggunakan
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) untuk mengambil dan memindai data blockchain dari peer Bitcoin tanpa menanyakan alamat dompet ke server Electrum
- mengambil informasi biaya mempool dari [mempool.space](https://mempool.space/)

Anda dapat mengatur server Electrum, Esplora, atau RPC sendiri di pengaturan jaringan. Dompet yang sudah ada dapat mempertahankan pengaturan jaringan sebelumnya.

Saat mengaktifkan fitur Sync&Chat [default relays](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) digunakan untuk mentransmisikan data terenkripsi ke perangkat tepercaya yang Anda setujui. Anda dapat menentukan relay Anda sendiri di pengaturan Sync&Chat.

Peer Bitcoin dan layanan jaringan dapat melihat metadata koneksi seperti alamat IP Anda. Blok yang diminta serta server atau relay yang Anda pilih juga dapat memengaruhi privasi.

### Metadata dompet dan akun keuangan

Bitcoin-Safe menyimpan status dompet dan metadata terkait dalam database dompet lokal di perangkat Anda. Tergantung pada dompet dan fitur yang Anda gunakan, hal ini dapat mencakup:

- Nama dompet dan akun serta struktur akun.
- Deskriptor keluaran, kunci publik yang diperluas (xpubs), sidik jari master, jalur derivasi, dan konfigurasi penanda tangan.
- Menerima dan mengubah alamat, ID dan riwayat transaksi, keluaran transaksi yang belum terpakai (UTXO), saldo, dan status blockchain terkait.
- Label alamat dan transaksi, kategori koin, catatan atau memo, dan metadata dompet lainnya.
- Metadata akun publik yang diimpor dari aplikasi dompet yang didukung atau file cadangan dompet.

Informasi ini dapat mengungkapkan kepemilikan dompet, saldo, aktivitas keuangan, atau hubungan antar alamat. Ini bisa berupa informasi keuangan sensitif meskipun terdiri dari kunci publik atau data blockchain publik, bukan kunci pribadi atau frasa pemulihan.

### Basis data dan enkripsi dompet lokal

Basis data dompet tetap ada di perangkat Anda. **Bitcoin-Safe tidak pernah mengunggah basis data dompet itu sendiri ke situs web.** Basis data tidak dikirim ke situs web Bitcoin-Safe atau diunggah sebagai file basis data ke situs web lain.

Jika Anda menetapkan kata sandi dompet, data dompet yang disimpan di perangkat Anda dienkripsi menggunakan kata sandi tersebut. Jika Anda tidak menetapkan kata sandi dompet, enkripsi berbasis kata sandi ini tidak diaktifkan. Jaga keamanan perangkat Anda dan semua file dompet atau cadangan yang diekspor.

Fakta bahwa database tidak diunggah tidak berarti bahwa tidak ada informasi terkait dompet individu yang dikirimkan. Beberapa koneksi jaringan dan fitur opsional mengirimkan permintaan khusus atau pesan terenkripsi, seperti dijelaskan di bawah. Transmisi tersebut terpisah dari pengunggahan database dompet lokal.

### Layanan jaringan dan fitur opsional

- **Informasi biaya dan rekan Bitcoin:** Bitcoin-Safe menggunakan rekan Bitcoin untuk mengambil dan memindai data blockchain dengan Filter Blok Ringkas, tanpa menanyakan alamat dompet ke server Electrum secara default. Itu juga meminta informasi biaya dari [mempool.space](https://mempool.space/). Layanan ini dapat mengamati metadata koneksi seperti alamat IP Anda dan permintaan jaringan yang mereka terima.
- **Server khusus:** Jika Anda mengonfigurasi server Electrum, Esplora, atau RPC, Bitcoin-Safe mengirimkan permintaan yang diperlukan untuk fungsi dompet yang Anda gunakan ke server tersebut. Tergantung pada server dan protokolnya, operator mungkin dapat melihat informasi terkait dompet seperti alamat, skrip, ID transaksi, atau aktivitas yang terkait dengan koneksi Anda.
- **Sinkronisasi & Obrolan:** Jika Anda mengaktifkan Sinkronisasi & Obrolan, Bitcoin-Safe mengirimkan pesan sinkronisasi dan kolaborasi terenkripsi terpisah ke server relai yang dikonfigurasi sehingga perangkat Anda yang disetujui dapat bertukar informasi. Ini bukan unggahan database dompet. Operator relai masih dapat mengamati metadata koneksi, seperti alamat IP, waktu koneksi, dan pola lalu lintas. Anda dapat mengonfigurasi relai Anda sendiri di pengaturan fitur.
- **Plugin pihak ketiga:** Plugin dapat diberikan akses ke informasi dompet, termasuk label, alamat, dan transaksi. Sebuah plugin dapat memproses atau mengirimkan informasi yang dapat diaksesnya sesuai dengan fungsinya dan praktik penerbitnya. Instal plugin hanya dari penerbit yang Anda percayai dan tinjau informasi privasinya.
- **Impor dan ekspor:** File yang Anda pilih untuk diimpor diproses oleh Bitcoin-Safe untuk impor yang diminta. File dan cadangan dompet yang diekspor adalah salinan terpisah dan mungkin berisi metadata dompet atau akun sensitif; lindungi mereka dengan hati-hati.

Proyek Bitcoin-Safe tidak mengontrol praktik privasi operator node eksternal, penyedia server, operator relai, atau penerbit plugin pihak ketiga. Kebijakan dan pengaturan mereka sendiri berlaku saat Anda menggunakan layanan mereka.

## Situs Web

Situs web ini tidak mengumpulkan data atau menyetel kuki.
