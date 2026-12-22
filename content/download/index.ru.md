---
title: "Скачать"
description: "Скачать Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}} 

{{< latest_release "header" >}}

✅ **Bitcoin-Safe автоматически уведомляет вас о наличии новой версии и проверяет её подлинность.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows

{{< latest_release "windows" >}}

Windows binary files are signed, check the [Code signing policy]({{< ref-fallback "code-signing-policy" >}}). See here the   [Bitcoin-Safe privacy policy]({{< ref-fallback "code-signing-policy" >}}).

<div class="pt-5"></div>

####  Проверка подписи

Всё программное обеспечение подписано моим приватным ключом. Проверьте подлинность загрузки, выполнив следующие шаги:

Импортируйте мой [публичный ключ]({{< gpg_key_link >}}) и проверьте подпись с помощью:

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu (APT-репозиторий)

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux (Flathub)

В качестве альтернативы пользователи Linux могут установить Bitcoin-Safe из [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Открыть в менеджере программ</a>

{{< download_subsection >}}

##### Установка вручную

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  Проверка подписи

Всё программное обеспечение подписано моим приватным ключом. Проверьте подлинность загрузки, выполнив следующие шаги:

Импортируйте мой [публичный ключ]({{< gpg_key_link >}}) и проверьте подпись с помощью:

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS

<div class="pt-5"></div>

#### Homebrew

Сначала установите [Homebrew](https://brew.sh/), затем выполните:

{{< homebrew_install >}}

<div class="pt-5"></div>

#### DMG

{{< latest_release "macos" >}}

The  MacOS binaries are not signed, so please disregard the warning message.

Следуйте этим шагам, чтобы запустить Bitcoin-Safe на macOS:
- Скопируйте его в папку *Приложения*
- При попытке открыть его появится предупреждение
- Перейдите в *Системные настройки* --> *Конфиденциальность и безопасность* --> *Открыть в любом случае*
- Теперь вы можете открыть его


<img src="/images/mac/copy-app.png" alt="Копирование приложения (macOS)"   />
<img src="/images/mac/warning.png" alt="Предупреждение (macOS)"   />
<img src="/images/mac/disable.png" alt="Открытие Bitcoin-Safe (macOS)"   />

<div class="pt-5"></div>

####  Проверка подписи

Всё программное обеспечение подписано моим приватным ключом. Проверьте подлинность загрузки, выполнив следующие шаги:

Импортируйте мой [публичный ключ]({{< gpg_key_link >}}) и проверьте подпись с помощью:

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  Проверка подписи

Всё программное обеспечение подписано моим приватным ключом. Проверьте подлинность загрузки, выполнив следующие шаги:

Импортируйте мой [публичный ключ]({{< gpg_key_link >}}) и проверьте подпись с помощью:

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  Проверка подписи

Всё программное обеспечение подписано моим приватным ключом. Проверьте подлинность загрузки, выполнив следующие шаги:

Импортируйте мой [публичный ключ]({{< gpg_key_link >}}) и проверьте подпись с помощью:

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
