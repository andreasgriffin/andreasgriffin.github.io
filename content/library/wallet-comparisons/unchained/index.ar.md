---
title: "مقارنة بين Bitcoin-Safe وUnchained"
description: "قارن بين Bitcoin-Safe وUnchained من حيث إعداد التوقيعات المتعددة والخصوصية والاسترداد والتكلفة."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| الميزة | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| إعداد بتوقيع واحد | [معالج الإعداد]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | تهيئة أولية تركّز على التوقيعات المتعددة |
| إعداد واختبارات التوقيعات المتعددة | [اختبارات الاستلام والإرسال إلى النفس]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [دليل الإعداد](https://diy.unchained.com/build-a-vault)؛ لم يتم التحقق من الاختبارات |
| المساعدة الشخصية | أدلة إرشادية؛ رتّب الحصول على المساعدة بنفسك | يتوفر دعم المساعد الشخصي |
| هل يحتفظ المزوّد بمفتاح؟ | لا؛ أنت تختار حاملي المفاتيح | نعم؛ مفتاح واحد للخزنة |
| الإنفاق دون المزوّد | نعم؛ يحقق الموقّعون المختارون الحد المطلوب | نعم؛ يحتفظ العميل بمفتاحين |
| المزامنة الخاصة | [مرشحات مدمجة]({{< ref-fallback "library/compact-block-filters" >}})؛ دون استعلامات Electrum | يتلقى المزوّد المفاتيح العامة |
| المزامنة الخاصة افتراضيًا | [مرشحات مدمجة]({{< ref-fallback "library/compact-block-filters" >}}) | لم يتم التحقق من طريقة المزامنة |
| الخصوصية | لا حاجة إلى حساب حفظ أصول | حساب وهوية ومفاتيح عامة |
| التكلفة | برنامج مجاني؛ تكلفة الأجهزة إضافية | خزنة مدفوعة؛ خدمة المساعد الشخصي إضافية |
| الميراث | [نظرة عامة قابلة للطباعة]({{< ref-fallback "library/inheritance-export" >}})؛ لا توجد خدمة مُدارة | [بروتوكول الميراث](https://help.unchained.com/unchained-inheritance-materials) |
| معلومات الاسترداد | [ملف PDF للواصف]({{< ref-fallback "library/pdf-export" >}}) و[نظرة عامة على الميراث]({{< ref-fallback "library/inheritance-export" >}}) | ملف إعدادات و[Caravan](https://help.unchained.com/what-is-caravan) |
| مفتوح المصدر | [مفتوح المصدر](https://github.com/andreasgriffin/bitcoin-safe) | منصة مستضافة؛ [Caravan](https://help.unchained.com/what-is-caravan) مفتوح المصدر |
| الإصدارات الموقّعة | [الإصدارات الموقّعة]({{< ref-fallback "library/reproducibility-and-security" >}}) | — خدمة مستضافة |
| بنيات قابلة لإعادة الإنتاج | [Linux؛ Windows (أزيل التوقيع)]({{< ref-fallback "library/reproducibility-and-security" >}})؛ لا يشمل macOS | — خدمة مستضافة |
| التحقق المستقل | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — خدمة مستضافة |
{ .table .table-striped .align-middle }

</div>

[عرض جميع مقارنات المحافظ]({{< ref-fallback "library/wallet-comparisons" >}})
