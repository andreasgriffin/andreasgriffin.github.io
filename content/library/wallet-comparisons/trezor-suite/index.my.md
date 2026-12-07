---
title: "Bitcoin-Safe နှင့် Trezor Suite နှိုင်းယှဉ်ချက်"
description: "ဝေါလက်တပ်ဆင်မှု၊ လုံခြုံရေးနှင့် ပံ့ပိုးထားသော လုပ်ဆောင်ချက်များအရ Bitcoin-Safe နှင့် Trezor Suite ကို နှိုင်းယှဉ်ပါ။"
draft: false
logo_url: "https://trezor.io/favicon/android-chrome-512x512.png"
logo_name: "Trezor"
---

# {{< page-title >}}

<div class="table-responsive">

| လုပ်ဆောင်ချက် | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Trezor Suite |
| --- | --- | --- |
| လက်မှတ်တစ်ခုတည်းဖြင့် တပ်ဆင်ခြင်း | ✅ [တပ်ဆင်မှု လမ်းညွှန်]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ စက်နှင့် အကောင့် တပ်ဆင်ခြင်း |
| လက်မှတ်များစွာ တပ်ဆင်ခြင်းနှင့် စမ်းသပ်မှုများ | ✅ [လက်ခံခြင်းနှင့် ကိုယ့်ထံပြန်ပို့ခြင်း စမ်းသပ်မှုများ]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 ပြင်ပအက်ပ် လိုအပ်သည် |
| သော့သိမ်းဆည်းမှု | ✅ [ဟာ့ဒ်ဝဲ လက်မှတ်ထိုးကိရိယာ]({{< ref-fallback "library/hardware-signer-only" >}}) mainnet တွင် မဖြစ်မနေလိုအပ်သည် | ✅ Trezor ပေါ်ရှိ သော့များ |
| ဟာ့ဒ်ဝဲ ပံ့ပိုးမှု | ✅ [ထုတ်လုပ်သူ အများအပြား]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Trezor စက်များ |
| လက်မှတ်များစွာအတွက် အရန်သိမ်း PDF | ✅ [ပုံနှိပ်နိုင်သော descriptor]({{< ref-fallback "library/pdf-export" >}}) | — ပြင်ပအက်ပ် လိုအပ်သည် |
| သီးသန့် စင့်ခ်လုပ်ခြင်း | ✅ [ကျစ်လျစ်သော filter များ]({{< ref-fallback "library/compact-block-filters" >}}); Electrum သို့ မေးမြန်းမှု မရှိ | 🟡 [သင့်ကိုယ်ပိုင် Electrum သို့မဟုတ် Blockbook](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) |
| မူလသတ်မှတ်ချက်အရ သီးသန့် စင့်ခ်လုပ်ခြင်း | ✅ [ကျစ်လျစ်သော filter များ]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Trezor ဆာဗာများ](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) |
| ပလပ်အင်များ | ✅ [ပလပ်အင်များ]({{< ref-fallback "plugins" >}}) | ❓ မှတ်တမ်းတင်ထားခြင်း မရှိ |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Source code ရရှိနိုင်သည်](https://github.com/trezor/trezor-suite) |
| လက်မှတ်ရေးထိုးထားသော ထုတ်ဝေမှုများ | ✅ [လက်မှတ်ရေးထိုးထားသော ထုတ်ဝေမှုများ]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ အတည်မပြုရသေး |
| ပြန်လည်တည်ဆောက်နိုင်သော build များ | 🟡 [Linux; Windows (လက်မှတ် ဖယ်ရှားထားသည်)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS မပါဝင်ပါ | ❓ အတည်မပြုရသေး |
| လွတ်လပ်သော အတည်ပြုစစ်ဆေးမှု | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ အတည်မပြုရသေး |
{ .table .table-striped .align-middle }

</div>

[ဝေါလက်နှိုင်းယှဉ်ချက်အားလုံးကို ကြည့်ပါ]({{< ref-fallback "library/wallet-comparisons" >}})
