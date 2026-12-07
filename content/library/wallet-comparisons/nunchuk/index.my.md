---
title: "Bitcoin-Safe နှင့် Nunchuk နှိုင်းယှဉ်ချက်"
description: "Wallet တပ်ဆင်သတ်မှတ်မှု၊ လုံခြုံရေးနှင့် ပံ့ပိုးထားသော လုပ်ဆောင်ချက်များအရ Bitcoin-Safe နှင့် Nunchuk ကို နှိုင်းယှဉ်ပါ။"
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| လုပ်ဆောင်ချက် | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| တစ်ခုတည်းသော လက်မှတ်စနစ် တပ်ဆင်ခြင်း | ✅ [တပ်ဆင်မှု လမ်းညွှန်]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Wallet တပ်ဆင်သတ်မှတ်ခြင်း |
| Multisig တပ်ဆင်ခြင်းနှင့် စမ်းသပ်မှုများ | ✅ [လက်ခံခြင်းနှင့် ကိုယ့်ထံသို့ ပြန်ပို့ခြင်း စမ်းသပ်မှုများ]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Multisig တပ်ဆင်ခြင်း](https://resources.nunchuk.io/getting-started/multidevicemultisig/); စမ်းသပ်မှုများကို အတည်မပြုရသေးပါ |
| သော့သိမ်းဆည်းမှု | ✅ [hardware signer]({{< ref-fallback "library/hardware-signer-only" >}}) Mainnet တွင် လိုအပ်သည် | 🟡 Hardware သို့မဟုတ် software သော့များ |
| Hardware ပံ့ပိုးမှု | ✅ [ထုတ်လုပ်သူများစွာ]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [နည်းလမ်းများစွာ](https://nunchuk.io/learn/multi-vendor-multisig-guide); စက်ပစ္စည်းအလိုက် ကွဲပြားသည် |
| Multisig အရန်သိမ်းဆည်းမှု PDF | ✅ [ပုံနှိပ်နိုင်သော descriptor]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [ဖွဲ့စည်းပုံကို ထုတ်ယူခြင်း](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ မူရင်း policy မရှိပါ | 🟡 [On-chain အမွေဆက်ခံမှု](https://nunchuk.io/en/faq) |
| ပူးတွဲလက်မှတ်ရေးထိုးသူများ ပူးပေါင်းဆောင်ရွက်မှု | ✅ [Sync နှင့် Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [အက်ပ်အတွင်း စကားပြောခန်း](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| သီးသန့် Sync | ✅ [Compact filters]({{< ref-fallback "library/compact-block-filters" >}}); Electrum query များ မရှိပါ | 🟡 [Electrum မှတစ်ဆင့် ကိုယ်ပိုင် node](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| မူလသတ်မှတ်ချက်အရ သီးသန့် Sync | ✅ [Compact filters]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ အတည်မပြုရသေးပါ |
| အကူအညီပေးသည့် Multisig | ❌ အကူအညီဝန်ဆောင်မှု မရှိပါ; [ပုံနှိပ်နိုင်သော ခြုံငုံသုံးသပ်ချက်]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [အခကြေးငွေပေးရသော အကူအညီအစီအစဉ်များ](https://nunchuk.io/en/faq); အခမဲ့ ကိုယ်တိုင်စီမံခန့်ခွဲနိုင်သော ရွေးချယ်မှု |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ မှတ်တမ်းတင်ဖော်ပြထားခြင်း မရှိပါ |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open source](https://github.com/nunchuk-io/nunchuk-desktop) |
| လက်မှတ်ရေးထိုးထားသော ထုတ်ဝေမှုများ | ✅ [လက်မှတ်ရေးထိုးထားသော ထုတ်ဝေမှုများ]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [လက်မှတ်ရေးထိုးထားသော checksum များ](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| ပြန်လည်တည်ဆောက်နိုင်သော build များ | 🟡 [Linux; Windows (လက်မှတ်ကို ဖယ်ရှားထားသည်)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS မပါဝင်ပါ | 🟡 [Linux လမ်းညွှန်ချက်များ](https://github.com/nunchuk-io/nunchuk-desktop) |
| လွတ်လပ်သော အတည်ပြုစစ်ဆေးမှု | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): ရလဒ်များ မတူညီပါ |
{ .table .table-striped .align-middle }

</div>

[Wallet နှိုင်းယှဉ်ချက်အားလုံးကို ကြည့်ရန်]({{< ref-fallback "library/wallet-comparisons" >}})
