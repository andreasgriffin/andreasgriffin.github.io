---
title: "سياسة الخصوصية"
description: "سياسة الخصوصية – تطبيق Bitcoin-Safe, الموقع الإلكتروني"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/ar/code-signing-policy/"
  - "/ar/bitcoin-safe-privacy-policy/"
---

# سياسة الخصوصية

## تطبيق Bitcoin-Safe

يستخدم هذا البرنامج افتراضيًا
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) لجلب بيانات البلوكشين من عقد Bitcoin وفحصها محليًا دون الاستعلام عن عناوين المحفظة من خادم Electrum
- جلب معلومات رسوم الذاكرة المؤقتة (mempool) من [mempool.space](https://mempool.space/)

يمكنك إعداد خادم Electrum أو Esplora أو RPC خاص بك في إعدادات الشبكة. قد تحتفظ المحافظ الحالية بإعدادات الشبكة السابقة.

عند تمكين ميزة المزامنة والدردشة (Sync&Chat) يتم استخدام [المرسلات الافتراضية](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) لنقل بيانات مشفرة إلى أجهزتك الموثوقة المعتمدة. يمكنك تحديد مرسل/مرسلات خاصة بك في إعدادات المزامنة والدردشة.

يمكن لعقد Bitcoin وخدمات الشبكة رؤية بيانات الاتصال مثل عنوان IP. وقد تؤثر الكتل المطلوبة والخوادم أو المرحلات التي تختارها أيضًا في الخصوصية.

## الموقع الإلكتروني

لا يجمع هذا الموقع أي بيانات ولا يضع أي ملفات تعريف ارتباط.
