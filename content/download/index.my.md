---
title: "ဒေါင်းလုဒ်"
description: "Bitcoin-Safe ကို ဒေါင်းလုဒ်"
draft: false
menu:
  footer:
    weight: 10
---

# {{< page-title >}} {.h3}

{{< latest_release "header" >}}

✅ **Bitcoin-Safe သည် ဗားရှင်းအသစ်ရှိပါက အလိုအလျောက် သတိပေးပြီး မူရင်းဖြစ်ကြောင်း အတည်ပြုပါသည်။**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows {.download-os-heading}

{{< latest_release "windows" >}}

အခမဲ့ ကုဒ်လက်မှတ် ဝန်ဆောင်မှုကို [SignPath.io](https://about.signpath.io/) မှ ပေးပြီး၊ လက်မှတ်ကို [SignPath Foundation](https://signpath.org/) မှ ထောက်ပံ့သည်။

<div class="pt-5"></div>

#### WinGet

WinGet ဖြင့် Bitcoin-Safe ကို ထည့်သွင်းရန် PowerShell သို့မဟုတ် Windows Terminal တွင် ဤအမိန့်ကို အသုံးပြုပါ။

```powershell
winget install -e --id "org.bitcoin_safe.BitcoinSafe"
```

Windows 10 သို့မဟုတ် 11 နှင့် Microsoft App Installer (WinGet) လိုအပ်ပါသည်။

<div class="pt-5"></div>

####  Verify signature

All software is signed with my private key. Verify the download is authentic by following these steps:

ကျွန်တော်၏ [public key]({{< gpg_key_link >}}) ကို import ပြုလုပ်ပြီး အောက်ပါနည်းဖြင့် လက်မှတ်ကို အတည်ပြုပါ။

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux {.download-os-heading}

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu (APT ရီပိုစစ်တရီ)

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux (Flathub)

အခြားနည်းလမ်းတစ်ခုအနေဖြင့် Linux အသုံးပြုသူများသည် [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe) မှ Bitcoin-Safe ကို ထည့်သွင်းနိုင်သည်။

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">ဆော့ဖ်ဝဲမန်နေဂျာတွင် ဖွင့်ပါ</a>

{{< download_subsection >}}

##### ကိုယ်တိုင်ထည့်သွင်းခြင်း

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  Verify signature

All software is signed with my private key. Verify the download is authentic by following these steps:

ကျွန်တော်၏ [public key]({{< gpg_key_link >}}) ကို import ပြုလုပ်ပြီး အောက်ပါနည်းဖြင့် လက်မှတ်ကို အတည်ပြုပါ။

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS {.download-os-heading}

<div class="pt-5"></div>

#### Homebrew

[Homebrew](https://brew.sh/) ကို ဦးစွာ ထည့်သွင်းပြီးနောက် အောက်ပါတို့ကို လုပ်ဆောင်ပါ။

{{< homebrew_install >}}

<div class="pt-5"></div>

#### DMG

{{< latest_release "macos" >}}

MacOS binaries များကို လက်မှတ်မထိုးထားပါက သတိပေးချက်ကို ကျေးဇူးပြု၍ မစိုးမနင်းပါနှင့်။

Please follow the steps to run Bitcoin-Safe on macOS:
- အက်ပ်ကို သင့် App ဖိုလ်ဒါထဲသို့ ကူးထည့်ပါ။
- ဖွင့်ကြည့်ပြီး သတိပေးချက်တက်မည်ကို တွေ့ရပါမည်။
- သွားပါ *System Settings* (စနစ် ဆက်တင်များ) --> *Privacy & Security* (ကိုယ်ရေးကာကွယ်ရေးနှင့် လုံခြုံရေး) --> *Open Anyway* (သော်လည်း ဖွင့်ပါ)
- ယခု ဖွင့်နိုင်ပါပြီ။

<img src="/images/mac/copy-app.png" alt="macOS အက်ပ် ကူးထည့်ခြင်း"   />
<img src="/images/mac/warning.png" alt="macOS သတိပေးချက်"   />
<img src="/images/mac/disable.png" alt="macOS Bitcoin-Safe ဖွင့်ခြင်း"   />

<div class="pt-5"></div>

####  Verify signature

All software is signed with my private key. Verify the download is authentic by following these steps:

ကျွန်တော်၏ [public key]({{< gpg_key_link >}}) ကို import ပြုလုပ်ပြီး အောက်ပါနည်းဖြင့် လက်မှတ်ကို အတည်ပြုပါ။

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  Verify signature

All software is signed with my private key. Verify the download is authentic by following these steps:

ကျွန်တော်၏ [public key]({{< gpg_key_link >}}) ကို import ပြုလုပ်ပြီး အောက်ပါနည်းဖြင့် လက်မှတ်ကို အတည်ပြုပါ။

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  Verify signature

All software is signed with my private key. Verify the download is authentic by following these steps:

ကျွန်တော်၏ [public key]({{< gpg_key_link >}}) ကို import ပြုလုပ်ပြီး အောက်ပါနည်းဖြင့် လက်မှတ်ကို အတည်ပြုပါ။

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
