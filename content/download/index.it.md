---
title: "Scarica"
description: "Scarica Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

# {{< page-title >}} {.h3}

{{< latest_release "header" >}}

✅ **Bitcoin-Safe ti notifica quando è disponibile una versione più recente e ne verifica automaticamente l'autenticità.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows {.download-os-heading}

{{< latest_release "windows" >}}

La firma del codice gratuita è fornita da [SignPath.io](https://about.signpath.io/), certificato da [SignPath Foundation](https://signpath.org/)

<div class="pt-5"></div>

#### WinGet

Installa Bitcoin-Safe con WinGet eseguendo questo comando in PowerShell o Windows Terminal:

```powershell
winget install -e --id "org.bitcoin_safe.BitcoinSafe"
```

Richiede Windows 10 o 11 con il Programma di installazione app di Microsoft (WinGet).

<div class="pt-5"></div>

####  Verifica della firma

Tutto il software è firmato con la mia chiave privata. Verifica che il download sia autentico seguendo questi passaggi:

Importa la mia [chiave pubblica]({{< gpg_key_link >}}) e verifica la firma con:

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux {.download-os-heading}

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu (repository APT)

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux (Flathub)

In alternativa, gli utenti Linux possono installare Bitcoin-Safe da [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Apri nel gestore software</a>

{{< download_subsection >}}

##### Installazione manuale

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  Verifica della firma

Tutto il software è firmato con la mia chiave privata. Verifica che il download sia autentico seguendo questi passaggi:

Importa la mia [chiave pubblica]({{< gpg_key_link >}}) e verifica la firma con:

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS {.download-os-heading}

<div class="pt-5"></div>

#### Homebrew

Installa prima [Homebrew](https://brew.sh/), poi esegui:

{{< homebrew_install >}}

<div class="pt-5"></div>

#### DMG

{{< latest_release "macos" >}}

I binari per macOS non sono firmati, quindi ignora il messaggio di avviso.

Segui questi passaggi per eseguire Bitcoin-Safe su macOS:
- Copia l'app nella cartella Applicazioni
- Prova ad aprirla: riceverai un avviso
- Vai in *Impostazioni di Sistema* --> *Privacy e Sicurezza* --> *Apri comunque*
- Ora puoi aprirla


<img src="/images/mac/copy-app.png" alt="macOS copia dell'app"   />
<img src="/images/mac/warning.png" alt="avviso macOS"   />
<img src="/images/mac/disable.png" alt="apri Bitcoin-Safe su macOS"   />

<div class="pt-5"></div>

####  Verifica della firma

Tutto il software è firmato con la mia chiave privata. Verifica che il download sia autentico seguendo questi passaggi:

Importa la mia [chiave pubblica]({{< gpg_key_link >}}) e verifica la firma con:

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  Verifica della firma

Tutto il software è firmato con la mia chiave privata. Verifica che il download sia autentico seguendo questi passaggi:

Importa la mia [chiave pubblica]({{< gpg_key_link >}}) e verifica la firma con:

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  Verifica della firma

Tutto il software è firmato con la mia chiave privata. Verifica che il download sia autentico seguendo questi passaggi:

Importa la mia [chiave pubblica]({{< gpg_key_link >}}) e verifica la firma con:

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
