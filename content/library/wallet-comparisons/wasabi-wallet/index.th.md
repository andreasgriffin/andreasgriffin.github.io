---
title: "เปรียบเทียบ Bitcoin-Safe กับ Wasabi Wallet"
description: "เปรียบเทียบ Bitcoin-Safe และ Wasabi Wallet ในด้านการตั้งค่ากระเป๋าเงิน ความปลอดภัย และฟีเจอร์ที่รองรับ"
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| ฟีเจอร์ | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| การตั้งค่าแบบลายเซ็นเดี่ยว | ✅ [ตัวช่วยตั้งค่า]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ การตั้งค่ากระเป๋าเงินและฮาร์ดแวร์ |
| การตั้งค่าและทดสอบมัลติซิก | ✅ [การทดสอบรับและส่งให้ตนเอง]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ ไม่มีมัลติซิกในตัว |
| การจัดเก็บคีย์ | ✅ [อุปกรณ์ลงนามฮาร์ดแวร์]({{< ref-fallback "library/hardware-signer-only" >}}) จำเป็นบนเมนเน็ต | 🟡 ฮาร์ดแวร์หรือคีย์ร้อนสำหรับ CoinJoin |
| การรองรับฮาร์ดแวร์ | ✅ [ผู้ผลิตหลายราย]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); ใช้ได้เฉพาะ USB |
| PDF สำรองข้อมูลมัลติซิก | ✅ [ตัวบรรยายที่พิมพ์ได้]({{< ref-fallback "library/pdf-export" >}}) | — ไม่มีมัลติซิกในตัว |
| การซิงก์แบบเป็นส่วนตัว | ✅ [ตัวกรองแบบกะทัดรัด]({{< ref-fallback "library/compact-block-filters" >}}); ไม่มีการสอบถาม Electrum | ✅ [ตัวกรองแบบกะทัดรัด](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| การซิงก์แบบเป็นส่วนตัวโดยค่าเริ่มต้น | ✅ [ตัวกรองแบบกะทัดรัด]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ ตัวกรองแบบกะทัดรัด |
| CoinJoin | ❌ ไม่รวม | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin ด้วยคีย์ฮาร์ดแวร์ | — ไม่มี CoinJoin | ❌ [ต้องใช้คีย์ร้อน](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| ปลั๊กอิน | ✅ [ปลั๊กอิน]({{< ref-fallback "plugins" >}}) | ❓ ไม่มีเอกสาร |
| โอเพนซอร์ส | ✅ [โอเพนซอร์ส](https://github.com/andreasgriffin/bitcoin-safe) | ✅ โอเพนซอร์ส |
| รุ่นเผยแพร่ที่ลงนามแล้ว | ✅ [รุ่นเผยแพร่ที่ลงนามแล้ว]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ ยังไม่ได้ตรวจสอบ |
| บิลด์ที่สร้างซ้ำได้ | 🟡 [Linux; Windows (นำลายเซ็นออกแล้ว); ไม่ครอบคลุม macOS]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [คำแนะนำในการบิลด์](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| การตรวจสอบโดยอิสระ | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): ผลการตรวจสอบมีทั้งบวกและลบ |
{ .table .table-striped .align-middle }

</div>

[ดูการเปรียบเทียบกระเป๋าเงินทั้งหมด]({{< ref-fallback "library/wallet-comparisons" >}})
