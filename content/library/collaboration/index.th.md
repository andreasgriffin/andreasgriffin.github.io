---
aliases:
  - "/th/features/collaboration/"
title: "การทำงานร่วมกันใน Multisig"
description: "ส่ง PSBT ระหว่างผู้เข้าร่วมในกระเป๋าเงิน Multisig หลายฝ่าย"
draft: false
bucket: knowledge
tags: ["Featured", "sync"]
images: [ "logo.png" ]
keywords: [ 
  "Bitcoin-Safe",
  "Multisig บน Bitcoin",
  "กระเป๋าเงิน Multisig",
  "Multisig แบบ 2 ใน 3",
  "การดูแลร่วมกัน",
  "การลงนามธุรกรรม Bitcoin",
  "การลงนาม PSBT",
  "Multisig ด้วยฮาร์ดแวร์วอลเล็ต",
  "Jade wallet",
  "Jade Plus wallet",
  "Bitbox02",
  "ความปลอดภัยของกระเป๋าเงิน Bitcoin",
  "Nostr",
  "การแชทแบบกระจายศูนย์",
  "สาธิต Bitcoin-Safe",
  "บทแนะนำ Multisig",
  "คลัง Bitcoin",
  "กระเป๋าเงินองค์กร Bitcoin",
  "การดูแล Bitcoin ร่วมกัน",
  "การลงนาม Bitcoin แบบไม่พร้อมกัน",
  "กระเป๋าเงิน Bitcoin ที่ปลอดภัย",
  "กระเป๋าเงิน Bitcoin สำหรับครอบครัว",
  "คู่มือใช้งานกระเป๋าเงิน Bitcoin",
  "การลงนามร่วมกันของ Bitcoin"]
previewimage: "logo.png"
weight: 0

# type: "watch"
videos:
  - "https://www.youtube.com/watch?v=oQB2qzYZ_cw"
---

### {{< page-title >}}  
  
 
 การลงนามร่วมกันในกระเป๋า Multisig แบบ 2 ใน 3 โดยใช้ Bitcoin-Safe — ข้ามคอมพิวเตอร์ต่างกัน ฮาร์ดแวร์วอลเล็ตต่างกัน พร้อมการสื่อสารที่ปลอดภัยผ่าน Nostr

วิดีโอนี้แสดงให้เห็นว่าผู้ใช้สองคนลงนามร่วมกันในการทำธุรกรรม Bitcoin โดยใช้การตั้งค่ากระเป๋า Multisig แบบ 2 ใน 3 ใน Bitcoin-Safe แต่ละผู้เข้าร่วมอยู่ในคอมพิวเตอร์ต่างเครื่อง ใช้ฮาร์ดแวร์วอลเล็ตที่แตกต่างกัน (Jade และ Bitbox02) พวกเขาประสานงานผ่านฟีเจอร์ Chat & Sync ในแอปที่ฝังอยู่ ซึ่งใช้ Nostr ในการส่งข้อความอย่างเป็นส่วนตัวและปลอดภัย

กระบวนการรองรับการลงนามทั้งแบบพร้อมกันและไม่พร้อมกัน — เหมาะสำหรับผู้ใช้ที่ไม่ได้ออนไลน์พร้อมกัน


{{< youtube-gallery >}} 

#### ไทม์ไลน์วิดีโอ
1. Dave และ Joe ต้องการส่งเงินให้ Alice โดยใช้กระเป๋า Multisig แบบ 2 ใน 3 ของพวกเขา 🤝
2. พวกเขาประสานงานผ่านแชทเข้ารหัสของ Nostr และ **แชร์ PSBT ด้วย 1 คลิก** ⚡
3. 🟢 Dave ลงนามเป็นคนแรกโดยใช้ฮาร์ดแวร์เซ็นของเขา [Jade]({{< ref-fallback "library/supported-hardware-signers/" >}})
4. 🧑‍💻 Joe ลงนามด้วย [BitBox02]({{< ref-fallback "library/supported-hardware-signers/" >}}) — รวดเร็วและราบรื่น
5. 🧾 ตรวจสอบสุดท้ายโดย Dave → ✅ ส่งออกสู่เครือข่าย Bitcoin 🚀

#### 🎯 เหมาะสำหรับ

  - องค์กรที่จัดการกองทุนคลังร่วม
  - เจ้าหน้าที่คลัง Bitcoin ที่ต้องการผู้ลงนามหลายคนเพื่อการอนุมัติ
  - ครอบครัวหรือเพื่อนที่อยู่ต่างสถานที่ที่ต้องการการควบคุมร่วมกัน
  - ผู้ใช้ที่คำนึงถึงความปลอดภัยซึ่งให้ความสำคัญกับความทนทานของ multisig
