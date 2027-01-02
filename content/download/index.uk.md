---
title: "Завантажити"
description: "Завантаження Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

# {{< page-title >}} {.h3}

{{< latest_release "header" >}}

✅ **Bitcoin-Safe сповіщає про новішу версію та автоматично перевіряє справжність.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows {.download-os-heading}

{{< latest_release "windows" >}}

Безкоштовний підпис коду надається [SignPath.io](https://about.signpath.io/), сертифікат від [SignPath Foundation](https://signpath.org/)

<div class="pt-5"></div>

#### WinGet

Установіть Bitcoin-Safe за допомогою WinGet, виконавши цю команду в PowerShell або Windows Terminal:

```powershell
winget install -e --id "org.bitcoin_safe.BitcoinSafe"
```

Потрібна Windows 10 або 11 та інсталятор програм Microsoft (WinGet).

<div class="pt-5"></div>

####  Перевірка підпису

Усе програмне забезпечення підписане моїм приватним ключем. Перевірте справжність завантаження за такими кроками:

Імпортуйте мій [публічний ключ]({{< gpg_key_link >}}) та перевірте підпис командою:

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux {.download-os-heading}

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu (APT-репозиторій)

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux (Flathub)

Як альтернативу, користувачі Linux можуть установити Bitcoin-Safe із [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Відкрити в менеджері програм</a>

{{< download_subsection >}}

##### Встановлення вручну

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  Перевірка підпису

Усе програмне забезпечення підписане моїм приватним ключем. Перевірте справжність завантаження за такими кроками:

Імпортуйте мій [публічний ключ]({{< gpg_key_link >}}) та перевірте підпис командою:

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS {.download-os-heading}

<div class="pt-5"></div>

#### Homebrew

Спочатку встановіть [Homebrew](https://brew.sh/), а потім виконайте:

{{< homebrew_install >}}

<div class="pt-5"></div>

#### DMG

{{< latest_release "macos" >}}

Бінарні файли для macOS не підписані, тому попередження можна ігнорувати.

Будь ласка, виконайте ці кроки, щоб запустити Bitcoin-Safe на macOS:
- Скопіюйте його в папку програм (Applications)
- Спробуйте відкрити — з’явиться попередження
- Перейдіть у *System Settings* --> *Privacy & Security* --> *Open Anyway*
- Тепер можна відкривати


<img src="/images/mac/copy-app.png" alt="macOS copy-app"   />
<img src="/images/mac/warning.png" alt="macOS warning"   />
<img src="/images/mac/disable.png" alt="macOS open Bitcoin-Safe"   />

<div class="pt-5"></div>

####  Перевірка підпису

Усе програмне забезпечення підписане моїм приватним ключем. Перевірте справжність завантаження за такими кроками:

Імпортуйте мій [публічний ключ]({{< gpg_key_link >}}) та перевірте підпис командою:

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  Перевірка підпису

Усе програмне забезпечення підписане моїм приватним ключем. Перевірте справжність завантаження за такими кроками:

Імпортуйте мій [публічний ключ]({{< gpg_key_link >}}) та перевірте підпис командою:

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  Перевірка підпису

Усе програмне забезпечення підписане моїм приватним ключем. Перевірте справжність завантаження за такими кроками:

Імпортуйте мій [публічний ключ]({{< gpg_key_link >}}) та перевірте підпис командою:

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
