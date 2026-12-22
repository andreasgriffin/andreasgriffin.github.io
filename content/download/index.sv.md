---
title: "Ladda ner"
description: "Ladda ner Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}}

{{< latest_release "header" >}}

✅ **Bitcoin-Safe meddelar dig om en nyare version och verifierar äktheten automatiskt.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows

{{< latest_release "windows" >}}

Windows binära filer är signerade, kontrollera [Code signing policy]({{< ref-fallback "code-signing-policy" >}}). Se här [Bitcoin-Safes sekretesspolicy]({{< ref-fallback "code-signing-policy" >}}).

<div class="pt-5"></div>

####  Verifiera signaturen

All mjukvara är signerad med min privata nyckel. Kontrollera att nedladdningen är äkta genom att följa dessa steg:

Importera min [offentliga nyckel]({{< gpg_key_link >}}) och verifiera signaturen med:

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu (APT Repository)

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux (Flathub)

Som ett alternativ kan Linux-användare installera Bitcoin-Safe från [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Öppna i programhanteraren</a>

{{< download_subsection >}}

##### Manuell installation

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  Verifiera signaturen

All mjukvara är signerad med min privata nyckel. Kontrollera att nedladdningen är äkta genom att följa dessa steg:

Importera min [offentliga nyckel]({{< gpg_key_link >}}) och verifiera signaturen med:

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS

<div class="pt-5"></div>

#### Homebrew

Installera först [Homebrew](https://brew.sh/) och kör sedan:

{{< homebrew_install >}}

<div class="pt-5"></div>

#### DMG

{{< latest_release "macos" >}}

MacOS-binärfilerna är inte signerade, så vänligen ignorera varningsmeddelandet.

Följ stegen för att köra Bitcoin-Safe på macOS:
- Kopiera den till din app-mapp
- Försök att öppna den så får du en varning
- Gå till *Systeminställningar* --> *Sekretess och säkerhet* --> *Öppna ändå*
- Nu kan du öppna den


<img src="/images/mac/copy-app.png" alt="macOS copy-app"   />
<img src="/images/mac/warning.png" alt="macOS warning"   />
<img src="/images/mac/disable.png" alt="macOS open Bitcoin-Safe"   />

<div class="pt-5"></div>

####  Verifiera signaturen

All mjukvara är signerad med min privata nyckel. Kontrollera att nedladdningen är äkta genom att följa dessa steg:

Importera min [offentliga nyckel]({{< gpg_key_link >}}) och verifiera signaturen med:

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  Verifiera signaturen

All mjukvara är signerad med min privata nyckel. Kontrollera att nedladdningen är äkta genom att följa dessa steg:

Importera min [offentliga nyckel]({{< gpg_key_link >}}) och verifiera signaturen med:

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  Verifiera signaturen

All mjukvara är signerad med min privata nyckel. Kontrollera att nedladdningen är äkta genom att följa dessa steg:

Importera min [offentliga nyckel]({{< gpg_key_link >}}) och verifiera signaturen med:

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
