---
title: "مقایسه Bitcoin-Safe و Sparrow Wallet"
description: "Bitcoin-Safe و Sparrow Wallet را از نظر راه‌اندازی کیف پول، امنیت و قابلیت‌های پشتیبانی‌شده مقایسه کنید."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| ویژگی | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| راه‌اندازی تک‌امضایی | ✅ [راهنمای راه‌اندازی]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [راه‌اندازی کیف پول](https://sparrowwallet.com/docs/quick-start.html) |
| راه‌اندازی و آزمون چندامضایی | ✅ [آزمون‌های دریافت و ارسال به خود]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [راه‌اندازی کیف پول](https://sparrowwallet.com/features/); آزمون‌ها تأیید نشده‌اند |
| سخت‌افزار و چندامضایی | ✅ [سخت‌افزار و چندامضایی]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ سخت‌افزار و چندامضایی |
| ذخیره‌سازی کلید | ✅ [امضاکننده سخت‌افزاری]({{< ref-fallback "library/hardware-signer-only" >}}) در شبکه اصلی، امضاکننده سخت‌افزاری الزامی است | 🟡 کلیدهای سخت‌افزاری یا نرم‌افزاری |
| PDF پشتیبان چندامضایی | ✅ [توصیف‌گر قابل چاپ]({{< ref-fallback "library/pdf-export" >}}) | ✅ توصیف‌گر قابل چاپ |
| اشتراک‌گذاری با هم‌امضاکنندگان | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 اشتراک‌گذاری جداگانه فایل‌های PSBT |
| جست‌وجوی کیف پول‌های باز | ✅ [جست‌وجوی کیف پول‌های باز]({{< ref-fallback "library/search" >}}) | ✅ [جست‌وجوی کیف پول‌های باز](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| تحلیل تراکنش | ✅ کنترل کوین, [جریان پول]({{< ref-fallback "library/money-flow-diagram" >}}) و [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ کنترل کوین و ویرایشگر تراکنش |
| افزونه‌ها | ✅ [افزونه‌ها]({{< ref-fallback "plugins" >}}) | ❌ فقط قابلیت‌های داخلی |
| همگام‌سازی خصوصی | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}); بدون درخواست به Electrum | 🟡 Bitcoin Core یا Electrum اختصاصی |
| همگام‌سازی خصوصی به‌صورت پیش‌فرض | ✅ [فیلترهای فشرده]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [سرور عمومی](https://sparrowwallet.com/docs/quick-start.html); گره اختصاصی اختیاری |
| پشتیبانی از گره اختصاصی | 🟡 [همتا یا سرور اختصاصی]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core یا Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| اعتبارسنجی با فول‌نود | 🟡 گره اختصاصی اعتبارسنجی می‌کند؛ فیلترها این کار را نمی‌کنند | ✅ از طریق گره Bitcoin Core اختصاصی |
| متن‌باز | ✅ [متن‌باز](https://github.com/andreasgriffin/bitcoin-safe) | ✅ متن‌باز |
| نسخه‌های امضاشده | ✅ [نسخه‌های امضاشده]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [مانیفست امضاشده](https://sparrowwallet.com/download/) |
| ساخت‌های بازتولیدپذیر | 🟡 [Linux؛ Windows (امضا حذف شده است)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS پوشش داده نشده است | 🟡 [فایل‌های باینری](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); پیش از بسته‌بندی |
| راستی‌آزمایی مستقل | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ مشاهده همه مقایسه‌های کیف پول]({{< ref-fallback "library/wallet-comparisons" >}})
