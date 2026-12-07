---
title: "Bitcoin-Safe vs Liana"
description: "เปรียบเทียบ Bitcoin-Safe และ Liana ในด้านการตั้งค่ากระเป๋าเงิน ความปลอดภัย และฟีเจอร์ที่รองรับ"
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| คุณสมบัติ | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| การตั้งค่าแบบลายเซ็นเดียว | ✅ [ตัวช่วยตั้งค่า]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ การตั้งค่ากระเป๋าเงิน |
| การตั้งค่าและทดสอบมัลติซิก | ✅ [การทดสอบรับและส่งให้ตนเอง]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 การตั้งค่านโยบาย; ยังไม่ได้ตรวจสอบการทดสอบ |
| การจัดเก็บคีย์ | ✅ [อุปกรณ์ลงนามฮาร์ดแวร์]({{< ref-fallback "library/hardware-signer-only" >}}) จำเป็นบนเมนเน็ต | 🟡 คีย์ฮาร์ดแวร์หรือซอฟต์แวร์ |
| การรองรับฮาร์ดแวร์ | ✅ [ผู้ผลิตหลายราย]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 อุปกรณ์ที่รองรับ Miniscript |
| PDF สำรองข้อมูลมัลติซิก | ✅ [Descriptor ที่พิมพ์ได้]({{< ref-fallback "library/pdf-export" >}}) | 🟡 ไฟล์ descriptor ที่เข้ารหัส |
| Miniscript | ❌ ไม่มีนโยบายในตัว | ✅ [นโยบายการใช้จ่าย](https://lianawallet.com/) |
| การกู้คืนแบบล็อกเวลา | ❌ มีเพียงภาพรวมการรับมรดก | ✅ เส้นทางการกู้คืน |
| การซิงค์แบบส่วนตัว | ✅ [ตัวกรองแบบกะทัดรัด]({{< ref-fallback "library/compact-block-filters" >}}); ไม่มีการสอบถาม Electrum | 🟡 โหนดของตนเอง; แบ็กเอนด์อื่นเป็นตัวเลือก |
| ซิงค์แบบส่วนตัวเป็นค่าเริ่มต้น | ✅ [ตัวกรองแบบกะทัดรัด]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ ยังไม่ได้ตรวจสอบ |
| ปลั๊กอิน | ✅ [ปลั๊กอิน]({{< ref-fallback "plugins" >}}) | ❓ ไม่มีเอกสาร |
| โอเพนซอร์ส | ✅ [โอเพนซอร์ส](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [โอเพนซอร์ส](https://github.com/wizardsardine/liana) |
| รุ่นที่ลงนามแล้ว | ✅ [รุ่นที่ลงนามแล้ว]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [เช็กซัมที่ลงนามแล้ว](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| บิลด์ที่ทำซ้ำได้ | 🟡 [Linux; Windows (นำลายเซ็นออกแล้ว)]({{< ref-fallback "library/reproducibility-and-security" >}}); ไม่ครอบคลุม macOS | 🟡 [บิลด์ Linux](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Windows และ macOS ที่ไม่มีลายเซ็น |
| การตรวจสอบอิสระ | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[ดูการเปรียบเทียบกระเป๋าเงินทั้งหมด]({{< ref-fallback "library/wallet-comparisons" >}})
