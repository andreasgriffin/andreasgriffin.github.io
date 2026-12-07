---
title: "مقایسه Bitcoin-Safe و Nunchuk"
description: "Bitcoin-Safe و Nunchuk را از نظر راه‌اندازی کیف پول، امنیت و قابلیت‌های پشتیبانی‌شده مقایسه کنید."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| ویژگی | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| راه‌اندازی تک‌امضایی | ✅ [راهنمای راه‌اندازی]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ راه‌اندازی کیف پول |
| راه‌اندازی چندامضایی و آزمون‌ها | ✅ [آزمون‌های دریافت و ارسال به خود]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [راه‌اندازی چندامضایی](https://resources.nunchuk.io/getting-started/multidevicemultisig/); آزمون‌ها تأیید نشده‌اند |
| نگهداری کلید | ✅ [امضاکننده سخت‌افزاری]({{< ref-fallback "library/hardware-signer-only" >}}) در شبکه اصلی الزامی است | 🟡 کلیدهای سخت‌افزاری یا نرم‌افزاری |
| پشتیبانی سخت‌افزاری | ✅ [چندین سازنده]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [چندین روش](https://nunchuk.io/learn/multi-vendor-multisig-guide); بسته به دستگاه متفاوت است |
| PDF پشتیبان‌گیری چندامضایی | ✅ [توصیف‌گر قابل چاپ]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [خروجی گرفتن از پیکربندی](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ بدون سیاست‌های بومی | 🟡 [ارث‌بری درون‌زنجیره‌ای](https://nunchuk.io/en/faq) |
| همکاری هم‌امضاکنندگان | ✅ [همگام‌سازی و گفتگو]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [گفتگوی درون‌برنامه‌ای](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| همگام‌سازی خصوصی | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}); بدون درخواست Electrum | 🟡 [گره اختصاصی از طریق Electrum](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| همگام‌سازی خصوصی به‌صورت پیش‌فرض | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ تأیید نشده |
| چندامضایی با پشتیبانی | ❌ بدون سرویس پشتیبانی; [نمای کلی قابل چاپ]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [طرح‌های پشتیبانی پولی](https://nunchuk.io/en/faq); گزینه رایگان با مدیریت شخصی |
| افزونه‌ها | ✅ [افزونه‌ها]({{< ref-fallback "plugins" >}}) | ❓ مستند نشده |
| متن‌باز | ✅ [متن‌باز](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [متن‌باز](https://github.com/nunchuk-io/nunchuk-desktop) |
| انتشارهای امضاشده | ✅ [انتشارهای امضاشده]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [چک‌سام‌های امضاشده](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| ساخت‌های بازتولیدپذیر | 🟡 [Linux؛ Windows (امضا حذف شده است)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS پوشش داده نشده است | 🟡 [دستورالعمل‌های Linux](https://github.com/nunchuk-io/nunchuk-desktop) |
| راستی‌آزمایی مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): نتایج متفاوت |
{ .table .table-striped .align-middle }

</div>

[مشاهده همه مقایسه‌های کیف پول]({{< ref-fallback "library/wallet-comparisons" >}})
