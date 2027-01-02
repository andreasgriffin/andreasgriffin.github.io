---
title: "ダウンロード"
description: "Bitcoin-Safe をダウンロード"
draft: false
menu:
  footer:
    weight: 10
---

# {{< page-title >}} {.h3}

{{< latest_release "header" >}}

✅ **Bitcoin-Safe は新しいバージョンがあると通知し、正当性を自動で検証します。**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows {.download-os-heading}

{{< latest_release "windows" >}}

無料のコード署名は [SignPath.io](https://about.signpath.io/) により提供され、証明書は [SignPath Foundation](https://signpath.org/) によって発行されます。

<div class="pt-5"></div>

#### WinGet

PowerShell または Windows Terminal で次のコマンドを実行し、WinGet で Bitcoin-Safe をインストールします：

```powershell
winget install -e --id "org.bitcoin_safe.BitcoinSafe"
```

Windows 10 または 11 と Microsoft のアプリ インストーラー（WinGet）が必要です。

<div class="pt-5"></div>

####  署名の検証

すべてのソフトウェアは私の秘密鍵で署名されています。ダウンロードが正当なものであることを次の手順で確認してください:

私の [公開鍵]({{< gpg_key_link >}}) をインポートし、以下で署名を検証してください：

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux {.download-os-heading}

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu（APT リポジトリ）

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux（Flathub）

別の方法として、Linux ユーザーは [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe) から Bitcoin-Safe をインストールできます。

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">ソフトウェアマネージャーで開く</a>

{{< download_subsection >}}

##### 手動インストール

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  署名の検証

すべてのソフトウェアは私の秘密鍵で署名されています。ダウンロードが正当なものであることを次の手順で確認してください:

私の [公開鍵]({{< gpg_key_link >}}) をインポートし、以下で署名を検証してください：

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS {.download-os-heading}

<div class="pt-5"></div>

#### Homebrew

まず [Homebrew](https://brew.sh/) をインストールし、次に以下を実行してください。

{{< homebrew_install >}}

<div class="pt-5"></div>

#### DMG

{{< latest_release "macos" >}}

macOS のバイナリは署名されていないため、警告メッセージは無視してください。

macOS で Bitcoin-Safe を実行するには、次の手順に従ってください:
- アプリケーションフォルダにコピーします
- 開こうとすると警告が表示されます
- *システム設定* --> *プライバシーとセキュリティ* --> *とにかく開く* に移動します
- これで開けるようになります


<img src="/images/mac/copy-app.png" alt="macOS アプリをコピー"   />
<img src="/images/mac/warning.png" alt="macOS 警告"   />
<img src="/images/mac/disable.png" alt="macOS で Bitcoin-Safe を開く"   />

<div class="pt-5"></div>

####  署名の検証

すべてのソフトウェアは私の秘密鍵で署名されています。ダウンロードが正当なものであることを次の手順で確認してください:

私の [公開鍵]({{< gpg_key_link >}}) をインポートし、以下で署名を検証してください：

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  署名の検証

すべてのソフトウェアは私の秘密鍵で署名されています。ダウンロードが正当なものであることを次の手順で確認してください:

私の [公開鍵]({{< gpg_key_link >}}) をインポートし、以下で署名を検証してください：

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  署名の検証

すべてのソフトウェアは私の秘密鍵で署名されています。ダウンロードが正当なものであることを次の手順で確認してください:

私の [公開鍵]({{< gpg_key_link >}}) をインポートし、以下で署名を検証してください：

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
