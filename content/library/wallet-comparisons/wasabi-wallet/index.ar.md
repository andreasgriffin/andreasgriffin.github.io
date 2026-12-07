---
title: "مقارنة بين Bitcoin-Safe وWasabi Wallet"
description: "قارن بين Bitcoin-Safe وWasabi Wallet من حيث إعداد المحفظة والأمان والميزات المدعومة."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| الميزة | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| إعداد التوقيع الفردي | ✅ [معالج الإعداد]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ إعداد المحفظة والأجهزة |
| إعداد التوقيع المتعدد واختباره | ✅ [اختبارات الاستلام والإرسال إلى النفس]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ لا يوجد توقيع متعدد مدمج |
| تخزين المفاتيح | ✅ [جهاز توقيع مادي]({{< ref-fallback "library/hardware-signer-only" >}}) مطلوب على الشبكة الرئيسية | 🟡 جهاز مادي أو مفاتيح ساخنة لـ CoinJoin |
| دعم الأجهزة | ✅ [عدة شركات مصنّعة]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); USB فقط |
| ملف PDF لنسخة احتياطية للتوقيع المتعدد | ✅ [وصف قابل للطباعة]({{< ref-fallback "library/pdf-export" >}}) | — لا يوجد توقيع متعدد مدمج |
| مزامنة خاصة | ✅ [مرشحات مضغوطة]({{< ref-fallback "library/compact-block-filters" >}}); لا توجد استعلامات Electrum | ✅ [مرشحات مضغوطة](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| مزامنة خاصة افتراضيًا | ✅ [مرشحات مضغوطة]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ مرشحات مضغوطة |
| CoinJoin | ❌ غير مضمن | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin باستخدام مفتاح جهاز | — لا يتوفر CoinJoin | ❌ [المفاتيح الساخنة مطلوبة](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| الإضافات | ✅ [الإضافات]({{< ref-fallback "plugins" >}}) | ❓ غير موثق |
| مفتوح المصدر | ✅ [مفتوح المصدر](https://github.com/andreasgriffin/bitcoin-safe) | ✅ مفتوح المصدر |
| إصدارات موقّعة | ✅ [إصدارات موقّعة]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ لم يتم التحقق |
| إصدارات بناء قابلة لإعادة الإنتاج | 🟡 [Linux؛ Windows (أزيل التوقيع)؛ لا يشمل macOS]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [تعليمات البناء](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| تحقق مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): نتائج متباينة |
{ .table .table-striped .align-middle }

</div>

[عرض جميع مقارنات المحافظ]({{< ref-fallback "library/wallet-comparisons" >}})
