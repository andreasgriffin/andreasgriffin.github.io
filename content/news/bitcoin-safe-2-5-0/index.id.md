---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0: rilis Proof-of-Keys"
date: "2026-12-30"
draft: false
description: "Dasbor dompet yang lebih jelas, pembayaran yang lebih mudah, cara baru merawat kunci Anda, dan visi untuk penyimpanan mandiri Bitcoin pada 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Pengumuman rilis</p>
    <h2 class="display-6 mb-3">Pandangan yang lebih jelas atas Bitcoin Anda. Visi yang lebih besar untuk penyimpanan mandiri.</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0 membuat aktivitas dompet sehari-hari terasa lebih alami. Rilis ini juga membawa kita lebih dekat ke masa ketika individu, keluarga, dan bisnis dapat mengelola penyimpanan dingin mereka dengan percaya diri.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Unduh Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Jelajahi rilis ini</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Tampilan baru untuk dompet Anda</h2><p class="mb-0">Dasbor yang didesain ulang dan alur pengiriman yang lebih sederhana menonjolkan hal-hal yang Anda perlukan.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Perangkat yang berkembang bersama Anda</h2><p class="mb-0">Plugin penyimpanan mandiri gratis dan perangkat bisnis berbayar mendukung beragam cara menggunakan Bitcoin.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Menatap 2027</h2><p class="mb-0">Rumah jangka panjang untuk penyimpanan dingin, dikembangkan secara terbuka dan didukung oleh komunitasnya.</p></div></div></a></div>
</div>

## Dompet yang terasa seperti rumah sendiri {#dashboard}

Penyimpanan dingin dirancang untuk jangka panjang, tetapi Anda tetap seharusnya merasa nyaman setiap kali membuka dompet. Dasbor yang didesain ulang menyatukan saldo, riwayat, dan alamat penerimaan dalam tampilan yang lebih jelas. Kategori membantu memberi konteks pada angka-angka tersebut: target tabungan keluarga dan cadangan bisnis masing-masing dapat memiliki tempat tersendiri.

![Dasbor dompet Bitcoin-Safe yang didesain ulang, menampilkan grafik saldo, kategori, alamat penerimaan, dan riwayat transaksi](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Mengirim Bitcoin juga kini lebih sederhana. Pilih kategori pengeluaran langsung dari layar Kirim dan biarkan panel input tetap tertutup jika Anda menginginkan alur pembayaran yang ringkas. Jika ingin memilih koin satu per satu, buka panel tersebut untuk memilih UTXO secara terperinci. Daftar dompet, pencarian alamat, dan kontrol kategori juga kini lebih cepat.

## Hal-hal kecil yang membawa perubahan

Pemindaian yang lebih lancar atau cadangan yang lebih jelas mungkin terdengar tidak terlalu dramatis, tetapi hal-hal inilah yang membuat penyimpanan mandiri lebih nyaman dalam praktiknya.

- **Pemindaian QR yang lebih baik:** dalam pengujian, tingkat deteksi meningkat dari 25% menjadi 46%, sementara penggunaan CPU turun sebesar 44%.
- **Lebih banyak pilihan perangkat keras:** [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) dan [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}) kini didukung. Anda juga dapat memeriksa firmware penanda tangan dan pembaruan yang tersedia melalui menu penanda tangan.
- **[Lembar cadangan PDF]({{< ref-fallback "library/pdf-export" >}}) yang didesain ulang:** lembar baru berisi informasi yang mungkin Anda perlukan saat memulihkan dompet. Lembar ini melengkapi [ekspor warisan]({{< ref-fallback "library/inheritance-export" >}}), yang membantu ahli waris memahami dompet Anda, serta [laporan saldo]({{< ref-fallback "library/balance-statement" >}}), yang menyediakan ikhtisar saldo dalam format PDF.
- **Instalasi macOS yang lebih mudah:** [Homebrew]({{< ref-fallback "download" >}}#macos) menyediakan instalasi Bitcoin-Safe yang lancar dengan satu perintah, selain pilihan unduhan yang sudah tersedia.

## Perangkat lengkap untuk cara Anda menggunakan Bitcoin {#plugins}

Dalam versi [2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}), kami memperkenalkan fondasi untuk plugin. Kini fondasi itu berkembang menjadi seperangkat alat: gunakan fitur yang membantu Anda dan biarkan Bitcoin-Safe menyesuaikan diri seiring perubahan kebutuhan.

Untuk penyimpanan mandiri sehari-hari, plugin gratis mencakup [Key Health]({{< ref-fallback "plugins/key-health" >}}), yang membantu Anda memantau aktivitas penanda tangan dan menguji apakah perangkat dapat menandatangani, serta [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), yang memungkinkan perangkat tepercaya berbagi label, pesan, dan transaksi untuk penandatanganan kolaboratif. [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) menawarkan cara lain untuk menjelajahi riwayat koin Anda.

Bisnis dan pengguna dengan alur kerja yang lebih rumit juga dapat memilih plugin berbayar. [Schedule]({{< ref-fallback "plugins/schedule" >}}) membantu mengatur pembayaran satu kali atau berulang; ketika pembayaran jatuh tempo, Anda sendiri yang meninjau, menandatangani, dan menyiarkannya ke jaringan. [Notifications]({{< ref-fallback "plugins/notifications" >}}) dapat mengirim peringatan dompet dan aplikasi yang dipilih ke saluran seperti email, kalender, Nostr, atau webhook. Bersama-sama, plugin ini membantu menjadikan Bitcoin bagian dari rutinitas kerja sekaligus memastikan kendali tetap berada di tangan Anda.

## Percakapan langsung dengan manusia saat Anda membutuhkannya

Penyimpanan mandiri dapat menimbulkan pertanyaan yang membutuhkan lebih dari sekadar tab peramban tambahan. Kami telah menghadirkan layanan [konsultasi]({{< ref-fallback "consulting" >}}) untuk panduan pribadi satu lawan satu tentang Bitcoin, keamanan dompet, dan Bitcoin-Safe, baik jika Anda baru memulai maupun sedang mempertimbangkan pengaturan multisig yang lebih canggih.

## Langkah berikutnya: 2027 dan seterusnya {#vision}

Visi kami adalah menjadikan Bitcoin-Safe sebagai tempat utama untuk mengelola penyimpanan dingin: alat yang dapat dipahami individu, digunakan bersama oleh keluarga, dan disesuaikan dengan proses bisnis. Alat ini seharusnya membantu orang melihat apa yang mereka miliki, berkoordinasi saat perlu bertindak, serta merawat kunci dan cadangan yang memungkinkan penyimpanan mandiri.

Pada 2027, kami ingin terus mendekati visi tersebut dengan memperjelas tugas sehari-hari, memperkuat perangkat untuk perawatan kunci jangka panjang dan kolaborasi, serta mengembangkan alur kerja praktis bagi organisasi. Kami juga ingin Bitcoin-Safe menjangkau lebih banyak orang dalam bahasa mereka sendiri. Ini adalah arah perjalanan, bukan janji tentang fitur atau tanggal tertentu; pengalaman dan masukan Anda akan membantu membentuk langkah selanjutnya.

## Dikembangkan secara terbuka, didukung bersama

Perangkat lunak gratis dan sumber terbuka membutuhkan lebih dari sekadar niat baik agar dapat bertahan. Dibutuhkan waktu untuk pengembangan, peninjauan, pemeliharaan, penerjemahan, dan upaya sabar dalam membantu orang. Plugin berbayar dan konsultasi merupakan bagian dari upaya kami agar pekerjaan ini berkelanjutan, sembari menjaga Bitcoin-Safe dan perangkat inti penyimpanan mandirinya tetap mudah diakses.

Ada banyak cara untuk ikut berkontribusi: bantu seseorang memulai, [beri tahu kami apa yang bisa diperbaiki](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [laporkan bug](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [perbaiki terjemahan](https://hosted.weblate.org/engage/bitcoin-safe/), atau [dukung proyek ini]({{< ref-fallback "donate" >}}). Setiap kontribusi membantu mewujudkan babak berikutnya.

Terima kasih kepada semua orang yang telah menguji, menerjemahkan, berkontribusi, berdonasi, dan membagikan Bitcoin-Safe. Mari bersama-sama menjadikan penyimpanan mandiri sedikit lebih mudah dijangkau.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Siap menjelajahi Bitcoin-Safe 2.5.0?</h2>
  <p class="mb-3">Coba dasbor baru dan temukan perangkat yang sesuai dengan perjalanan penyimpanan dingin Anda.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Unduh Bitcoin-Safe</a>
</div>
