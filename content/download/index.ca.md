---
title: "Descarrega"
description: "Descarrega Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

# {{< page-title >}} {.h3}

{{< latest_release "header" >}}

✅ **Bitcoin-Safe et notifica quan hi ha una nova versió i en verifica l'autenticitat automàticament.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows {.download-os-heading}

{{< latest_release "windows" >}}

La signatura de codi gratuïta és proporcionada per [SignPath.io](https://about.signpath.io/), i el certificat és emès per la [SignPath Foundation](https://signpath.org/)

<div class="pt-5"></div>

#### WinGet

Instal·la Bitcoin-Safe amb WinGet executant aquesta ordre al PowerShell o al Windows Terminal:

```powershell
winget install -e --id "org.bitcoin_safe.BitcoinSafe"
```

Cal Windows 10 o 11 amb l’Instal·lador d’aplicacions de Microsoft (WinGet).

<div class="pt-5"></div>

####  Verificar la signatura

Tot el programari està signat amb la meva clau privada. Verifica que la descàrrega és autèntica seguint aquests passos:

Importa la meva [clau pública]({{< gpg_key_link >}}) i verifica la signatura amb:

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux {.download-os-heading}

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu (repositori APT)

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux (Flathub)

Com a alternativa, els usuaris de Linux poden instal·lar Bitcoin-Safe des de [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Obre al gestor de programari</a>

{{< download_subsection >}}

##### Instal·lació manual

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  Verificar la signatura

Tot el programari està signat amb la meva clau privada. Verifica que la descàrrega és autèntica seguint aquests passos:

Importa la meva [clau pública]({{< gpg_key_link >}}) i verifica la signatura amb:

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS {.download-os-heading}

<div class="pt-5"></div>

#### Homebrew

Instal·la primer [Homebrew](https://brew.sh/) i després executa:

{{< homebrew_install >}}

<div class="pt-5"></div>

#### DMG

{{< latest_release "macos" >}}

Els binaris per a macOS no estan signats, així que ignora el missatge d'advertència.

Segueix aquests passos per executar Bitcoin-Safe a macOS:
- Copia'l a la carpeta d'aplicacions
- Intenta obrir-lo; rebràs un missatge d'advertència
- Ves a *Configuració del sistema* --> *Privacitat i seguretat* --> *Obre igualment*
- Ara el pots obrir


<img src="/images/mac/copy-app.png" alt="Copia l'aplicació (macOS)"   />
<img src="/images/mac/warning.png" alt="Avís macOS"   />
<img src="/images/mac/disable.png" alt="Obre Bitcoin-Safe a macOS"   />

<div class="pt-5"></div>

####  Verificar la signatura

Tot el programari està signat amb la meva clau privada. Verifica que la descàrrega és autèntica seguint aquests passos:

Importa la meva [clau pública]({{< gpg_key_link >}}) i verifica la signatura amb:

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  Verificar la signatura

Tot el programari està signat amb la meva clau privada. Verifica que la descàrrega és autèntica seguint aquests passos:

Importa la meva [clau pública]({{< gpg_key_link >}}) i verifica la signatura amb:

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  Verificar la signatura

Tot el programari està signat amb la meva clau privada. Verifica que la descàrrega és autèntica seguint aquests passos:

Importa la meva [clau pública]({{< gpg_key_link >}}) i verifica la signatura amb:

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
