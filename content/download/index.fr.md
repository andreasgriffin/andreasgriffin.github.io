---
title: "Télécharger"
description: "Télécharger Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

# {{< page-title >}} {.h3}

{{< latest_release "header" >}}

✅ **Bitcoin-Safe vous informe automatiquement d'une nouvelle version et vérifie l'authenticité.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows {.download-os-heading}

{{< latest_release "windows" >}}

La signature de code gratuite est fournie par [SignPath.io](https://about.signpath.io/), certificat par [SignPath Foundation](https://signpath.org/)

<div class="pt-5"></div>

#### WinGet

Installez Bitcoin-Safe avec WinGet en exécutant cette commande dans PowerShell ou Windows Terminal :

```powershell
winget install -e --id "org.bitcoin_safe.BitcoinSafe"
```

Nécessite Windows 10 ou 11 avec le Programme d’installation d’applications Microsoft (WinGet).

<div class="pt-5"></div>

####  Vérifier la signature

Tous les logiciels sont signés avec ma clé privée. Vérifiez que le téléchargement est authentique en suivant ces étapes :

Importez ma [clé publique]({{< gpg_key_link >}}) et vérifiez la signature avec :

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux {.download-os-heading}

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu (dépôt APT)

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux (Flathub)

Comme alternative, les utilisateurs de Linux peuvent installer Bitcoin-Safe depuis [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Ouvrir dans le gestionnaire de logiciels</a>

{{< download_subsection >}}

##### Installation manuelle

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  Vérifier la signature

Tous les logiciels sont signés avec ma clé privée. Vérifiez que le téléchargement est authentique en suivant ces étapes :

Importez ma [clé publique]({{< gpg_key_link >}}) et vérifiez la signature avec :

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS {.download-os-heading}

<div class="pt-5"></div>

#### Homebrew

Installez d’abord [Homebrew](https://brew.sh/), puis exécutez :

{{< homebrew_install >}}

<div class="pt-5"></div>

#### DMG

{{< latest_release "macos" >}}

Les binaires macOS ne sont pas signés, veuillez donc ignorer le message d'avertissement.

Veuillez suivre les étapes pour exécuter Bitcoin-Safe sur macOS :
- Copiez-le dans votre dossier Applications
- Essayez de l'ouvrir — vous recevrez un avertissement
- Allez dans les *Réglages Système* --> *Confidentialité & Sécurité* --> *Ouvrir quand même*
- Vous pouvez maintenant l'ouvrir


<img src="/images/mac/copy-app.png" alt="macOS copy-app"   />
<img src="/images/mac/warning.png" alt="macOS warning"   />
<img src="/images/mac/disable.png" alt="macOS open Bitcoin-Safe"   />

<div class="pt-5"></div>

####  Vérifier la signature

Tous les logiciels sont signés avec ma clé privée. Vérifiez que le téléchargement est authentique en suivant ces étapes :

Importez ma [clé publique]({{< gpg_key_link >}}) et vérifiez la signature avec :

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  Vérifier la signature

Tous les logiciels sont signés avec ma clé privée. Vérifiez que le téléchargement est authentique en suivant ces étapes :

Importez ma [clé publique]({{< gpg_key_link >}}) et vérifiez la signature avec :

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  Vérifier la signature

Tous les logiciels sont signés avec ma clé privée. Vérifiez que le téléchargement est authentique en suivant ces étapes :

Importez ma [clé publique]({{< gpg_key_link >}}) et vérifiez la signature avec :

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
