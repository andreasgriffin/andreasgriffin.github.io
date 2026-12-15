---
title: "İndir"
description: "Bitcoin-Safe'i indirin"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}} 

<br>

{{< latest_release "header" >}}

✅ **Bitcoin-Safe sizi daha yeni bir sürüm olduğunda bilgilendirir ve özgünlüğünü otomatik olarak doğrular.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows

{{< latest_release "windows" >}}

Windows ikili dosyaları imzalanmıştır, [Code signing policy]({{< ref-fallback "code-signing-policy" >}}) belgesine göz atın. Burada ayrıca [Bitcoin-Safe gizlilik politikası]({{< ref-fallback "code-signing-policy" >}}) bulunmaktadır.

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux

{{< latest_release "linux" >}}

### Debian/Ubuntu (APT deposu) ile kurulum

{{< apt_repo_install >}}

### Linux (Flathub)

Alternatif olarak Linux kullanıcıları Bitcoin-Safe'i [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe) üzerinden kurabilir.

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Yazılım yöneticisinde aç</a>

#### Manuel kurulum

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS

#### Homebrew

{{< homebrew_install >}}

#### DMG

{{< latest_release "macos" >}}

macOS ikili dosyaları imzalanmamıştır, bu yüzden lütfen uyarı mesajını görmezden gelin.

Bitcoin-Safe'i macOS'ta çalıştırmak için şu adımları izleyin:
- Uygulama klasörünüze kopyalayın
- Açmayı denediğinizde bir uyarı alacaksınız
- *Sistem Ayarları* --> *Gizlilik & Güvenlik* --> *Yine de Aç* kısmına gidin
- Şimdi açabilirsiniz


<img src="/images/mac/copy-app.png" alt="macOS uygulamayı kopyala"   />
<img src="/images/mac/warning.png" alt="macOS uyarı"   />
<img src="/images/mac/disable.png" alt="macOS Bitcoin-Safe'i aç"   />

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}

###  İmzayı doğrulayın

Tüm yazılımlar özel anahtarımla imzalanmıştır. İndirmenin orijinal olduğunu doğrulamak için şu adımları izleyin:

Benim [açık anahtarımı]({{< gpg_key_link >}}) içe aktarın ve imzayı şu komutla doğrulayın:

{{< gpg_verify_tabs >}}
