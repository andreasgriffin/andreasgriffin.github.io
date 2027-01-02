---
title: "ดาวน์โหลด"
description: "ดาวน์โหลด Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

# {{< page-title >}} {.h3}

{{< latest_release "header" >}}

✅ **Bitcoin-Safe จะแจ้งเตือนเมื่อมีเวอร์ชันใหม่กว่าและยืนยันความถูกต้องโดยอัตโนมัติ.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows {.download-os-heading}

{{< latest_release "windows" >}}

การลงนามโค้ดฟรีจัดให้โดย [SignPath.io](https://about.signpath.io/), ใบรับรองโดย [SignPath Foundation](https://signpath.org/)

<div class="pt-5"></div>

#### WinGet

ติดตั้ง Bitcoin-Safe ด้วย WinGet โดยเรียกใช้คำสั่งนี้ใน PowerShell หรือ Windows Terminal:

```powershell
winget install -e --id "org.bitcoin_safe.BitcoinSafe"
```

ต้องใช้ Windows 10 หรือ 11 และ Microsoft App Installer (WinGet)

<div class="pt-5"></div>

####  ตรวจสอบลายเซ็น

ซอฟต์แวร์ทั้งหมดถูกลงลายมือชื่อด้วยคีย์ส่วนตัวของฉัน ยืนยันว่าการดาวน์โหลดเป็นของแท้โดยทำตามขั้นตอนดังต่อไปนี้:

นำเข้ากุญแจสาธารณะของฉัน [กุญแจสาธารณะ]({{< gpg_key_link >}}) แล้วตรวจสอบลายเซ็นด้วย:

{{< gpg_verify_tabs "windows" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux {.download-os-heading}

{{< latest_release "linux" >}}

<div class="pt-5"></div>

#### Debian/Ubuntu (คลังแพ็กเกจ APT)

{{< apt_repo_install >}}

<div class="pt-5"></div>

#### Linux (Flathub)

อีกทางเลือกหนึ่ง ผู้ใช้ Linux สามารถติดตั้ง Bitcoin-Safe จาก [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe) ได้

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">เปิดในตัวจัดการซอฟต์แวร์</a>

{{< download_subsection >}}

##### ติดตั้งด้วยตนเอง

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_subsection "end" >}}

<div class="pt-5"></div>

####  ตรวจสอบลายเซ็น

ซอฟต์แวร์ทั้งหมดถูกลงลายมือชื่อด้วยคีย์ส่วนตัวของฉัน ยืนยันว่าการดาวน์โหลดเป็นของแท้โดยทำตามขั้นตอนดังต่อไปนี้:

นำเข้ากุญแจสาธารณะของฉัน [กุญแจสาธารณะ]({{< gpg_key_link >}}) แล้วตรวจสอบลายเซ็นด้วย:

{{< gpg_verify_tabs "linux" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS {.download-os-heading}

<div class="pt-5"></div>

#### Homebrew

ติดตั้ง [Homebrew](https://brew.sh/) ก่อน แล้วเรียกใช้:

{{< homebrew_install >}}

<div class="pt-5"></div>

#### DMG

{{< latest_release "macos" >}}

The  MacOS binaries are not signed, so please disregard the warning message.

โปรดทำตามขั้นตอนต่อไปเพื่อเรียกใช้ Bitcoin-Safe บน macOS:
- คัดลอกไปยังโฟลเดอร์แอปของคุณ
- ลองเปิดแอป จะมีข้อความเตือนปรากฏ
- ไปที่ *การตั้งค่าระบบ* --> *ความเป็นส่วนตัวและความปลอดภัย* --> *เปิดต่อไป*
- ตอนนี้คุณสามารถเปิดแอปได้


<img src="/images/mac/copy-app.png" alt="คัดลอกแอปบน macOS"   />
<img src="/images/mac/warning.png" alt="การเตือนบน macOS"   />
<img src="/images/mac/disable.png" alt="เปิด Bitcoin-Safe บน macOS"   />

<div class="pt-5"></div>

####  ตรวจสอบลายเซ็น

ซอฟต์แวร์ทั้งหมดถูกลงลายมือชื่อด้วยคีย์ส่วนตัวของฉัน ยืนยันว่าการดาวน์โหลดเป็นของแท้โดยทำตามขั้นตอนดังต่อไปนี้:

นำเข้ากุญแจสาธารณะของฉัน [กุญแจสาธารณะ]({{< gpg_key_link >}}) แล้วตรวจสอบลายเซ็นด้วย:

{{< gpg_verify_tabs "macos" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

<div class="pt-5"></div>

####  ตรวจสอบลายเซ็น

ซอฟต์แวร์ทั้งหมดถูกลงลายมือชื่อด้วยคีย์ส่วนตัวของฉัน ยืนยันว่าการดาวน์โหลดเป็นของแท้โดยทำตามขั้นตอนดังต่อไปนี้:

นำเข้ากุญแจสาธารณะของฉัน [กุญแจสาธารณะ]({{< gpg_key_link >}}) แล้วตรวจสอบลายเซ็นด้วย:

{{< gpg_verify_tabs "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

<div class="pt-5"></div>

####  ตรวจสอบลายเซ็น

ซอฟต์แวร์ทั้งหมดถูกลงลายมือชื่อด้วยคีย์ส่วนตัวของฉัน ยืนยันว่าการดาวน์โหลดเป็นของแท้โดยทำตามขั้นตอนดังต่อไปนี้:

นำเข้ากุญแจสาธารณะของฉัน [กุญแจสาธารณะ]({{< gpg_key_link >}}) แล้วตรวจสอบลายเซ็นด้วย:

{{< gpg_verify_tabs "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}
