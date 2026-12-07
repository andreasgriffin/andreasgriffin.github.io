---
title: "مقایسه Bitcoin-Safe و Ledger Wallet"
description: "Bitcoin-Safe و Ledger Wallet را از نظر راه‌اندازی کیف پول، امنیت و قابلیت‌های پشتیبانی‌شده مقایسه کنید."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| ویژگی | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| راه‌اندازی تک‌امضایی | ✅ [راهنمای راه‌اندازی]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ راه‌اندازی دستگاه و حساب |
| راه‌اندازی و آزمایش چندامضایی | ✅ [آزمایش‌های دریافت و ارسال به خود]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 نیازمند برنامهٔ شخص ثالث |
| ذخیره‌سازی کلید | ✅ [دستگاه امضای سخت‌افزاری]({{< ref-fallback "library/hardware-signer-only" >}}) در شبکهٔ اصلی الزامی است | ✅ کلیدها در Ledger |
| پشتیبانی از سخت‌افزار | ✅ [چندین سازنده]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 دستگاه‌های Ledger |
| فایل PDF پشتیبان چندامضایی | ✅ [توصیف‌گر قابل چاپ]({{< ref-fallback "library/pdf-export" >}}) | — نیازمند برنامهٔ شخص ثالث |
| همگام‌سازی خصوصی | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}); بدون درخواست به Electrum | ❌ [کاوشگرهای Ledger](https://support.ledger.com/article/360012207759-zd); [گرهٔ شخصی پشتیبانی نمی‌شود](https://support.ledger.com/article/360017551659-zd) |
| همگام‌سازی خصوصی به‌صورت پیش‌فرض | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [کاوشگرهای Ledger](https://support.ledger.com/article/360012207759-zd) |
| افزونه‌ها | ✅ [افزونه‌ها]({{< ref-fallback "plugins" >}}) | ❓ مستند نشده |
| متن‌باز | ✅ [متن‌باز](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [کد منبع در دسترس است](https://github.com/LedgerHQ/ledger-live); مجوز بررسی نشده است |
| انتشارهای امضاشده | ✅ [انتشارهای امضاشده]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ تأیید نشده |
| ساخت‌های بازتولیدپذیر | 🟡 [لینوکس؛ ویندوز (امضا حذف شده است)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS پوشش داده نشده است | ❓ تأیید نشده |
| راستی‌آزمایی مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ تأیید نشده |
{ .table .table-striped .align-middle }

</div>

[مشاهدهٔ همهٔ مقایسه‌های کیف پول]({{< ref-fallback "library/wallet-comparisons" >}})
