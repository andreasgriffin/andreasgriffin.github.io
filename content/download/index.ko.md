---
title: "다운로드"
description: "Bitcoin-Safe 다운로드"
draft: false
menu:
  footer:
    weight: 10
---

# {{< page-title >}} {.h3}

{{< latest_release "header" >}}

✅ **Bitcoin-Safe는 새 버전이 있으면 자동으로 알리고 진위 여부를 검증합니다.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows {.download-os-heading}

{{< latest_release "windows" >}}

무료 코드 서명은 [SignPath.io](https://about.signpath.io/)에서 제공하며, 인증서는 [SignPath Foundation](https://signpath.org/)에서 발급합니다.

<div class="pt-5"></div>

#### WinGet

PowerShell 또는 Windows Terminal에서 다음 명령을 실행하여 WinGet으로 Bitcoin-Safe를 설치하세요:

```powershell
winget install -e --id "org.bitcoin_safe.BitcoinSafe"
```

Windows 10 또는 11과 Microsoft 앱 설치 관리자(WinGet)가 필요합니다.

<div class="pt-5"></div>

####  서명 검증

모든 소프트웨어는 제 개인 키로 서명되어 있습니다. 다음 단계를 따라 다운로드가 진짜인지 확인하세요:

제 [공개 키]({{< gpg_key_link >}})를 가져온 후 다음으로 서명을 확인하세요:

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux {.download-os-heading}

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu (APT 저장소)

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux (Flathub)

또 다른 방법으로 Linux 사용자는 [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe)에서 Bitcoin-Safe를 설치할 수 있습니다.

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">소프트웨어 관리자에서 열기</a>

{{< download_subsection >}}

##### 수동 설치

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  서명 검증

모든 소프트웨어는 제 개인 키로 서명되어 있습니다. 다음 단계를 따라 다운로드가 진짜인지 확인하세요:

제 [공개 키]({{< gpg_key_link >}})를 가져온 후 다음으로 서명을 확인하세요:

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS {.download-os-heading}

<div class="pt-5"></div>

#### Homebrew

먼저 [Homebrew](https://brew.sh/)를 설치한 다음 실행하세요:

{{< homebrew_install >}}

<div class="pt-5"></div>

#### DMG

{{< latest_release "macos" >}}

macOS용 바이너리는 서명되어 있지 않으니 경고 메시지는 무시하셔도 됩니다.

Bitcoin-Safe를 macOS에서 실행하려면 다음 단계를 따르세요:
- 앱 폴더에 복사하세요
- 열려고 하면 경고가 표시됩니다
- *시스템 설정* --> *개인 정보 보호 및 보안* --> *'그래도 열기'*
- 이제 앱을 열 수 있습니다


<img src="/images/mac/copy-app.png" alt="macOS 앱 복사"   />
<img src="/images/mac/warning.png" alt="macOS 경고"   />
<img src="/images/mac/disable.png" alt="macOS에서 Bitcoin-Safe 열기"   />

<div class="pt-5"></div>

####  서명 검증

모든 소프트웨어는 제 개인 키로 서명되어 있습니다. 다음 단계를 따라 다운로드가 진짜인지 확인하세요:

제 [공개 키]({{< gpg_key_link >}})를 가져온 후 다음으로 서명을 확인하세요:

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  서명 검증

모든 소프트웨어는 제 개인 키로 서명되어 있습니다. 다음 단계를 따라 다운로드가 진짜인지 확인하세요:

제 [공개 키]({{< gpg_key_link >}})를 가져온 후 다음으로 서명을 확인하세요:

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  서명 검증

모든 소프트웨어는 제 개인 키로 서명되어 있습니다. 다음 단계를 따라 다운로드가 진짜인지 확인하세요:

제 [공개 키]({{< gpg_key_link >}})를 가져온 후 다음으로 서명을 확인하세요:

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
