---
title: "ダウンロード"
description: "Bitcoin-Safe をダウンロード"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}} 

<br>

{{< latest_release >}}

✅ **Bitcoin-Safe は新しいバージョンがあると通知し、正当性を自動で検証します。**


Windows のバイナリは署名されています。[コード署名ポリシー]({{< ref-fallback "code-signing-policy" >}}) を確認してください。こちらも [Bitcoin-Safe プライバシーポリシー]({{< ref-fallback "code-signing-policy" >}}) をご覧ください。macOS のバイナリは署名されていないため、警告メッセージは無視してください。

<br>
<br>

### インストール方法

- [Windows (WinGet)](#windows)
- [Debian/Ubuntu（APT リポジトリ）](#debianubuntuapt-リポジトリ)
- [Linux（Flathub）](#linuxflathub)
- [macOS](#macos)

### Windows

PowerShell または Windows Terminal で次のコマンドを実行し、WinGet で Bitcoin-Safe をインストールします：

```powershell
winget install --id org.bitcoin_safe.BitcoinSafe --exact
```

Windows 10 または 11 と Microsoft のアプリ インストーラー（WinGet）が必要です。

<br>
<br>

### Debian/Ubuntu（APT リポジトリ）

{{< apt_repo_install >}}

### Linux（Flathub）

別の方法として、Linux ユーザーは [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe) から Bitcoin-Safe をインストールできます。

<br>
<br>

###  macOS

macOS で Bitcoin-Safe を実行するには、次の手順に従ってください:
- アプリケーションフォルダにコピーします
- 開こうとすると警告が表示されます
- *システム設定* --> *プライバシーとセキュリティ* --> *とにかく開く* に移動します
- これで開けるようになります


<img src="/images/mac/copy-app.png" alt="macOS アプリをコピー"   />
<img src="/images/mac/warning.png" alt="macOS 警告"   />
<img src="/images/mac/disable.png" alt="macOS で Bitcoin-Safe を開く"   />



<br>
<br>

###  署名の検証

すべてのソフトウェアは私の秘密鍵で署名されています。ダウンロードが正当なものであることを次の手順で確認してください:

私の [公開鍵]({{< gpg_key_link >}}) をインポートし、以下で署名を検証してください：

{{< gpg_verify_tabs >}}



<br> 
<br>


<!-- ### Alternative install  via pip  on Mac, Linux, or Windows 
PyPi: https://pypi.org/project/bitcoin-safe/
python -m pip install bitcoin-safe
python -m bitcoin_safe
-->
