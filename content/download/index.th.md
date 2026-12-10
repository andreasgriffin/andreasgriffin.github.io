---
title: "ดาวน์โหลด"
description: "ดาวน์โหลด Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}} 

<br>

{{< latest_release >}}

✅ **Bitcoin-Safe จะแจ้งเตือนเมื่อมีเวอร์ชันใหม่กว่าและยืนยันความถูกต้องโดยอัตโนมัติ.**


Windows binary files are signed, check the [Code signing policy]({{< ref-fallback "code-signing-policy" >}}). See here the   [Bitcoin-Safe privacy policy]({{< ref-fallback "code-signing-policy" >}}).  The  MacOS binaries are not signed, so please disregard the warning message.

<br>
<br>

### ตัวเลือกการติดตั้ง

- [Windows (WinGet)](#windows)
- [Debian/Ubuntu (คลังแพ็กเกจ APT)](#debianubuntu-คลงแพกเกจ-apt)
- [Linux (Flathub)](#linux-flathub)
- [macOS](#macos)

### Windows

ติดตั้ง Bitcoin-Safe ด้วย WinGet โดยเรียกใช้คำสั่งนี้ใน PowerShell หรือ Windows Terminal:

```powershell
winget install --id org.bitcoin_safe.BitcoinSafe --exact
```

ต้องใช้ Windows 10 หรือ 11 และ Microsoft App Installer (WinGet)

<br>
<br>

### Debian/Ubuntu (คลังแพ็กเกจ APT)

{{< apt_repo_install >}}

### Linux (Flathub)

อีกทางเลือกหนึ่ง ผู้ใช้ Linux สามารถติดตั้ง Bitcoin-Safe จาก [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe) ได้

<br>
<br>

###  macOS

โปรดทำตามขั้นตอนต่อไปเพื่อเรียกใช้ Bitcoin-Safe บน macOS:
- คัดลอกไปยังโฟลเดอร์แอปของคุณ
- ลองเปิดแอป จะมีข้อความเตือนปรากฏ
- ไปที่ *การตั้งค่าระบบ* --> *ความเป็นส่วนตัวและความปลอดภัย* --> *เปิดต่อไป*
- ตอนนี้คุณสามารถเปิดแอปได้


<img src="/images/mac/copy-app.png" alt="คัดลอกแอปบน macOS"   />
<img src="/images/mac/warning.png" alt="การเตือนบน macOS"   />
<img src="/images/mac/disable.png" alt="เปิด Bitcoin-Safe บน macOS"   />



<br>
<br>

###  ตรวจสอบลายเซ็น

ซอฟต์แวร์ทั้งหมดถูกลงลายมือชื่อด้วยคีย์ส่วนตัวของฉัน ยืนยันว่าการดาวน์โหลดเป็นของแท้โดยทำตามขั้นตอนดังต่อไปนี้:

นำเข้ากุญแจสาธารณะของฉัน [กุญแจสาธารณะ]({{< gpg_key_link >}}) แล้วตรวจสอบลายเซ็นด้วย:

{{< gpg_verify_tabs >}}



<br> 
<br>


<!-- ### Alternative install  via pip  on Mac, Linux, or Windows 
PyPi: https://pypi.org/project/bitcoin-safe/
python -m pip install bitcoin-safe
python -m bitcoin_safe
-->
