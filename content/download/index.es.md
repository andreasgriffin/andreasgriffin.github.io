---
title: "Descargar"
description: "Descargar Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

# {{< page-title >}} {.h3}

{{< latest_release "header" >}}

✅ **Bitcoin-Safe le notifica cuando hay una versión más reciente y verifica automáticamente la autenticidad.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows {.download-os-heading}

{{< latest_release "windows" >}}

Firma de código gratuita proporcionada por [SignPath.io](https://about.signpath.io/), certificado por [SignPath Foundation](https://signpath.org/)

<div class="pt-5"></div>

#### WinGet

Instala Bitcoin-Safe con WinGet ejecutando este comando en PowerShell o Windows Terminal:

```powershell
winget install -e --id "org.bitcoin_safe.BitcoinSafe"
```

Requiere Windows 10 u 11 con el Instalador de aplicaciones de Microsoft (WinGet).

<div class="pt-5"></div>

####  Verificar la firma

Todo el software está firmado con mi clave privada. Verifique que la descarga es auténtica siguiendo estos pasos:

Importe mi [clave pública]({{< gpg_key_link >}}) y verifique la firma con:

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux {.download-os-heading}

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu (repositorio APT)

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux (Flathub)

Como alternativa, los usuarios de Linux pueden instalar Bitcoin-Safe desde [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Abrir en el gestor de software</a>

{{< download_subsection >}}

##### Instalación manual

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  Verificar la firma

Todo el software está firmado con mi clave privada. Verifique que la descarga es auténtica siguiendo estos pasos:

Importe mi [clave pública]({{< gpg_key_link >}}) y verifique la firma con:

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS {.download-os-heading}

<div class="pt-5"></div>

#### Homebrew

Instala primero [Homebrew](https://brew.sh/) y luego ejecuta:

{{< homebrew_install >}}

<div class="pt-5"></div>

#### DMG

{{< latest_release "macos" >}}

Los binarios de macOS no están firmados, por lo que puede ignorar el mensaje de advertencia.

Por favor, siga los pasos para ejecutar Bitcoin-Safe en macOS:
- Copie la aplicación en la carpeta de aplicaciones
- Al intentar abrirla recibirá una advertencia
- Vaya a *Ajustes del Sistema* --> *Privacidad y Seguridad* --> *Abrir de todos modos*
- Ahora podrá abrirla


<img src="/images/mac/copy-app.png" alt="macOS copiar la aplicación"   />
<img src="/images/mac/warning.png" alt="macOS advertencia"   />
<img src="/images/mac/disable.png" alt="macOS abrir Bitcoin-Safe"   />

<div class="pt-5"></div>

####  Verificar la firma

Todo el software está firmado con mi clave privada. Verifique que la descarga es auténtica siguiendo estos pasos:

Importe mi [clave pública]({{< gpg_key_link >}}) y verifique la firma con:

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  Verificar la firma

Todo el software está firmado con mi clave privada. Verifique que la descarga es auténtica siguiendo estos pasos:

Importe mi [clave pública]({{< gpg_key_link >}}) y verifique la firma con:

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  Verificar la firma

Todo el software está firmado con mi clave privada. Verifique que la descarga es auténtica siguiendo estos pasos:

Importe mi [clave pública]({{< gpg_key_link >}}) y verifique la firma con:

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
