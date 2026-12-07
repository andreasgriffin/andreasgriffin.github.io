---
title: "مقارنة بين Bitcoin-Safe وLedger Wallet"
description: "قارن بين Bitcoin-Safe وLedger Wallet من حيث إعداد المحفظة والأمان والميزات المدعومة."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| الميزة | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| إعداد بتوقيع واحد | ✅ [معالج الإعداد]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ إعداد الجهاز والحساب |
| إعداد واختبارات التوقيع المتعدد | ✅ [اختبارات الاستلام والإرسال إلى النفس]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 يتطلب تطبيقًا تابعًا لجهة خارجية |
| تخزين المفاتيح | ✅ [جهاز توقيع مادي]({{< ref-fallback "library/hardware-signer-only" >}}) مطلوب على الشبكة الرئيسية | ✅ المفاتيح على Ledger |
| دعم الأجهزة | ✅ [شركات مصنّعة متعددة]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 أجهزة Ledger |
| ملف PDF لنسخة احتياطية للتوقيع المتعدد | ✅ [واصف قابل للطباعة]({{< ref-fallback "library/pdf-export" >}}) | — يتطلب تطبيقًا تابعًا لجهة خارجية |
| مزامنة خاصة | ✅ [مرشحات مدمجة]({{< ref-fallback "library/compact-block-filters" >}}); لا توجد استعلامات Electrum | ❌ [مستكشفات Ledger](https://support.ledger.com/article/360012207759-zd); [العقدة الخاصة غير مدعومة](https://support.ledger.com/article/360017551659-zd) |
| مزامنة خاصة افتراضيًا | ✅ [مرشحات مدمجة]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [مستكشفات Ledger](https://support.ledger.com/article/360012207759-zd) |
| إضافات | ✅ [إضافات]({{< ref-fallback "plugins" >}}) | ❓ غير موثّق |
| مفتوح المصدر | ✅ [مفتوح المصدر](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [الشيفرة المصدرية متاحة](https://github.com/LedgerHQ/ledger-live); لم يتم التحقق من الترخيص |
| إصدارات موقّعة | ✅ [إصدارات موقّعة]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ لم يتم التحقق |
| إصدارات بناء قابلة لإعادة الإنتاج | 🟡 [Linux؛ Windows (أزيل التوقيع)]({{< ref-fallback "library/reproducibility-and-security" >}}); لا يشمل macOS | ❓ لم يتم التحقق |
| تحقق مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ لم يتم التحقق |
{ .table .table-striped .align-middle }

</div>

[عرض جميع مقارنات المحافظ]({{< ref-fallback "library/wallet-comparisons" >}})
