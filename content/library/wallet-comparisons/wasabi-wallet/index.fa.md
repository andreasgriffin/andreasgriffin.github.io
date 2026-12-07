---
title: "مقایسه Bitcoin-Safe و Wasabi Wallet"
description: "Bitcoin-Safe و Wasabi Wallet را از نظر راه‌اندازی کیف پول، امنیت و قابلیت‌های پشتیبانی‌شده مقایسه کنید."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| ویژگی | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| راه‌اندازی تک‌امضایی | ✅ [راهنمای راه‌اندازی]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ راه‌اندازی کیف پول و سخت‌افزار |
| راه‌اندازی و آزمون چندامضایی | ✅ [آزمون‌های دریافت و ارسال به خود]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ چندامضایی بومی ندارد |
| نگهداری کلید | ✅ [دستگاه امضای سخت‌افزاری]({{< ref-fallback "library/hardware-signer-only" >}}) در شبکه اصلی لازم است | 🟡 برای CoinJoin به سخت‌افزار یا کلیدهای داغ نیاز است |
| پشتیبانی سخت‌افزاری | ✅ [چندین سازنده]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); فقط USB |
| PDF پشتیبان‌گیری چندامضایی | ✅ [توصیف‌گر قابل چاپ]({{< ref-fallback "library/pdf-export" >}}) | — چندامضایی بومی ندارد |
| همگام‌سازی خصوصی | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}); بدون درخواست به Electrum | ✅ [فیلترهای فشرده](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| همگام‌سازی خصوصی به‌صورت پیش‌فرض | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ فیلترهای فشرده |
| CoinJoin | ❌ شامل نمی‌شود | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin با کلید سخت‌افزاری | — CoinJoin ندارد | ❌ [کلیدهای داغ لازم است](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| افزونه‌ها | ✅ [افزونه‌ها]({{< ref-fallback "plugins" >}}) | ❓ مستند نشده |
| متن‌باز | ✅ [متن‌باز](https://github.com/andreasgriffin/bitcoin-safe) | ✅ متن‌باز |
| نسخه‌های امضاشده | ✅ [نسخه‌های امضاشده]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ راستی‌آزمایی نشده |
| ساخت‌های بازتولیدپذیر | 🟡 [Linux؛ Windows (امضا حذف شده است)؛ macOS پوشش داده نشده]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [دستورالعمل‌های ساخت](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| راستی‌آزمایی مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): نتایج متفاوت |
{ .table .table-striped .align-middle }

</div>

[مشاهده همه مقایسه‌های کیف پول]({{< ref-fallback "library/wallet-comparisons" >}})
