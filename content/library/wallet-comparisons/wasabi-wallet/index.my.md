---
title: "Bitcoin-Safe နှင့် Wasabi Wallet နှိုင်းယှဉ်ချက်"
description: "ပိုက်ဆံအိတ် စတင်သတ်မှတ်မှု၊ လုံခြုံရေးနှင့် ပံ့ပိုးထားသော လုပ်ဆောင်ချက်များအရ Bitcoin-Safe နှင့် Wasabi Wallet ကို နှိုင်းယှဉ်ပါ။"
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| လုပ်ဆောင်ချက် | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| တစ်ခုတည်းသော လက်မှတ်စနစ် စတင်သတ်မှတ်မှု | ✅ [စတင်သတ်မှတ်မှု လမ်းညွှန်]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ ပိုက်ဆံအိတ်နှင့် ဟာ့ဒ်ဝဲ စတင်သတ်မှတ်မှု |
| လက်မှတ်များစွာ စနစ် စတင်သတ်မှတ်မှုနှင့် စမ်းသပ်မှုများ | ✅ [လက်ခံခြင်းနှင့် ကိုယ်တိုင်ပြန်ပို့ခြင်း စမ်းသပ်မှုများ]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ မူလပါဝင်သော လက်မှတ်များစွာ စနစ် မရှိပါ |
| သော့သိမ်းဆည်းမှု | ✅ [ဟာ့ဒ်ဝဲ လက်မှတ်ထိုးကိရိယာ]({{< ref-fallback "library/hardware-signer-only" >}}) mainnet တွင် လိုအပ်သည် | 🟡 CoinJoin အတွက် ဟာ့ဒ်ဝဲ သို့မဟုတ် hot key များ |
| ဟာ့ဒ်ဝဲ ပံ့ပိုးမှု | ✅ [ထုတ်လုပ်သူ အများအပြား]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); USB သာ |
| လက်မှတ်များစွာ စနစ် အရန်သိမ်း PDF | ✅ [ပုံနှိပ်နိုင်သော descriptor]({{< ref-fallback "library/pdf-export" >}}) | — မူလပါဝင်သော လက်မှတ်များစွာ စနစ် မရှိပါ |
| ကိုယ်ရေးလုံခြုံသော ထပ်တူပြုမှု | ✅ [ကျစ်လျစ်သော filter များ]({{< ref-fallback "library/compact-block-filters" >}}); Electrum query မရှိပါ | ✅ [ကျစ်လျစ်သော filter များ](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| မူလသတ်မှတ်ချက်အဖြစ် ကိုယ်ရေးလုံခြုံသော ထပ်တူပြုမှု | ✅ [ကျစ်လျစ်သော filter များ]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ ကျစ်လျစ်သော filter များ |
| CoinJoin | ❌ မပါဝင်ပါ | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| ဟာ့ဒ်ဝဲသော့ဖြင့် CoinJoin | — CoinJoin မပါဝင်ပါ | ❌ [hot key များ လိုအပ်သည်](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| ပလပ်အင်များ | ✅ [ပလပ်အင်များ]({{< ref-fallback "plugins" >}}) | ❓ မှတ်တမ်းတင်မထားပါ |
| အရင်းအမြစ်ဖွင့် | ✅ [အရင်းအမြစ်ဖွင့်](https://github.com/andreasgriffin/bitcoin-safe) | ✅ အရင်းအမြစ်ဖွင့် |
| လက်မှတ်ရေးထိုးထားသော ထုတ်ဝေမှုများ | ✅ [လက်မှတ်ရေးထိုးထားသော ထုတ်ဝေမှုများ]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ အတည်မပြုရသေးပါ |
| ပြန်လည်တည်ဆောက်နိုင်သော build များ | 🟡 [Linux; Windows (လက်မှတ်ကို ဖယ်ရှားထားသည်); macOS မပါဝင်ပါ]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [Build လုပ်နည်း လမ်းညွှန်](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| လွတ်လပ်သော အတည်ပြုစစ်ဆေးမှု | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): ရလဒ်များ ကွဲပြားနေသည် |
{ .table .table-striped .align-middle }

</div>

[ပိုက်ဆံအိတ် နှိုင်းယှဉ်ချက်အားလုံးကို ကြည့်ရန်]({{< ref-fallback "library/wallet-comparisons" >}})
