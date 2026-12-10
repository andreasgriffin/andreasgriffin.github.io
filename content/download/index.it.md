---
title: "Scarica"
description: "Scarica Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}} 

<br>

{{< latest_release >}}

✅ **Bitcoin-Safe ti notifica quando è disponibile una versione più recente e ne verifica automaticamente l'autenticità.**


I file binari per Windows sono firmati; controlla la [Politica di firma del codice]({{< ref-fallback "code-signing-policy" >}}). Vedi qui anche la [informativa sulla privacy di Bitcoin-Safe]({{< ref-fallback "code-signing-policy" >}}). I binari per macOS non sono firmati, quindi ignora il messaggio di avviso.

<br>
<br>

### Opzioni di installazione

- [Windows (WinGet)](#windows)
- [Debian/Ubuntu (repository APT)](#debianubuntu-repository-apt)
- [Linux (Flathub)](#linux-flathub)
- [macOS](#macos)

### Windows

Installa Bitcoin-Safe con WinGet eseguendo questo comando in PowerShell o Windows Terminal:

```powershell
winget install --id org.bitcoin_safe.BitcoinSafe --exact
```

Richiede Windows 10 o 11 con il Programma di installazione app di Microsoft (WinGet).

<br>
<br>

### Debian/Ubuntu (repository APT)

{{< apt_repo_install >}}

### Linux (Flathub)

In alternativa, gli utenti Linux possono installare Bitcoin-Safe da [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<br>
<br>

###  macOS

Segui questi passaggi per eseguire Bitcoin-Safe su macOS:
- Copia l'app nella cartella Applicazioni
- Prova ad aprirla: riceverai un avviso
- Vai in *Impostazioni di Sistema* --> *Privacy e Sicurezza* --> *Apri comunque*
- Ora puoi aprirla


<img src="/images/mac/copy-app.png" alt="macOS copia dell'app"   />
<img src="/images/mac/warning.png" alt="avviso macOS"   />
<img src="/images/mac/disable.png" alt="apri Bitcoin-Safe su macOS"   />



<br>
<br>

###  Verifica della firma

Tutto il software è firmato con la mia chiave privata. Verifica che il download sia autentico seguendo questi passaggi:

Importa la mia [chiave pubblica]({{< gpg_key_link >}}) e verifica la firma con:

{{< gpg_verify_tabs >}}



<br> 
<br>


<!-- ### Alternative install  via pip  on Mac, Linux, or Windows 
PyPi: https://pypi.org/project/bitcoin-safe/
python -m pip install bitcoin-safe
python -m bitcoin_safe
-->
