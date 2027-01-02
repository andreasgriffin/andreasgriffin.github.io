---
title: "Pobierz"
description: "Pobierz Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

# {{< page-title >}} {.h3}

{{< latest_release "header" >}}

✅ **Bitcoin-Safe automatycznie powiadamia o nowszej wersji i weryfikuje autentyczność.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows {.download-os-heading}

{{< latest_release "windows" >}}

Darmowe podpisywanie kodu zapewnia [SignPath.io](https://about.signpath.io/), certyfikat wydany przez [SignPath Foundation](https://signpath.org/)

<div class="pt-5"></div>

#### WinGet

Zainstaluj Bitcoin-Safe za pomocą WinGet, uruchamiając to polecenie w PowerShell lub Windows Terminal:

```powershell
winget install -e --id "org.bitcoin_safe.BitcoinSafe"
```

Wymaga systemu Windows 10 lub 11 oraz Instalatora aplikacji Microsoft (WinGet).

<div class="pt-5"></div>

####  Weryfikacja podpisu

Wszystkie programy są podpisane moim kluczem prywatnym. Aby zweryfikować autentyczność pobrania, wykonaj następujące kroki:

Zaimportuj mój [klucz publiczny]({{< gpg_key_link >}}) i zweryfikuj podpis za pomocą:

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux {.download-os-heading}

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu (repozytorium APT)

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux (Flathub)

Alternatywnie użytkownicy systemu Linux mogą zainstalować Bitcoin-Safe z serwisu [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Otwórz w menedżerze oprogramowania</a>

{{< download_subsection >}}

##### Instalacja ręczna

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  Weryfikacja podpisu

Wszystkie programy są podpisane moim kluczem prywatnym. Aby zweryfikować autentyczność pobrania, wykonaj następujące kroki:

Zaimportuj mój [klucz publiczny]({{< gpg_key_link >}}) i zweryfikuj podpis za pomocą:

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS {.download-os-heading}

<div class="pt-5"></div>

#### Homebrew

Najpierw zainstaluj [Homebrew](https://brew.sh/), a następnie uruchom:

{{< homebrew_install >}}

<div class="pt-5"></div>

#### DMG

{{< latest_release "macos" >}}

Binarne pliki dla macOS nie są podpisane, więc zignoruj komunikat ostrzegawczy.

Postępuj zgodnie z poniższymi krokami, aby uruchomić Bitcoin-Safe na macOS:
- Skopiuj go do folderu Aplikacje
- Spróbuj go otworzyć — pojawi się ostrzeżenie
- Przejdź do *Ustawienia systemowe* --> *Prywatność i bezpieczeństwo* --> *Otwórz mimo to*
- Teraz możesz go otworzyć


<img src="/images/mac/copy-app.png" alt="macOS: kopiowanie aplikacji"   />
<img src="/images/mac/warning.png" alt="macOS: ostrzeżenie"   />
<img src="/images/mac/disable.png" alt="macOS: otwarcie Bitcoin-Safe"   />

<div class="pt-5"></div>

####  Weryfikacja podpisu

Wszystkie programy są podpisane moim kluczem prywatnym. Aby zweryfikować autentyczność pobrania, wykonaj następujące kroki:

Zaimportuj mój [klucz publiczny]({{< gpg_key_link >}}) i zweryfikuj podpis za pomocą:

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  Weryfikacja podpisu

Wszystkie programy są podpisane moim kluczem prywatnym. Aby zweryfikować autentyczność pobrania, wykonaj następujące kroki:

Zaimportuj mój [klucz publiczny]({{< gpg_key_link >}}) i zweryfikuj podpis za pomocą:

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  Weryfikacja podpisu

Wszystkie programy są podpisane moim kluczem prywatnym. Aby zweryfikować autentyczność pobrania, wykonaj następujące kroki:

Zaimportuj mój [klucz publiczny]({{< gpg_key_link >}}) i zweryfikuj podpis za pomocą:

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
