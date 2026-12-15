---
aliases:
  - "/download/"
title: "Download"
description: "Download Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}} 

<br>

{{< latest_release "header" >}}

✅ **Bitcoin-Safe notifies you of a newer version and verifies the authenticity automatically.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows

{{< latest_release "windows" >}}

Windows binary files are signed, check the [Code signing policy]({{< ref-fallback "code-signing-policy" >}}). See here the   [Bitcoin-Safe privacy policy]({{< ref-fallback "code-signing-policy" >}}).

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux

{{< latest_release "linux" >}}

### Debian/Ubuntu (APT Repository)

{{< apt_repo_install >}}

### Linux (Flathub)

As an alternative, Linux users can install Bitcoin-Safe from [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Open in software manager</a>

#### Manual installation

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

The  MacOS binaries are not signed, so please disregard the warning message.

Please follow the steps to run Bitcoin-Safe on macOS:
- Copy it into your app folder
- Try to open it you will get a warning
- Go into the *System Settings* --> *Privacy & Security* --> *Open Anyway*
- Now you can open it


<img src="/images/mac/copy-app.png" alt="macOS copy-app"   />
<img src="/images/mac/warning.png" alt="macOS warning"   />
<img src="/images/mac/disable.png" alt="macOS open Bitcoin-Safe"   />

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}

###  Verify signature

All software is signed with my private key. Verify the download is authentic by following these steps:

Import my [public key]({{< gpg_key_link >}}) and verify the signature with:

{{< gpg_verify_tabs >}}
