---
title: "เปรียบเทียบ Bitcoin-Safe กับ Unchained"
description: "เปรียบเทียบ Bitcoin-Safe และ Unchained ในด้านการตั้งค่า multisig ความเป็นส่วนตัว การกู้คืน และค่าใช้จ่าย"
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| คุณสมบัติ | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| การตั้งค่าแบบลายเซ็นเดียว | [ตัวช่วยตั้งค่า]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ขั้นตอนเริ่มต้นที่เน้น multisig |
| การตั้งค่าและทดสอบ multisig | [การทดสอบรับและส่งให้ตัวเอง]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [คู่มือการตั้งค่า](https://diy.unchained.com/build-a-vault); ยังไม่ได้ตรวจสอบการทดสอบ |
| ความช่วยเหลือส่วนบุคคล | คู่มือ; จัดหาความช่วยเหลือด้วยตนเอง | มีบริการช่วยเหลือแบบ concierge |
| ผู้ให้บริการถือกุญแจไว้หนึ่งดอก | ไม่; คุณเลือกผู้ถือกุญแจเอง | ใช่; กุญแจ vault หนึ่งดอก |
| ใช้จ่ายโดยไม่ต้องพึ่งผู้ให้บริการ | ใช่; ผู้ลงนามที่เลือกมีจำนวนครบตามเกณฑ์ | ใช่; ลูกค้าถือกุญแจสองดอก |
| การซิงก์แบบเป็นส่วนตัว | [ตัวกรองแบบ compact]({{< ref-fallback "library/compact-block-filters" >}}); ไม่มีการส่งคำขอ Electrum | ผู้ให้บริการได้รับ public keys |
| ซิงก์แบบเป็นส่วนตัวโดยค่าเริ่มต้น | [ตัวกรองแบบ compact]({{< ref-fallback "library/compact-block-filters" >}}) | ยังไม่ได้ตรวจสอบวิธีการซิงก์ |
| ความเป็นส่วนตัว | ไม่จำเป็นต้องมีบัญชีรับฝากสินทรัพย์ | บัญชี เอกสารยืนยันตัวตน และ public keys |
| ค่าใช้จ่าย | ซอฟต์แวร์ฟรี; ฮาร์ดแวร์มีค่าใช้จ่ายเพิ่มเติม | vault แบบชำระเงิน; บริการ concierge มีค่าใช้จ่ายเพิ่ม |
| การรับมรดก | [ภาพรวมที่พิมพ์ได้]({{< ref-fallback "library/inheritance-export" >}}); ไม่มีบริการจัดการ | [โปรโตคอลการรับมรดก](https://help.unchained.com/unchained-inheritance-materials) |
| ข้อมูลการกู้คืน | [PDF ของ descriptor]({{< ref-fallback "library/pdf-export" >}}) และ [ภาพรวมการรับมรดก]({{< ref-fallback "library/inheritance-export" >}}) | ไฟล์กำหนดค่าและ [Caravan](https://help.unchained.com/what-is-caravan) |
| โอเพนซอร์ส | [โอเพนซอร์ส](https://github.com/andreasgriffin/bitcoin-safe) | แพลตฟอร์มโฮสต์; [Caravan](https://help.unchained.com/what-is-caravan) เป็นโอเพนซอร์ส |
| รุ่นที่มีลายเซ็น | [รุ่นที่มีลายเซ็น]({{< ref-fallback "library/reproducibility-and-security" >}}) | — บริการโฮสต์ |
| บิลด์ที่สร้างซ้ำได้ | [Linux; Windows (นำลายเซ็นออกแล้ว)]({{< ref-fallback "library/reproducibility-and-security" >}}); ไม่ครอบคลุม macOS | — บริการโฮสต์ |
| การตรวจสอบโดยอิสระ | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — บริการโฮสต์ |
{ .table .table-striped .align-middle }

</div>

[ดูการเปรียบเทียบกระเป๋าเงินทั้งหมด]({{< ref-fallback "library/wallet-comparisons" >}})
