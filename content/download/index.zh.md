---
title: "下载"
description: "下载 Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

# {{< page-title >}} {.h3}

{{< latest_release "header" >}}

✅ **Bitcoin-Safe 会自动通知您有新版本并验证其真实性。**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows {.download-os-heading}

{{< latest_release "windows" >}}

免费代码签名由 [SignPath.io](https://about.signpath.io/) 提供，证书由 [SignPath Foundation](https://signpath.org/) 颁发。

<div class="pt-5"></div>

#### WinGet

在 PowerShell 或 Windows Terminal 中运行以下命令，通过 WinGet 安装 Bitcoin-Safe：

```powershell
winget install -e --id "org.bitcoin_safe.BitcoinSafe"
```

需要 Windows 10 或 11 以及 Microsoft 应用安装程序（WinGet）。

<div class="pt-5"></div>

####  验证签名

所有软件均使用我的私钥进行签名。请按照以下步骤验证下载是否为正版：

导入我的 [公钥]({{< gpg_key_link >}}) 并使用以下命令验证签名：

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux {.download-os-heading}

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu（APT 软件源）

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux（Flathub）

作为另一种选择，Linux 用户可以从 [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe) 安装 Bitcoin-Safe。

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">在软件管理器中打开</a>

{{< download_subsection >}}

##### 手动安装

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  验证签名

所有软件均使用我的私钥进行签名。请按照以下步骤验证下载是否为正版：

导入我的 [公钥]({{< gpg_key_link >}}) 并使用以下命令验证签名：

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS {.download-os-heading}

<div class="pt-5"></div>

#### Homebrew

请先安装 [Homebrew](https://brew.sh/)，然后运行：

{{< homebrew_install >}}

<div class="pt-5"></div>

#### DMG

{{< latest_release "macos" >}}

MacOS 的二进制文件未签名，因此请忽略警告信息。

请按照以下步骤在 macOS 上运行 Bitcoin-Safe：
- 将其复制到您的应用程序文件夹
- 尝试打开它时会出现警告
- 进入 *系统设置* --> *隐私与安全性* --> *仍要打开*
- 现在您可以打开它


<img src="/images/mac/copy-app.png" alt="macOS 复制应用"   />
<img src="/images/mac/warning.png" alt="macOS 警告"   />
<img src="/images/mac/disable.png" alt="macOS 打开 Bitcoin-Safe"   />

<div class="pt-5"></div>

####  验证签名

所有软件均使用我的私钥进行签名。请按照以下步骤验证下载是否为正版：

导入我的 [公钥]({{< gpg_key_link >}}) 并使用以下命令验证签名：

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  验证签名

所有软件均使用我的私钥进行签名。请按照以下步骤验证下载是否为正版：

导入我的 [公钥]({{< gpg_key_link >}}) 并使用以下命令验证签名：

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  验证签名

所有软件均使用我的私钥进行签名。请按照以下步骤验证下载是否为正版：

导入我的 [公钥]({{< gpg_key_link >}}) 并使用以下命令验证签名：

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
