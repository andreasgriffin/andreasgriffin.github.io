---
title: "مقارنة بين Bitcoin-Safe وBlockstream Green"
description: "قارن بين Bitcoin-Safe وBlockstream Green من حيث إعداد المحفظة والأمان والميزات المدعومة."
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| الميزة | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} تطبيق Blockstream |
| --- | --- | --- |
| إعداد التوقيع الأحادي | ✅ [معالج الإعداد]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ إعداد المحفظة وJade |
| إعداد التوقيع المتعدد والاختبارات | ✅ [اختبارات الاستلام والإرسال إلى نفسك]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [إعداد المصادقة الثنائية (2FA)](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account)؛ الاختبارات غير مؤكدة |
| تخزين المفاتيح | ✅ [جهاز توقيع مادي]({{< ref-fallback "library/hardware-signer-only" >}}) مطلوب على الشبكة الرئيسية | 🟡 مفاتيح Jade أو مفاتيح برمجية |
| دعم الأجهزة | ✅ [عدة شركات مصنّعة]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade؛ يختلف حسب المنصة |
| ملف PDF للنسخ الاحتياطي متعدد التوقيعات | ✅ [واصف قابل للطباعة]({{< ref-fallback "library/pdf-export" >}}) | 🟡 يعتمد على نوع الحساب |
| مزامنة خاصة | ✅ [مرشحات مضغوطة]({{< ref-fallback "library/compact-block-filters" >}})؛ دون استعلامات Electrum | 🟡 [خادم Electrum خاص](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) للتوقيع الأحادي |
| المزامنة الخاصة افتراضيًا | ✅ [مرشحات مضغوطة]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ يتطلب الإعداد |
| الإضافات | ✅ [الإضافات]({{< ref-fallback "plugins" >}}) | ❓ غير موثّق |
| مفتوح المصدر | ✅ [مفتوح المصدر](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [مفتوح المصدر](https://github.com/Blockstream/green_qt) |
| إصدارات موقّعة | ✅ [إصدارات موقّعة]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ لم يتم التحقق منه |
| إصدارات بناء قابلة لإعادة الإنتاج | 🟡 [Linux؛ Windows (أزيل التوقيع)]({{< ref-fallback "library/reproducibility-and-security" >}})؛ لا يشمل macOS | ❌ تختلف بعض إصدارات Linux |
| تحقق مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[عرض جميع مقارنات المحافظ]({{< ref-fallback "library/wallet-comparisons" >}})
