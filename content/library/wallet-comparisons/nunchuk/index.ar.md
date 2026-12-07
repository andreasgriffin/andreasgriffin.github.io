---
title: "مقارنة بين Bitcoin-Safe وNunchuk"
description: "قارن بين Bitcoin-Safe وNunchuk من حيث إعداد المحفظة والأمان والميزات المدعومة."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| الميزة | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| إعداد التوقيع الأحادي | ✅ [معالج الإعداد]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ إعداد المحفظة |
| إعداد التوقيع المتعدد والاختبارات | ✅ [اختبارات الاستلام والإرسال إلى نفسك]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [إعداد التوقيع المتعدد](https://resources.nunchuk.io/getting-started/multidevicemultisig/); الاختبارات غير متحقق منها |
| تخزين المفاتيح | ✅ [جهاز توقيع مادي]({{< ref-fallback "library/hardware-signer-only" >}}) مطلوب على الشبكة الرئيسية | 🟡 مفاتيح مادية أو برمجية |
| دعم الأجهزة | ✅ [عدة شركات مصنّعة]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [طرق متعددة](https://nunchuk.io/learn/multi-vendor-multisig-guide); تختلف حسب الجهاز |
| ملف PDF لنسخة احتياطية للتوقيع المتعدد | ✅ [واصف قابل للطباعة]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [تصدير الإعدادات](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ لا توجد سياسات أصلية | 🟡 [توريث على السلسلة](https://nunchuk.io/en/faq) |
| تعاون الموقّعين المشاركين | ✅ [المزامنة والدردشة]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [دردشة داخل التطبيق](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| مزامنة خاصة | ✅ [مرشحات مضغوطة]({{< ref-fallback "library/compact-block-filters" >}}); لا توجد استعلامات Electrum | 🟡 [عقدة خاصة عبر Electrum](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| المزامنة الخاصة افتراضيًا | ✅ [مرشحات مضغوطة]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ لم يتم التحقق |
| توقيع متعدد بمساعدة | ❌ لا توجد خدمة مساعدة; [نظرة عامة قابلة للطباعة]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [خطط مساعدة مدفوعة](https://nunchuk.io/en/faq); خيار مجاني للإدارة الذاتية |
| الإضافات | ✅ [الإضافات]({{< ref-fallback "plugins" >}}) | ❓ غير موثق |
| مفتوح المصدر | ✅ [مفتوح المصدر](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [مفتوح المصدر](https://github.com/nunchuk-io/nunchuk-desktop) |
| إصدارات موقّعة | ✅ [إصدارات موقّعة]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [مجاميع تحقق موقّعة](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| إصدارات قابلة لإعادة الإنتاج | 🟡 [Linux؛ Windows (أزيل التوقيع)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS غير مشمول | 🟡 [تعليمات Linux](https://github.com/nunchuk-io/nunchuk-desktop) |
| تحقق مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): نتائج متفاوتة |
{ .table .table-striped .align-middle }

</div>

[عرض جميع مقارنات المحافظ]({{< ref-fallback "library/wallet-comparisons" >}})
