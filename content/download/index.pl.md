---
title: "Pobierz"
description: "Pobierz Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}} 

<br>

{{< latest_release >}}

✅ **Bitcoin-Safe automatycznie powiadamia o nowszej wersji i weryfikuje autentyczność.**

Pliki binarne dla Windows są podpisane — sprawdź [Zasady podpisywania kodu]({{< ref-fallback "code-signing-policy" >}}). Zobacz także [Politykę prywatności Bitcoin-Safe]({{< ref-fallback "code-signing-policy" >}}).

<br>
<br>

### Debian/Ubuntu (repozytorium APT)

{{< apt_repo_install >}}

### Linux (Flathub)

Alternatywnie użytkownicy systemu Linux mogą zainstalować Bitcoin-Safe z serwisu [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Otwórz w menedżerze oprogramowania</a>

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

<br>
<br>

###  Weryfikacja podpisu

Wszystkie programy są podpisane moim kluczem prywatnym. Aby zweryfikować autentyczność pobrania, wykonaj następujące kroki:

Zaimportuj mój [klucz publiczny]({{< gpg_key_link >}}) i zweryfikuj podpis za pomocą:

{{< gpg_verify_tabs >}}



<br> 
<br>


<!-- ### Alternative install  via pip  on Mac, Linux, or Windows 
PyPi: https://pypi.org/project/bitcoin-safe/
python -m pip install bitcoin-safe
python -m bitcoin_safe
-->

<br>
<br>

### macOS (DMG)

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
