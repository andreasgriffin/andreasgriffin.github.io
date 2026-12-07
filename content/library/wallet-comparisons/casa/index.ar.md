---
title: "مقارنة Bitcoin-Safe وCasa"
description: "قارن بين Bitcoin-Safe وCasa من حيث إعداد التوقيع المتعدد والخصوصية والاسترداد والتكلفة."
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| الميزة | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| الإعداد بتوقيع واحد | ✅ [معالج الإعداد]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| إعداد التوقيع المتعدد والاختبارات | ✅ [اختبارات الاستلام والإرسال إلى النفس]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 إعداد بإرشاد؛ الاختبارات غير مؤكدة |
| المساعدة الشخصية | 🟡 أدلة إرشادية؛ رتّب المساعدة بنفسك | ✅ مشمولة؛ تختلف حسب الخطة |
| هل يحتفظ المزوّد بمفتاح؟ | ✅ لا؛ أنت تختار حاملي المفاتيح | 🟡 نعم؛ مفتاح استرداد |
| الإنفاق دون المزوّد | ✅ نعم؛ يحقق الموقّعون الذين اخترتهم الحد المطلوب | ✅ نعم، للخزائن الفردية |
| المزامنة الخاصة | ✅ [الفلاتر المدمجة]({{< ref-fallback "library/compact-block-filters" >}})؛ لا توجد استعلامات إلى Electrum | ❓ يتعامل المزوّد مع بيانات المحفظة |
| المزامنة الخاصة افتراضيًا | ✅ [الفلاتر المدمجة]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ طريقة المزامنة غير متحقق منها |
| الخصوصية | ✅ لا حاجة إلى حساب حفظ أصول | 🟡 تتم مشاركة الحساب وبيانات المحفظة |
| التكلفة | ✅ البرنامج مجاني؛ الأجهزة تكلف إضافيًا | 🟡 خزنة مدفوعة؛ Casa Pay مجاني |
| التوريث | 🟡 [نظرة عامة قابلة للطباعة]({{< ref-fallback "library/inheritance-export" >}})؛ لا توجد خدمة مُدارة | ✅ [خدمة التوريث](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv)؛ تختلف حسب الخطة |
| معلومات الاسترداد | ✅ [ملف PDF للوصف]({{< ref-fallback "library/pdf-export" >}}) و[نظرة عامة على التوريث]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [الاسترداد السيادي](https://casa.io/vault) |
| مفتوح المصدر | ✅ [مفتوح المصدر](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [تطبيق مغلق المصدر](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| الإصدارات الموقّعة | ✅ [إصدارات موقّعة]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ غير متحقق منه |
| البُنى القابلة لإعادة الإنتاج | 🟡 [Linux؛ Windows (أُزيل التوقيع)]({{< ref-fallback "library/reproducibility-and-security" >}})؛ لا يشمل macOS | ❓ غير متحقق منه |
| التحقق المستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[عرض جميع مقارنات المحافظ]({< ref "library/wallet-comparisons" >})
