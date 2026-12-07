---
title: "การเปรียบเทียบ Bitcoin-Safe กับ Sparrow Wallet"
description: "เปรียบเทียบ Bitcoin-Safe และ Sparrow Wallet ในด้านการตั้งค่ากระเป๋าเงิน ความปลอดภัย และฟีเจอร์ที่รองรับ"
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| ฟีเจอร์ | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| การตั้งค่าแบบลายเซ็นเดียว | ✅ [ตัวช่วยตั้งค่า]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [การตั้งค่ากระเป๋าเงิน](https://sparrowwallet.com/docs/quick-start.html) |
| การตั้งค่าและทดสอบ multisig | ✅ [การทดสอบรับและส่งให้ตัวเอง]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [การตั้งค่ากระเป๋าเงิน](https://sparrowwallet.com/features/); ยังไม่มีการยืนยันผลการทดสอบ |
| ฮาร์ดแวร์และ multisig | ✅ [ฮาร์ดแวร์และ multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ ฮาร์ดแวร์และ multisig |
| การจัดเก็บคีย์ | ✅ [อุปกรณ์ลงนามฮาร์ดแวร์]({{< ref-fallback "library/hardware-signer-only" >}}) ต้องใช้อุปกรณ์ลงนามฮาร์ดแวร์บน mainnet | 🟡 คีย์ฮาร์ดแวร์หรือซอฟต์แวร์ |
| PDF สำรองข้อมูล multisig | ✅ [Descriptor ที่พิมพ์ได้]({{< ref-fallback "library/pdf-export" >}}) | ✅ Descriptor ที่พิมพ์ได้ |
| การแชร์กับผู้ร่วมลงนาม | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 แชร์ไฟล์ PSBT แยกกัน |
| ค้นหากระเป๋าเงินที่เปิดอยู่ | ✅ [ค้นหากระเป๋าเงินที่เปิดอยู่]({{< ref-fallback "library/search" >}}) | ✅ [ค้นหากระเป๋าเงินที่เปิดอยู่](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| การวิเคราะห์ธุรกรรม | ✅ การควบคุมเหรียญ, [กระแสเงิน]({{< ref-fallback "library/money-flow-diagram" >}}) และ [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ การควบคุมเหรียญ และ ตัวแก้ไขธุรกรรม |
| ปลั๊กอิน | ✅ [ปลั๊กอิน]({{< ref-fallback "plugins" >}}) | ❌ มีเฉพาะฟีเจอร์ในตัว |
| การซิงค์แบบส่วนตัว | ✅ [ตัวกรองแบบกะทัดรัด]({{< ref-fallback "library/compact-block-filters" >}}); ไม่มีการส่งคำขอไปยัง Electrum | 🟡 Bitcoin Core หรือ Electrum ของตนเอง |
| ซิงค์แบบส่วนตัวเป็นค่าเริ่มต้น | ✅ [ตัวกรองแบบกะทัดรัด]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [เซิร์ฟเวอร์สาธารณะ](https://sparrowwallet.com/docs/quick-start.html); โหนดของตนเองเป็นตัวเลือก |
| รองรับโหนดของตนเอง | 🟡 [เพียร์หรือเซิร์ฟเวอร์ของตนเอง]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core หรือ Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| การตรวจสอบความถูกต้องด้วย full node | 🟡 โหนดของตนเองตรวจสอบความถูกต้อง แต่ตัวกรองไม่ตรวจสอบ | ✅ ผ่านโหนด Bitcoin Core ของตนเอง |
| โอเพนซอร์ส | ✅ [โอเพนซอร์ส](https://github.com/andreasgriffin/bitcoin-safe) | ✅ โอเพนซอร์ส |
| รุ่นเผยแพร่ที่ลงลายเซ็น | ✅ [รุ่นเผยแพร่ที่ลงลายเซ็น]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [manifest ที่ลงลายเซ็น](https://sparrowwallet.com/download/) |
| บิลด์ที่ทำซ้ำได้ | 🟡 [Linux; Windows (ลบลายเซ็นแล้ว)]({{< ref-fallback "library/reproducibility-and-security" >}}); ไม่ครอบคลุม macOS | 🟡 [ไบนารี](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); ก่อนการจัดแพ็กเกจ |
| การตรวจสอบโดยอิสระ | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ ดูการเปรียบเทียบกระเป๋าเงินทั้งหมด]({{< ref-fallback "library/wallet-comparisons" >}})
