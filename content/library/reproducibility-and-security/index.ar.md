---
aliases:
  - "/ar/features/reproducibility-and-security/"
title: "الأمان وقابلية إعادة الإنتاج"
description: "يتبع Bitcoin-Safe معايير عالية لأمان الملفات الثنائية: بنى قابلة لإعادة الإنتاج، وعمليات commit موقعة، وإصدارات موقعة، ومراقبة خارجية مستقلة."
draft: false
bucket: features
tags: ["Featured", "Security"]
images: ["logo.png"]
keywords: ["reproducible builds", "verify binaries", "signed commits", "signed releases", "appimage", "flatpak", "windows exe", "binary security"]
weight: 18
---

### {{< page-title >}}
{{< page-description >}}
<br>

![نتائج البنى القابلة لإعادة الإنتاج لبيتكوين سيف](logo.png)
{ .img-fluid .mb-5 .float-end style="max-width: 500px;" }

قمنا بتنفيذ عدة طبقات لحماية سلامة التنزيلات على الموقع، بحيث يتطابق التطبيق الذي تقوم بتنزيله فعلاً مع الشيفرة المصدرية العامة:

- **بنى قابلة لإعادة الإنتاج**: يمكن إعادة إنتاج بنى Linux ‏(`deb` و`AppImage` و`Flatpak`). في Windows، تُزال توقيعات ملفات `portable exe` و`setup exe` الموزعة قبل المقارنة. لا يشمل هذا الادعاء macOS.
- **سجل مستودع موقّع**: ينشر [مستودع Bitcoin-Safe على GitHub](https://github.com/andreasgriffin/bitcoin-safe/commits/main) عمليات commit موقعة ومتحققاً منها، حتى يتمكن المراجعون من معرفة من أنشأ الشيفرة التي دخلت في الإصدار.
- **ملفات ثنائية موقعة**: يتم توقيع ملفات الإصدار باستخدام [مفتاح PGP العام]({{< gpg_key_link >}}) الخاص بـ Bitcoin-Safe، كما تتبع ملفات Windows الثنائية أيضاً [سياسة توقيع الشيفرة]({{< ref-fallback "download#download-windows" >}}).
- **فحوص مستقلة لقابلية إعادة الإنتاج**: يتابع [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) Bitcoin-Safe بشكل مستقل ويعرض حالة التحقق القابل لإعادة الإنتاج لإصدارات سطح المكتب.
- **مراقبة مستمرة للتواقيع**: يقوم [BinaryWatch](https://binarywatch.org/) بفحص ملفات إصدارات Bitcoin-Safe بانتظام، وما إذا كانت تواقيعها ما زالت صالحة مقابل [مفتاح PGP العام]({{< gpg_key_link >}}) الخاص بـ Bitcoin-Safe.
- **التحقق من التحديثات**: يتم عرض التحديثات داخل Bitcoin-Safe، ويتم التحقق من توقيعها تلقائياً.

مجتمعة، تضع هذه الإجراءات Bitcoin-Safe ضمن مجموعة صغيرة من المشاريع التي تتعامل مع أمان الملفات الثنائية كجزء أساسي من أمان المستخدم، وليس كأمر ثانوي.

### الأمان هو الاعتبار الأساسي في كل جانب من جوانب Bitcoin-Safe

إلى جانب سلامة الملفات الثنائية، تم تصميم Bitcoin-Safe حول إعدادات آمنة افتراضياً، وممارسات تشغيل جيدة، وإرشاد واضح للمستخدم. بعض الأمثلة:

- **حفظ يعتمد على الأجهزة**: يتطلب Bitcoin-Safe [أجهزة توقيع]({{< ref-fallback "library/supported-hardware-signers" >}})، بحيث تبقى العبارات السرية على أجهزة مخصصة بدلاً من أن تتحول إلى أسرار ساخنة على كمبيوتر عام الاستخدام.
- **مسار إعداد أكثر أماناً**: يساعد معالج الإعداد على إنشاء محافظ جاهزة فعلاً للاستخدام الحقيقي، بما في ذلك اختبار [أجهزة التوقيع]({{< ref-fallback "library/supported-hardware-signers" >}})، و[أوراق النسخ الاحتياطي PDF]({{< ref-fallback "library/pdf-export/" >}})، وإرشادات حول كيفية حفظ أجهزة التوقيع ونسخ العبارات السرية الاحتياطية.
- **التحقق من عناوين الاستلام**: يجعل Bitcoin-Safe من السهل [التحقق من عناوين الاستلام]({{< ref-fallback "library/verify-receive-address/" >}}) على جهاز التوقيع نفسه قبل مشاركتها.
- **كشف تسميم العناوين**: يحذر من [العناوين المشتبه بها والمتشابهة]({{< ref-fallback "library/address-poisoning/" >}}).
- **أمان multisig**: يدعم Bitcoin-Safe محافظ multisig، بحيث يمكن حماية المبالغ الأكبر بواسطة عدة أجهزة أو عدة أشخاص بدلاً من نقطة فشل واحدة.
- **تعاون يجعل multisig أسهل**: يجعل Bitcoin-Safe [التعاون في multisig]({{< ref-fallback "library/collaboration/" >}}) عملياً، بحيث يصبح تنسيق الإعداد والتوقيع أسهل بكثير في الاستخدام الفعلي.
- **تدفقات توقيع واضحة**: تقلل شاشات التوقيع الخاصة بكل جهاز من الالتباس أثناء مراجعة PSBT وتساعد المستخدمين على تنفيذ الإجراء الصحيح على جهاز التوقيع الصحيح.
