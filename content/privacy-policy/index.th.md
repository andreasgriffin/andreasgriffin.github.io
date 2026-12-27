---
title: "นโยบายความเป็นส่วนตัว"
description: "นโยบายความเป็นส่วนตัว – แอป Bitcoin-Safe, เว็บไซต์"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/th/code-signing-policy/"
  - "/th/bitcoin-safe-privacy-policy/"
---

# นโยบายความเป็นส่วนตัว

## แอป Bitcoin-Safe

โปรแกรมนี้ใช้ค่าเริ่มต้น
- ใช้ [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) เพื่อดึงและตรวจสอบข้อมูลบล็อกเชนจากเพียร์ Bitcoin ภายในเครื่อง โดยไม่สอบถามที่อยู่กระเป๋าจากเซิร์ฟเวอร์ Electrum
- ดึงข้อมูลค่าธรรมเนียม mempool จาก [mempool.space](https://mempool.space/)

คุณสามารถตั้งค่าเซิร์ฟเวอร์ Electrum, Esplora หรือ RPC ของตนเองได้ในการตั้งค่าเครือข่าย กระเป๋าที่มีอยู่อาจคงการตั้งค่าเครือข่ายเดิมไว้

เมื่อเปิดฟีเจอร์ Sync&Chat จะมีการใช้ [รีเลย์เริ่มต้น](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) เพื่อส่งข้อมูลที่เข้ารหัสไปยังอุปกรณ์ที่คุณอนุมัติและไว้ใจได้ คุณสามารถระบุรีเลย์ของคุณเองในการตั้งค่า Sync&Chat

เพียร์ Bitcoin และบริการเครือข่ายอาจเห็นข้อมูลการเชื่อมต่อ เช่น ที่อยู่ IP ของคุณ บล็อกที่ร้องขอและเซิร์ฟเวอร์หรือรีเลย์ที่เลือกอาจส่งผลต่อความเป็นส่วนตัวเช่นกัน

## เว็บไซต์

เว็บไซต์นี้ไม่เก็บรวบรวมข้อมูลและไม่ตั้งค่าคุกกี้
