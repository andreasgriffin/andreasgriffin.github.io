---
title: "مقایسه Bitcoin-Safe و BitBoxApp"
description: "Bitcoin-Safe و BitBoxApp را از نظر راه‌اندازی کیف پول، امنیت و قابلیت‌های پشتیبانی‌شده مقایسه کنید."
draft: false
logo_url: "https://bitbox.swiss/assets/favicons/favicon-196-be2bf1dec26f852b949102c2bac31743.png"
logo_name: "BitBox"
---

# {{< page-title >}}

<div class="table-responsive">

| ویژگی | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BitBoxApp |
| --- | --- | --- |
| راه‌اندازی تک‌امضایی | ✅ [راهنمای راه‌اندازی]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ راهنمایی درون‌برنامه‌ای |
| راه‌اندازی و آزمایش چندامضایی | ✅ [آزمایش‌های دریافت و ارسال به خود]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 نیازمند برنامهٔ شخص ثالث |
| ذخیره‌سازی کلید | ✅ [امضاکنندهٔ سخت‌افزاری]({{< ref-fallback "library/hardware-signer-only" >}}) در شبکهٔ اصلی الزامی است | ✅ کلیدها روی BitBox |
| پشتیبانی سخت‌افزاری | ✅ [چندین سازنده]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 دستگاه‌های BitBox |
| PDF پشتیبان چندامضایی | ✅ [توصیف‌گر قابل چاپ]({{< ref-fallback "library/pdf-export" >}}) | — نیازمند برنامهٔ شخص ثالث |
| همگام‌سازی خصوصی | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}); بدون درخواست‌های Electrum | 🟡 [سرور Electrum خودتان](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing); سرورهای دیگر را حذف کنید |
| همگام‌سازی خصوصی به‌طور پیش‌فرض | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [سرورهای BitBox](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing) |
| افزونه‌ها | ✅ [افزونه‌ها]({{< ref-fallback "plugins" >}}) | ❓ مستند نشده |
| متن‌باز | ✅ [متن‌باز](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [متن‌باز](https://bitbox.swiss/bitbox02/security-features/) |
| نسخه‌های امضاشده | ✅ [نسخه‌های امضاشده]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ تأیید نشده |
| ساخت‌های بازتولیدپذیر | 🟡 [Linux؛ Windows (امضا حذف شده)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS پوشش داده نشده است | ❓ تأیید نشده |
| راستی‌آزمایی مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ تأیید نشده |
{ .table .table-striped .align-middle }

</div>

[مشاهدهٔ همهٔ مقایسه‌های کیف پول]({{< ref-fallback "library/wallet-comparisons" >}})
