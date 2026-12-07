---
title: "Bitcoin-Safe vs BlueWallet"
description: "Bitcoin-Safe و BlueWallet را از نظر راه‌اندازی کیف پول، امنیت و قابلیت‌های پشتیبانی‌شده مقایسه کنید."
draft: false
logo_url: "https://bluewallet.io/uploads/favicon.png"
logo_name: "BlueWallet"
---

# {{< page-title >}}

<div class="table-responsive">

| ویژگی | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BlueWallet |
| --- | --- | --- |
| راه‌اندازی تک‌امضایی | ✅ [راهنمای راه‌اندازی]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ راه‌اندازی کیف پول |
| راه‌اندازی چندامضایی و آزمون‌ها | ✅ [آزمون‌های دریافت و ارسال به خود]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [راه‌اندازی Vault](https://bluewallet.io/docs/multisig-wallet/); آزمون‌ها تأیید نشده‌اند |
| ذخیره‌سازی کلید | ✅ [دستگاه امضای سخت‌افزاری]({{< ref-fallback "library/hardware-signer-only" >}}) در شبکه اصلی الزامی است | 🟡 کلیدهای نرم‌افزاری یا سخت‌افزاری |
| پشتیبانی از سخت‌افزار | ✅ [چندین سازنده]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [امضاکننده‌های PSBT](https://bluewallet.io/docs/multisig-wallet/) |
| PDF پشتیبان چندامضایی | ✅ [توصیف‌گر قابل چاپ]({{< ref-fallback "library/pdf-export" >}}) | 🟡 نسخه‌های پشتیبان Vault و فقط‌نمایش |
| همگام‌سازی خصوصی | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}); بدون درخواست به Electrum | 🟡 [سرور Electrum اختصاصی](https://bluewallet.io/desktop-bitcoin-wallet/) |
| همگام‌سازی خصوصی به‌صورت پیش‌فرض | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ تأیید نشده |
| افزونه‌ها | ✅ [افزونه‌ها]({{< ref-fallback "plugins" >}}) | ❓ مستند نشده |
| متن‌باز | ✅ [متن‌باز](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [متن‌باز](https://github.com/BlueWallet/BlueWallet) |
| نسخه‌های امضاشده | ✅ [نسخه‌های امضاشده]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ تأیید نشده |
| ساخت‌های بازتولیدپذیر | 🟡 [Linux؛ Windows (امضا حذف شده است)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS پوشش داده نشده است | 🟡 Android: بسته به منبع متفاوت است |
| تأیید مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/mobile/io.bluewallet.bluewallet/): نتایج متفاوت |
{ .table .table-striped .align-middle }

</div>

[مشاهده همه مقایسه‌های کیف پول]({{< ref-fallback "library/wallet-comparisons" >}})

