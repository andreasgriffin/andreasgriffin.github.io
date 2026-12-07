---
title: "Bitcoin-Safe vs Liana"
description: "قارن بين Bitcoin-Safe وLiana من حيث إعداد المحفظة والأمان والميزات المدعومة."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| الميزة | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| إعداد بتوقيع واحد | ✅ [معالج الإعداد]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ إعداد المحفظة |
| إعداد التوقيع المتعدد والاختبارات | ✅ [اختبارات الاستلام والإرسال إلى النفس]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 إعداد السياسة؛ الاختبارات غير متحقق منها |
| تخزين المفاتيح | ✅ [جهاز توقيع عتادي]({{< ref-fallback "library/hardware-signer-only" >}}) مطلوب على الشبكة الرئيسية | 🟡 مفاتيح عتادية أو برمجية |
| دعم الأجهزة | ✅ [عدة شركات مصنّعة]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 أجهزة متوافقة مع Miniscript |
| ملف PDF لنسخة احتياطية متعددة التوقيع | ✅ [واصف قابل للطباعة]({{< ref-fallback "library/pdf-export" >}}) | 🟡 ملف واصف مشفّر |
| Miniscript | ❌ لا توجد سياسات مدمجة | ✅ [سياسات الإنفاق](https://lianawallet.com/) |
| استرداد بقفل زمني | ❌ نظرة عامة على التوريث فقط | ✅ مسارات الاسترداد |
| مزامنة خاصة | ✅ [مرشحات مضغوطة]({{< ref-fallback "library/compact-block-filters" >}}); لا توجد استعلامات Electrum | 🟡 عقدة خاصة؛ واجهات خلفية أخرى اختيارية |
| مزامنة خاصة افتراضيًا | ✅ [مرشحات مضغوطة]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ لم يتم التحقق |
| إضافات | ✅ [إضافات]({{< ref-fallback "plugins" >}}) | ❓ غير موثّق |
| مفتوح المصدر | ✅ [مفتوح المصدر](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [مفتوح المصدر](https://github.com/wizardsardine/liana) |
| إصدارات موقّعة | ✅ [إصدارات موقّعة]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [مجاميع تحقق موقّعة](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| إصدارات بناء قابلة لإعادة الإنتاج | 🟡 [Linux؛ Windows (أُزيل التوقيع)]({{< ref-fallback "library/reproducibility-and-security" >}}); لا يشمل macOS | 🟡 [إصدارات Linux](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Windows وmacOS غير موقّعين |
| تحقق مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[عرض جميع مقارنات المحافظ]({{< ref-fallback "library/wallet-comparisons" >}})
