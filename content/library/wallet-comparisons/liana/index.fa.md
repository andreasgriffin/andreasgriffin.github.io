---
title: "Bitcoin-Safe vs Liana"
description: "Bitcoin-Safe و Liana را از نظر راه‌اندازی کیف پول، امنیت و قابلیت‌های پشتیبانی‌شده مقایسه کنید."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| ویژگی | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| راه‌اندازی تک‌امضایی | ✅ [راهنمای راه‌اندازی]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ راه‌اندازی کیف پول |
| راه‌اندازی چندامضایی و آزمون‌ها | ✅ [آزمون‌های دریافت و ارسال به خود]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 راه‌اندازی سیاست؛ آزمون‌ها تأیید نشده‌اند |
| ذخیره‌سازی کلید | ✅ [دستگاه امضای سخت‌افزاری]({{< ref-fallback "library/hardware-signer-only" >}}) در شبکه اصلی الزامی است | 🟡 کلیدهای سخت‌افزاری یا نرم‌افزاری |
| پشتیبانی از سخت‌افزار | ✅ [چندین سازنده]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 دستگاه‌های سازگار با Miniscript |
| PDF پشتیبان چندامضایی | ✅ [توصیف‌گر قابل چاپ]({{< ref-fallback "library/pdf-export" >}}) | 🟡 فایل توصیف‌گر رمزگذاری‌شده |
| Miniscript | ❌ بدون سیاست‌های بومی | ✅ [سیاست‌های خرج‌کرد](https://lianawallet.com/) |
| بازیابی با قفل زمانی | ❌ فقط نمای کلی ارث‌بری | ✅ مسیرهای بازیابی |
| همگام‌سازی خصوصی | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}); بدون درخواست‌های Electrum | 🟡 گره خودتان؛ سایر بک‌اندها اختیاری‌اند |
| همگام‌سازی خصوصی به‌طور پیش‌فرض | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ تأیید نشده |
| افزونه‌ها | ✅ [افزونه‌ها]({{< ref-fallback "plugins" >}}) | ❓ مستند نشده است |
| متن‌باز | ✅ [متن‌باز](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [متن‌باز](https://github.com/wizardsardine/liana) |
| نسخه‌های امضاشده | ✅ [نسخه‌های امضاشده]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [چک‌سام‌های امضاشده](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| ساخت‌های بازتولیدپذیر | 🟡 [Linux؛ Windows (امضا حذف شده)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS پوشش داده نشده | 🟡 [ساخت‌های Linux](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Windows و macOS بدون امضا |
| راستی‌آزمایی مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[مشاهده همه مقایسه‌های کیف پول]({{< ref-fallback "library/wallet-comparisons" >}})
