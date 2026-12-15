---
title: "Descargar"
description: "Descargar Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}} 

<br>

{{< latest_release "header" >}}

✅ **Bitcoin-Safe le notifica cuando hay una versión más reciente y verifica automáticamente la autenticidad.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows

{{< latest_release "windows" >}}

Los binarios de Windows están firmados; consulte la [política de firma de código]({{< ref-fallback "code-signing-policy" >}}). Vea aquí la [política de privacidad de Bitcoin-Safe]({{< ref-fallback "code-signing-policy" >}}).

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux

{{< latest_release "linux" >}}

### Debian/Ubuntu (repositorio APT)

{{< apt_repo_install >}}

### Linux (Flathub)

Como alternativa, los usuarios de Linux pueden instalar Bitcoin-Safe desde [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Abrir en el gestor de software</a>

#### Instalación manual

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

Los binarios de macOS no están firmados, por lo que puede ignorar el mensaje de advertencia.

Por favor, siga los pasos para ejecutar Bitcoin-Safe en macOS:
- Copie la aplicación en la carpeta de aplicaciones
- Al intentar abrirla recibirá una advertencia
- Vaya a *Ajustes del Sistema* --> *Privacidad y Seguridad* --> *Abrir de todos modos*
- Ahora podrá abrirla


<img src="/images/mac/copy-app.png" alt="macOS copiar la aplicación"   />
<img src="/images/mac/warning.png" alt="macOS advertencia"   />
<img src="/images/mac/disable.png" alt="macOS abrir Bitcoin-Safe"   />

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}

###  Verificar la firma

Todo el software está firmado con mi clave privada. Verifique que la descarga es auténtica siguiendo estos pasos:

Importe mi [clave pública]({{< gpg_key_link >}}) y verifique la firma con:

{{< gpg_verify_tabs >}}
