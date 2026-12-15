---
title: "Herunterladen"
description: "Bitcoin-Safe herunterladen"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}} 

<br>

{{< latest_release "header" >}}

✅ **Bitcoin-Safe benachrichtigt Sie über neuere Versionen und überprüft automatisch deren Authentizität.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows

{{< latest_release "windows" >}}

Windows-Binärdateien sind signiert, prüfen Sie die [Richtlinie zur Code-Signatur]({{< ref-fallback "code-signing-policy" >}}). Lesen Sie hier die [Bitcoin-Safe Datenschutzerklärung]({{< ref-fallback "code-signing-policy" >}}).

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux

{{< latest_release "linux" >}}

### Debian/Ubuntu (APT-Repository)

{{< apt_repo_install >}}

### Linux (Flathub)

Alternativ können Linux-Benutzer Bitcoin-Safe über [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe) installieren.

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Im Software-Manager öffnen</a>

#### Manuelle Installation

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

Die macOS-Binaries sind nicht signiert, daher ignorieren Sie bitte die Warnmeldung.

Bitte führen Sie die folgenden Schritte aus, um Bitcoin-Safe unter macOS zu starten:
- Kopieren Sie es in Ihren Anwendungsordner
- Wenn Sie versuchen, es zu öffnen, erhalten Sie eine Warnung
- Gehen Sie zu *Systemeinstellungen* --> *Privatsphäre & Sicherheit* --> *Trotzdem öffnen*
- Jetzt können Sie es öffnen


<img src="/images/mac/copy-app.png" alt="macOS App kopieren"   />
<img src="/images/mac/warning.png" alt="macOS Warnung"   />
<img src="/images/mac/disable.png" alt="macOS Bitcoin-Safe öffnen"   />

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}

###  Signatur überprüfen

Alle Software ist mit meinem privaten Schlüssel signiert. Überprüfen Sie die Authentizität des Downloads, indem Sie folgende Schritte ausführen:

Importieren Sie meinen [öffentlichen Schlüssel]({{< gpg_key_link >}}) und überprüfen Sie die Signatur mit:

{{< gpg_verify_tabs >}}
