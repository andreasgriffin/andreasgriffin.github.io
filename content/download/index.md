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

# {{< page-title >}} {.h3}

{{< latest_release "header" >}}

✅ **Bitcoin-Safe notifies you of a newer version and verifies the authenticity automatically.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows {.download-os-heading}

{{< latest_release "windows" >}}

Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/)

<div class="pt-5"></div>

#### WinGet

Install Bitcoin-Safe with WinGet by running this command in PowerShell or Windows Terminal:

```powershell
winget install -e --id "org.bitcoin_safe.BitcoinSafe"
```

Requires Windows 10 or 11 with Microsoft's App Installer (WinGet).

<div class="pt-5"></div>

####  Verify signature

All software is signed with my private key. Verify the download is authentic by following these steps:

Import my [public key]({{< gpg_key_link >}}) and verify the signature with:

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux {.download-os-heading}

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu (APT Repository)

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux (Flathub)

As an alternative, Linux users can install Bitcoin-Safe from [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Open in software manager</a>

{{< download_subsection >}}

##### Manual installation

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  Verify signature

All software is signed with my private key. Verify the download is authentic by following these steps:

Import my [public key]({{< gpg_key_link >}}) and verify the signature with:

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS {.download-os-heading}

<div class="pt-5"></div>

#### Homebrew

Install [Homebrew](https://brew.sh/) first, then run:

{{< homebrew_install >}}

<div class="pt-5"></div>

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

<div class="pt-5"></div>

####  Verify signature

All software is signed with my private key. Verify the download is authentic by following these steps:

Import my [public key]({{< gpg_key_link >}}) and verify the signature with:

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  Verify signature

All software is signed with my private key. Verify the download is authentic by following these steps:

Import my [public key]({{< gpg_key_link >}}) and verify the signature with:

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  Verify signature

All software is signed with my private key. Verify the download is authentic by following these steps:

Import my [public key]({{< gpg_key_link >}}) and verify the signature with:

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
