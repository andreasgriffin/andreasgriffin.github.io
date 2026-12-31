---
title: "Bitcoin-Safe 2.5.0: rilis Proof-of-Keys"
date: "2026-12-30"
draft: false
description: "Dasbor dompet yang lebih jelas, pembayaran yang lebih mudah, cara baru untuk menjaga kunci Anda, dan visi penyimpanan mandiri Bitcoin pada tahun 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
<p class="text-uppercase text-muted fw-semibold mb-2">Pengumuman rilis</p>
<h2 class="display-6 mb-3">Pandangan yang lebih jelas tentang Bitcoin Anda. Visi yang lebih besar untuk hak asuh diri.</h2>
<p class="lead mb-4">Bitcoin-Safe 2.5.0 membuat tugas dompet sehari-hari terasa sedikit lebih alami. Hal ini juga membawa kita lebih dekat ke tempat di mana individu, keluarga, dan bisnis dapat mengelola penyimpanan dingin mereka dengan percaya diri.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
<a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Unduh</a>yang Aman untuk Bitcoin
<a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Jelajahi rilis</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
<div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Tampilan dompet Anda yang segar</h2><p class="mb-0">Dasbor yang didesain ulang dan alur pengiriman yang lebih sederhana menjadikan hal-hal yang Anda perlukan menjadi fokus.</p></div></div></a></div>
<div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Alat yang tumbuh bersama Anda</h2><p class="mb-0">Plugin hak asuh mandiri gratis dan alat bisnis berbayar mendukung berbagai cara menggunakan Bitcoin.</p></div></div></a></div>
<div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Menatap tahun 2027</h2><p class="mb-0">Rumah jangka panjang untuk penyimpanan dingin, dibangun di tempat terbuka dan didukung oleh komunitasnya.</p></div></div></a></div>
</div>

## Dompet yang terasa seperti rumah{#dashboard}

Penyimpanan dingin didesain untuk jangka panjang, namun Anda tetap akan merasa betah setiap kali membuka dompet. Dasbor yang didesain ulang menyatukan saldo, riwayat, dan alamat penerimaan Anda dalam tampilan yang lebih jelas. Kategori membantu memberikan konteks pada angka-angka tersebut: tujuan tabungan keluarga dan cadangan bisnis masing-masing dapat mempunyai tempatnya sendiri-sendiri.

![Dasbor dompet Bitcoin-Safe yang didesain ulang menampilkan grafik saldo, kategori, alamat penerimaan, dan riwayat transaksi](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Pengiriman juga menjadi lebih mudah. Pilih kategori pembelanjaan langsung di layar Kirim dan biarkan panel input diciutkan jika Anda menginginkan aliran pembayaran yang bersih. Saat Anda ingin memilih koin satu per satu, perluas untuk pemilihan UTXO yang mendetail. Daftar dompet, pencarian alamat, dan kontrol kategori juga lebih cepat.

## Hal-hal kecil bertambah

Pemindaian yang lebih lancar atau cadangan yang lebih jelas mungkin tidak terdengar dramatis, namun inilah momen yang membuat hak asuh mandiri lebih nyaman dalam praktiknya.

-**Pemindaian QR yang lebih baik: Deteksi**meningkat dari 25% menjadi 46% dalam pengujian, sementara penggunaan CPU turun sebesar 44%.
-**Lebih banyak pilihan perangkat keras:**[Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}})dan[Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}})kini didukung. Anda juga dapat memeriksa firmware penandatangan dan pembaruan yang tersedia dari menu penandatangan.
-**Lembar cadangan PDF[yang didesain ulang]({{< ref-fallback "library/pdf-export" >}}):**lembar yang diperbarui untuk informasi yang mungkin Anda perlukan saat memulihkan dompet. Ini melengkapi ekspor warisan[]({{< ref-fallback "library/inheritance-export" >}}), yang membantu ahli waris memahami dompet Anda, dan laporan saldo[]({{< ref-fallback "library/balance-statement" >}}), yang memberikan ikhtisar PDF tentang saldo Anda.
-**Cara yang lebih mudah untuk menginstal di macOS:**[Homebrew]({{< ref-fallback "download" >}}#macos)menawarkan instalasi Bitcoin-Safe dengan satu perintah yang lancar di samping opsi pengunduhan yang ada.

## Kotak peralatan untuk cara Anda menggunakan Bitcoin{#plugins}

Di[2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}), kami memperkenalkan dasar untuk plugin. Landasan tersebut menjadi sebuah kotak peralatan: pertahankan fitur-fitur yang membantu Anda dan biarkan Bitcoin-Safe beradaptasi seiring perubahan kebutuhan Anda.

Untuk hak asuh mandiri sehari-hari, plugin gratis mencakup[Key Health]({{< ref-fallback "plugins/key-health" >}}), yang membantu Anda melacak aktivitas penandatangan dan menguji apakah perangkat dapat menandatangani, dan[Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), yang membantu perangkat tepercaya berbagi label, pesan, dan transaksi untuk penandatanganan kolaboratif.  Grafik Dompet[]({{< ref-fallback "plugins/wallet-graph" >}})menawarkan cara lain untuk menjelajahi sejarah koin Anda.

Bisnis dan orang-orang dengan alur kerja yang lebih terlibat juga dapat memilih plugin berbayar.  Jadwal[]({{< ref-fallback "plugins/schedule" >}})membantu mengatur pembayaran satu kali atau berulang; ketika pembayaran jatuh tempo, Anda meninjau, menandatangani, dan menyiarkannya sendiri.  Notifikasi[]({{< ref-fallback "plugins/notifications" >}})dapat mengirimkan peringatan dompet dan aplikasi yang dipilih ke saluran seperti email, kalender, Nostr, atau webhook. Bersama-sama, mereka membantu menjadikan Bitcoin sebagai bagian dari rutinitas kerja sekaligus menjaga Anda tetap memegang kendali.

## Percakapan manusia saat Anda membutuhkannya

Hak asuh mandiri dapat menimbulkan pertanyaan yang layak mendapatkan lebih dari tab browser lainnya. Kami telah memperkenalkan[konsultasi]({{< ref-fallback "consulting" >}})untuk panduan pribadi dan pribadi mengenai Bitcoin, keamanan dompet, dan Bitcoin-Safe, baik Anda baru memulai atau memikirkan pengaturan multisig yang lebih canggih.

## Jalan ke depan: 2027 dan seterusnya{#vision}

Visi kami adalah agar Bitcoin-Safe menjadi tempat sentral untuk mengelola penyimpanan dingin: sebuah alat yang dapat dipahami oleh setiap individu, dapat digunakan oleh sebuah keluarga bersama-sama, dan sebuah bisnis dapat menyesuaikan diri dengan prosesnya sendiri. Ini harus membantu orang melihat apa yang mereka miliki, berkoordinasi ketika mereka perlu bertindak, dan menjaga kunci dan cadangan yang memungkinkan hak asuh mandiri.

Pada tahun 2027, kami ingin terus bergerak menuju visi tersebut dengan memperjelas tugas sehari-hari, memperkuat alat untuk perawatan dan kolaborasi kunci jangka panjang, dan mengembangkan alur kerja praktis untuk organisasi. Kami juga ingin Bitcoin-Safe menjangkau lebih banyak orang dalam bahasa mereka sendiri. Ini adalah petunjuk perjalanan, bukan janji tentang ciri atau tanggal tertentu; pengalaman dan masukan Anda akan membantu menentukan apa yang akan terjadi selanjutnya.

## Dibangun di tempat terbuka, didukung bersama

Perangkat lunak bebas dan sumber terbuka membutuhkan lebih dari sekadar niat baik agar dapat bertahan lama. Perlu waktu untuk pengembangan, peninjauan, pemeliharaan, penerjemahan, dan kerja sabar dalam membantu orang. Plugin dan konsultasi berbayar adalah bagian dari upaya kami untuk menjadikan hal tersebut berkelanjutan sekaligus menjaga Bitcoin-Safe dan alat penyimpanan mandiri intinya dapat diakses.

Ada banyak cara untuk menjadi bagian dari pekerjaan itu: membantu seseorang memulai,[beri tahu kami apa yang bisa lebih baik](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem),[laporkan bug](https://github.com/andreasgriffin/bitcoin-safe/issues/new),[meningkatkan terjemahan](https://hosted.weblate.org/engage/bitcoin-safe/), atau[mendukung proyek]({{< ref-fallback "donate" >}}). Setiap kontribusi membantu mewujudkan bab berikutnya.

Terima kasih kepada semua orang yang telah menguji, menerjemahkan, berkontribusi, menyumbang, dan berbagi Bitcoin-Safe. Ini untuk membuat hak asuh diri menjadi lebih mudah didekati, bersama-sama.

<div class="alert alert-primary text-start my-5" role="alert">
<h2 class="h4 mb-2">Siap menjelajahi Bitcoin-Safe 2.5.0?</h2>
<p class="mb-3">Coba dasbor baru dan temukan alat yang sesuai dengan perjalanan penyimpanan dingin Anda.</p>
<a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Unduh</a>yang Aman untuk Bitcoin
</div>
