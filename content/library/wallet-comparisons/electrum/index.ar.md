---
title: "مقارنة بين Bitcoin-Safe وElectrum"
description: "قارن بين Bitcoin-Safe وElectrum من حيث إعداد المحفظة والأمان والميزات المدعومة."
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| الميزة | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| إعداد بتوقيع واحد | ✅ [معالج الإعداد]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ معالج المحفظة |
| إعداد التوقيع المتعدد والاختبارات | ✅ [اختبارات الاستلام والإرسال إلى النفس]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [إعداد يدوي](https://electrum.readthedocs.io/en/latest/multisig.html): محفظة لكل موقّع؛ تبادل المفاتيح العامة |
| الأجهزة والتوقيع المتعدد | ✅ [الأجهزة والتوقيع المتعدد]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ الأجهزة والتوقيع المتعدد |
| تخزين المفاتيح | ✅ [جهاز توقيع مادي]({{< ref-fallback "library/hardware-signer-only" >}}) مطلوب على الشبكة الرئيسية | 🟡 مفاتيح مادية أو برمجية |
| مدفوعات Lightning | ❌ على السلسلة فقط | ✅ Lightning |
| مشاركة الموقّعين المشاركين | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ إضافات للموقّعين المشاركين |
| مزامنة التسميات | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ إضافة LabelSync |
| الإضافات | ✅ [الإضافات]({{< ref-fallback "plugins" >}}) | ✅ [الإضافات](https://plugins.electrum.org/) |
| مزامنة خاصة | ✅ [مرشحات مدمجة]({{< ref-fallback "library/compact-block-filters" >}}); لا توجد استعلامات إلى Electrum | 🟡 خادم Electrum خاص بك |
| المزامنة الخاصة افتراضيًا | ✅ [مرشحات مدمجة]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 الخادم العام افتراضيًا |
| مفتوح المصدر | ✅ [مفتوح المصدر](https://github.com/andreasgriffin/bitcoin-safe) | ✅ مفتوح المصدر |
| إصدارات موقّعة | ✅ [إصدارات موقّعة]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [موقّع](https://electrum.org/download.html) |
| إصدارات بناء قابلة لإعادة الإنتاج | 🟡 [Linux؛ Windows (أزيل التوقيع)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS غير مشمول | ✅ [إصدارات البناء](https://electrum.org/download.html) |
| تحقق مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[عرض جميع مقارنات المحافظ]({{< ref-fallback "library/wallet-comparisons" >}})
