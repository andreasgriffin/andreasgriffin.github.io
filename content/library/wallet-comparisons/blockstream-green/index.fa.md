---
title: "مقایسه Bitcoin-Safe و Blockstream Green"
description: "Bitcoin-Safe و Blockstream Green را از نظر راه‌اندازی کیف پول، امنیت و قابلیت‌های پشتیبانی‌شده مقایسه کنید."
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| ویژگی | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} اپلیکیشن Blockstream |
| --- | --- | --- |
| راه‌اندازی تک‌امضایی | ✅ [راهنمای راه‌اندازی]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ راه‌اندازی کیف پول و Jade |
| راه‌اندازی چندامضایی و آزمایش‌ها | ✅ [آزمایش‌های دریافت و ارسال به خود]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [راه‌اندازی احراز هویت دومرحله‌ای (2FA)](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account)؛ آزمایش‌ها تأیید نشده‌اند |
| ذخیره‌سازی کلید | ✅ [دستگاه امضاکننده سخت‌افزاری]({{< ref-fallback "library/hardware-signer-only" >}}) در شبکه اصلی الزامی است | 🟡 کلیدهای Jade یا نرم‌افزاری |
| پشتیبانی سخت‌افزاری | ✅ [چندین سازنده]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade؛ بسته به پلتفرم متفاوت است |
| فایل PDF پشتیبان چندامضایی | ✅ [توصیف‌گر قابل چاپ]({{< ref-fallback "library/pdf-export" >}}) | 🟡 بسته به نوع حساب |
| همگام‌سازی خصوصی | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}})؛ بدون درخواست به Electrum | 🟡 [سرور Electrum اختصاصی](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) برای تک‌امضایی |
| همگام‌سازی خصوصی به‌صورت پیش‌فرض | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ نیازمند پیکربندی |
| افزونه‌ها | ✅ [افزونه‌ها]({{< ref-fallback "plugins" >}}) | ❓ مستند نشده |
| متن‌باز | ✅ [متن‌باز](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [متن‌باز](https://github.com/Blockstream/green_qt) |
| نسخه‌های امضاشده | ✅ [نسخه‌های امضاشده]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ تأیید نشده |
| ساخت‌های بازتولیدپذیر | 🟡 [Linux؛ Windows (امضا حذف شده است)]({{< ref-fallback "library/reproducibility-and-security" >}})؛ macOS پوشش داده نشده است | ❌ برخی ساخت‌های Linux متفاوت‌اند |
| راستی‌آزمایی مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[مشاهده همه مقایسه‌های کیف پول]({{< ref-fallback "library/wallet-comparisons" >}})
