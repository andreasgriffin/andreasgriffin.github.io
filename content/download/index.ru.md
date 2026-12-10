---
title: "Скачать"
description: "Скачать Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}} 

<br>

{{< latest_release >}}

✅ **Bitcoin-Safe автоматически уведомляет вас о наличии новой версии и проверяет её подлинность.**


Windows binary files are signed, check the [Code signing policy]({{< ref-fallback "code-signing-policy" >}}). See here the   [Bitcoin-Safe privacy policy]({{< ref-fallback "code-signing-policy" >}}).  The  MacOS binaries are not signed, so please disregard the warning message.

<br>
<br>

### Варианты установки

- [Windows (WinGet)](#windows)
- [Debian/Ubuntu (APT-репозиторий)](#debianubuntu-apt-репозиторий)
- [Linux (Flathub)](#linux-flathub)
- [macOS](#macos)

### Windows

Установите Bitcoin-Safe с помощью WinGet, выполнив эту команду в PowerShell или Windows Terminal:

```powershell
winget install --id org.bitcoin_safe.BitcoinSafe --exact
```

Требуется Windows 10 или 11 и установщик приложений Microsoft (WinGet).

<br>
<br>

### Debian/Ubuntu (APT-репозиторий)

{{< apt_repo_install >}}

### Linux (Flathub)

В качестве альтернативы пользователи Linux могут установить Bitcoin-Safe из [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<br>
<br>

###  macOS

Следуйте этим шагам, чтобы запустить Bitcoin-Safe на macOS:
- Скопируйте его в папку *Приложения*
- При попытке открыть его появится предупреждение
- Перейдите в *Системные настройки* --> *Конфиденциальность и безопасность* --> *Открыть в любом случае*
- Теперь вы можете открыть его


<img src="/images/mac/copy-app.png" alt="Копирование приложения (macOS)"   />
<img src="/images/mac/warning.png" alt="Предупреждение (macOS)"   />
<img src="/images/mac/disable.png" alt="Открытие Bitcoin-Safe (macOS)"   />



<br>
<br>

###  Проверка подписи

Всё программное обеспечение подписано моим приватным ключом. Проверьте подлинность загрузки, выполнив следующие шаги:

Импортируйте мой [публичный ключ]({{< gpg_key_link >}}) и проверьте подпись с помощью:

{{< gpg_verify_tabs >}}



<br> 
<br>


<!-- ### Alternative install  via pip  on Mac, Linux, or Windows 
PyPi: https://pypi.org/project/bitcoin-safe/
python -m pip install bitcoin-safe
python -m bitcoin_safe
-->
