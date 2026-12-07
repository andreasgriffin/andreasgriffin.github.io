---
title: "مقارنة بين Bitcoin-Safe وSparrow Wallet"
description: "قارن بين Bitcoin-Safe وSparrow Wallet من حيث إعداد المحفظة والأمان والميزات المدعومة."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| الميزة | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| إعداد التوقيع الأحادي | ✅ [معالج الإعداد]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [إعداد المحفظة](https://sparrowwallet.com/docs/quick-start.html) |
| إعداد التوقيع المتعدد والاختبارات | ✅ [اختبارات الاستلام والإرسال إلى النفس]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [إعداد المحفظة](https://sparrowwallet.com/features/); الاختبارات غير متحقق منها |
| الأجهزة والتوقيع المتعدد | ✅ [الأجهزة والتوقيع المتعدد]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ الأجهزة والتوقيع المتعدد |
| تخزين المفاتيح | ✅ [جهاز توقيع للأجهزة]({{< ref-fallback "library/hardware-signer-only" >}}) يلزم جهاز توقيع للأجهزة على الشبكة الرئيسية | 🟡 مفاتيح للأجهزة أو للبرمجيات |
| ملف PDF لنسخة احتياطية للتوقيع المتعدد | ✅ [واصف قابل للطباعة]({{< ref-fallback "library/pdf-export" >}}) | ✅ واصف قابل للطباعة |
| المشاركة مع الموقّعين المشاركين | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 مشاركة ملفات PSBT بشكل منفصل |
| البحث في المحافظ المفتوحة | ✅ [البحث في المحافظ المفتوحة]({{< ref-fallback "library/search" >}}) | ✅ [البحث في المحافظ المفتوحة](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| تحليل المعاملات | ✅ التحكم في العملات, [تدفق الأموال]({{< ref-fallback "library/money-flow-diagram" >}}) و [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ التحكم في العملات و محرر المعاملات |
| الإضافات | ✅ [الإضافات]({{< ref-fallback "plugins" >}}) | ❌ الميزات المدمجة فقط |
| مزامنة خاصة | ✅ [مرشحات مضغوطة]({{< ref-fallback "library/compact-block-filters" >}}); لا توجد استعلامات Electrum | 🟡 Bitcoin Core أو Electrum الخاص بك |
| مزامنة خاصة افتراضيًا | ✅ [مرشحات مضغوطة]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [خادم عام](https://sparrowwallet.com/docs/quick-start.html); العقدة الخاصة اختيارية |
| دعم العقدة الخاصة | 🟡 [نظير أو خادم خاص بك]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core أو Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| التحقق بواسطة عقدة كاملة | 🟡 تتحقق العقدة الخاصة بك؛ أما المرشحات فلا تفعل ذلك | ✅ عبر عقدة Bitcoin Core الخاصة بك |
| مفتوح المصدر | ✅ [مفتوح المصدر](https://github.com/andreasgriffin/bitcoin-safe) | ✅ مفتوح المصدر |
| إصدارات موقّعة | ✅ [إصدارات موقّعة]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [بيان موقّع](https://sparrowwallet.com/download/) |
| إصدارات قابلة لإعادة الإنتاج | 🟡 [Linux؛ Windows (أُزيل التوقيع)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS غير مشمول | 🟡 [ملفات ثنائية](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); قبل التغليف |
| تحقق مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ عرض جميع مقارنات المحافظ]({{< ref-fallback "library/wallet-comparisons" >}})
