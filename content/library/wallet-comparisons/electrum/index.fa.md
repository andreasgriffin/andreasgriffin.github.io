---
title: "مقایسهٔ Bitcoin-Safe و Electrum"
description: "Bitcoin-Safe و Electrum را از نظر راه‌اندازی کیف پول، امنیت و قابلیت‌های پشتیبانی‌شده مقایسه کنید."
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| ویژگی | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| راه‌اندازی تک‌امضایی | ✅ [راهنمای راه‌اندازی]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ راهنمای کیف پول |
| راه‌اندازی چندامضایی و آزمون‌ها | ✅ [آزمون‌های دریافت و ارسال به خود]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [راه‌اندازی دستی](https://electrum.readthedocs.io/en/latest/multisig.html): یک کیف پول برای هر امضاکننده؛ کلیدهای عمومی را مبادله کنید |
| سخت‌افزار و چندامضایی | ✅ [سخت‌افزار و چندامضایی]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ سخت‌افزار و چندامضایی |
| نگهداری کلید | ✅ [دستگاه امضای سخت‌افزاری]({{< ref-fallback "library/hardware-signer-only" >}}) در شبکه اصلی الزامی است | 🟡 کلیدهای سخت‌افزاری یا نرم‌افزاری |
| پرداخت‌های Lightning | ❌ فقط درون‌زنجیره‌ای | ✅ Lightning |
| اشتراک‌گذاری میان هم‌امضاکنندگان | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ افزونه‌های هم‌امضاکنندگان |
| همگام‌سازی برچسب‌ها | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ افزونهٔ LabelSync |
| افزونه‌ها | ✅ [افزونه‌ها]({{< ref-fallback "plugins" >}}) | ✅ [افزونه‌ها](https://plugins.electrum.org/) |
| همگام‌سازی خصوصی | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}); بدون پرس‌وجو از Electrum | 🟡 سرور Electrum اختصاصی |
| همگام‌سازی خصوصی به‌صورت پیش‌فرض | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 سرور عمومی به‌صورت پیش‌فرض |
| متن‌باز | ✅ [متن‌باز](https://github.com/andreasgriffin/bitcoin-safe) | ✅ متن‌باز |
| نسخه‌های امضاشده | ✅ [نسخه‌های امضاشده]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [امضاشده](https://electrum.org/download.html) |
| ساخت‌های بازتولیدپذیر | 🟡 [Linux؛ Windows (امضا حذف شده است)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS پوشش داده نشده | ✅ [ساخت‌های انتشار](https://electrum.org/download.html) |
| راستی‌آزمایی مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[مشاهدهٔ همهٔ مقایسه‌های کیف پول]({{< ref-fallback "library/wallet-comparisons" >}})
