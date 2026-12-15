---
title: "Baixar"
description: "Baixar Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}}

<br>

{{< latest_release >}}

✅ **Bitcoin-Safe notifica você sobre uma versão mais recente e verifica a autenticidade automaticamente.**

Os arquivos binários do Windows estão assinados, verifique a [Política de assinatura de código]({{< ref-fallback "code-signing-policy" >}}). Veja aqui o [Bitcoin-Safe política de privacidade]({{< ref-fallback "code-signing-policy" >}}).

<br>
<br>

### Debian/Ubuntu (repositório APT)

{{< apt_repo_install >}}

### Linux (Flathub)

Como alternativa, os usuários do Linux podem instalar Bitcoin-Safe de [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">Abrir no gerenciador de aplicativos</a>

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

<br>
<br>

###  Verifique a assinatura

Todo o software é assinado com minha chave privada. Verifique se o download é autêntico seguindo estas etapas:

Importe minha [chave pública]({{< gpg_key_link >}}) e verifique a assinatura com:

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

Os binários do MacOS não estão assinados, portanto desconsidere a mensagem de aviso.

Por favor, siga os passos para executar Bitcoin-Safe no macOS:
- Copie-o para a pasta do seu aplicativo
- Tente abri-lo você receberá um aviso
- Vá para *Configurações do sistema* --> *Privacidade e segurança* --> *Abrir mesmo assim*
- Agora você pode abri-lo


<img src="/images/mac/copy-app.png" alt="macOS copy-app"   />
<img src="/images/mac/warning.png" alt="macOS warning"   />
<img src="/images/mac/disable.png" alt="macOS open Bitcoin-Safe"   />
