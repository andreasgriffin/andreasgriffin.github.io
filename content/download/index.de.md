---
title: "Herunterladen"
description: "Bitcoin-Safe herunterladen"
draft: false
menu:
  footer:
    weight: 10
---

# {{< page-title >}} {.h3}

{{< latest_release "header" >}}

✅ **Bitcoin-Safe benachrichtigt Sie über neuere Versionen und überprüft automatisch deren Authentizität.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows {.download-os-heading}

{{< latest_release "windows" >}}

Kostenlose Code-Signierung, bereitgestellt von [SignPath.io](https://about.signpath.io/), Zertifikat von der [SignPath Foundation](https://signpath.org/)

<div class="pt-5"></div>

#### WinGet

Installieren Sie Bitcoin-Safe mit WinGet, indem Sie diesen Befehl in PowerShell oder Windows Terminal ausführen:

```powershell
winget install -e --id "org.bitcoin_safe.BitcoinSafe"
```

Erfordert Windows 10 oder 11 mit dem Microsoft-App-Installer (WinGet).

<div class="pt-5"></div>

####  Signatur überprüfen

Alle Software ist mit meinem privaten Schlüssel signiert. Überprüfen Sie die Authentizität des Downloads, indem Sie folgende Schritte ausführen:

Importieren Sie meinen [öffentlichen Schlüssel]({{< gpg_key_link >}}) und überprüfen Sie die Signatur mit:

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux {.download-os-heading}

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu (APT-Repository)

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux (Flathub)

Alternativ können Linux-Benutzer Bitcoin-Safe über [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe) installieren.

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Im Software-Manager öffnen</a>

{{< download_subsection >}}

##### Manuelle Installation

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  Signatur überprüfen

Alle Software ist mit meinem privaten Schlüssel signiert. Überprüfen Sie die Authentizität des Downloads, indem Sie folgende Schritte ausführen:

Importieren Sie meinen [öffentlichen Schlüssel]({{< gpg_key_link >}}) und überprüfen Sie die Signatur mit:

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS {.download-os-heading}

<div class="pt-5"></div>

#### Homebrew

Installiere zuerst [Homebrew](https://brew.sh/) und führe dann Folgendes aus:

{{< homebrew_install >}}

<div class="pt-5"></div>

#### DMG

{{< latest_release "macos" >}}

Die macOS-Binaries sind nicht signiert, daher ignorieren Sie bitte die Warnmeldung.

Bitte führen Sie die folgenden Schritte aus, um Bitcoin-Safe unter macOS zu starten:
- Kopieren Sie es in Ihren Anwendungsordner
- Wenn Sie versuchen, es zu öffnen, erhalten Sie eine Warnung
- Gehen Sie zu *Systemeinstellungen* --> *Privatsphäre & Sicherheit* --> *Trotzdem öffnen*
- Jetzt können Sie es öffnen


<img src="/images/mac/copy-app.png" alt="macOS App kopieren"   />
<img src="/images/mac/warning.png" alt="macOS Warnung"   />
<img src="/images/mac/disable.png" alt="macOS Bitcoin-Safe öffnen"   />

<div class="pt-5"></div>

####  Signatur überprüfen

Alle Software ist mit meinem privaten Schlüssel signiert. Überprüfen Sie die Authentizität des Downloads, indem Sie folgende Schritte ausführen:

Importieren Sie meinen [öffentlichen Schlüssel]({{< gpg_key_link >}}) und überprüfen Sie die Signatur mit:

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  Signatur überprüfen

Alle Software ist mit meinem privaten Schlüssel signiert. Überprüfen Sie die Authentizität des Downloads, indem Sie folgende Schritte ausführen:

Importieren Sie meinen [öffentlichen Schlüssel]({{< gpg_key_link >}}) und überprüfen Sie die Signatur mit:

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  Signatur überprüfen

Alle Software ist mit meinem privaten Schlüssel signiert. Überprüfen Sie die Authentizität des Downloads, indem Sie folgende Schritte ausführen:

Importieren Sie meinen [öffentlichen Schlüssel]({{< gpg_key_link >}}) und überprüfen Sie die Signatur mit:

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
