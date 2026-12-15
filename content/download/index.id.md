---
title: "Unduh"
description: "Unduh Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}} 

<br>

{{< latest_release >}}

✅ **Bitcoin-Safe memberi tahu Anda tentang versi yang lebih baru dan secara otomatis memverifikasi keasliannya.**

Windows binary files are signed, check the [Kebijakan penandatanganan kode]({{< ref-fallback "code-signing-policy" >}}). Lihat juga [Kebijakan privasi Bitcoin-Safe]({{< ref-fallback "code-signing-policy" >}}).

<br>
<br>

### Debian/Ubuntu (repositori APT)

{{< apt_repo_install >}}

### Linux (Flathub)

Sebagai alternatif, pengguna Linux dapat menginstal Bitcoin-Safe dari [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Buka di pengelola perangkat lunak</a>

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

<br>
<br>

###  Verifikasi tanda tangan

Semua perangkat lunak ditandatangani dengan kunci privat saya. Verifikasi bahwa unduhan ini otentik dengan mengikuti langkah-langkah berikut:

Impor [kunci publik]({{< gpg_key_link >}}) saya dan verifikasi tanda tangannya dengan:

{{< gpg_verify_tabs >}}



<br> 
<br>


<!-- ### Alternative install  via pip  on Mac, Linux, or Windows 
PyPi: https://pypi.org/project/bitcoin-safe/
python -m pip install bitcoin-safe
python -m bitcoin_safe
-->

<br>
<br>

### macOS (DMG)

{{< latest_release "macos" >}}

Biner macOS tidak ditandatangani, jadi abaikan pesan peringatan tersebut.

Ikuti langkah-langkah berikut untuk menjalankan Bitcoin-Safe di macOS:
- Salin ke folder Aplikasi Anda
- Saat mencoba membukanya, Anda akan menerima peringatan
- Masuk ke *Pengaturan Sistem* --> *Privasi & Keamanan* --> *Buka saja*
- Sekarang Anda dapat membukanya


<img src="/images/mac/copy-app.png" alt="macOS salin aplikasi"   />
<img src="/images/mac/warning.png" alt="peringatan macOS"   />
<img src="/images/mac/disable.png" alt="membuka Bitcoin-Safe di macOS"   />
