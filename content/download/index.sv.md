---
title: "Ladda ner"
description: "Ladda ner Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}}

<br>

{{< latest_release >}}

✅ **Bitcoin-Safe meddelar dig om en nyare version och verifierar äktheten automatiskt.**

Windows binära filer är signerade, kontrollera [Code signing policy]({{< ref-fallback "code-signing-policy" >}}). Se här [Bitcoin-Safes sekretesspolicy]({{< ref-fallback "code-signing-policy" >}}).

<br>
<br>

### Debian/Ubuntu (APT Repository)

{{< apt_repo_install >}}

### Linux (Flathub)

Som ett alternativ kan Linux-användare installera Bitcoin-Safe från [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Öppna i programhanteraren</a>

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

<br>
<br>

###  Verifiera signaturen

All mjukvara är signerad med min privata nyckel. Kontrollera att nedladdningen är äkta genom att följa dessa steg:

Importera min [offentliga nyckel]({{< gpg_key_link >}}) och verifiera signaturen med:

{{< gpg_verify_tabs >}}




<br>
<br>


<!-- ### Alternative install  via pip  on Mac, Linux, or Windows
PyPi: https://pypi.org/project/bitcoin-safe/
```bash
python -m pip install bitcoin-safe
python -m bitcoin_safe
``` -->

<br>
<br>

### macOS (DMG)

{{< latest_release "macos" >}}

MacOS-binärfilerna är inte signerade, så vänligen ignorera varningsmeddelandet.

Följ stegen för att köra Bitcoin-Safe på macOS:
- Kopiera den till din app-mapp
- Försök att öppna den så får du en varning
- Gå till *Systeminställningar* --> *Sekretess och säkerhet* --> *Öppna ändå*
- Nu kan du öppna den


<img src="/images/mac/copy-app.png" alt="macOS copy-app"   />
<img src="/images/mac/warning.png" alt="macOS warning"   />
<img src="/images/mac/disable.png" alt="macOS open Bitcoin-Safe"   />
