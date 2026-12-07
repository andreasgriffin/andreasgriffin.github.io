---
title: "مقایسهٔ Bitcoin-Safe و Trezor Suite"
description: "Bitcoin-Safe و Trezor Suite را از نظر راه‌اندازی کیف پول، امنیت و قابلیت‌های پشتیبانی‌شده مقایسه کنید."
draft: false
logo_url: "https://trezor.io/favicon/android-chrome-512x512.png"
logo_name: "Trezor"
---

# {{< page-title >}}

<div class="table-responsive">

| ویژگی | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Trezor Suite |
| --- | --- | --- |
| راه‌اندازی تک‌امضایی | ✅ [راهنمای راه‌اندازی]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ راه‌اندازی دستگاه و حساب |
| راه‌اندازی و آزمایش چندامضایی | ✅ [آزمایش دریافت و ارسال به خود]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 نیازمند برنامهٔ شخص ثالث |
| ذخیره‌سازی کلید | ✅ [امضاکنندهٔ سخت‌افزاری]({{< ref-fallback "library/hardware-signer-only" >}}) در شبکهٔ اصلی الزامی است | ✅ کلیدها در Trezor |
| پشتیبانی از سخت‌افزار | ✅ [چندین سازنده]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 دستگاه‌های Trezor |
| PDF پشتیبان‌گیری چندامضایی | ✅ [توصیف‌گر قابل چاپ]({{< ref-fallback "library/pdf-export" >}}) | — نیازمند برنامهٔ شخص ثالث |
| همگام‌سازی خصوصی | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}); بدون درخواست به Electrum | 🟡 [Electrum یا Blockbook خودتان](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) |
| همگام‌سازی خصوصی به‌صورت پیش‌فرض | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [سرورهای Trezor](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) |
| افزونه‌ها | ✅ [افزونه‌ها]({{< ref-fallback "plugins" >}}) | ❓ مستند نشده |
| متن‌باز | ✅ [متن‌باز](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [کد منبع در دسترس است](https://github.com/trezor/trezor-suite) |
| نسخه‌های امضاشده | ✅ [نسخه‌های امضاشده]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ تأیید نشده |
| ساخت‌های بازتولیدپذیر | 🟡 [Linux؛ Windows (امضا حذف شده است)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS پوشش داده نشده است | ❓ تأیید نشده |
| راستی‌آزمایی مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ تأیید نشده |
{ .table .table-striped .align-middle }

</div>

[مشاهدهٔ همهٔ مقایسه‌های کیف پول]({{< ref-fallback "library/wallet-comparisons" >}})
