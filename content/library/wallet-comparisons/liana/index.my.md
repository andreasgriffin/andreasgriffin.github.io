---
title: "Bitcoin-Safe vs Liana"
description: "Bitcoin-Safe နှင့် Liana တို့ကို wallet စတင်သတ်မှတ်မှု၊ လုံခြုံရေးနှင့် ပံ့ပိုးထားသော လုပ်ဆောင်ချက်များအရ နှိုင်းယှဉ်ပါ။"
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| အင်္ဂါရပ် | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| တစ်ဦးတည်းလက်မှတ်ထိုး စတင်သတ်မှတ်မှု | ✅ [စတင်သတ်မှတ်မှု လမ်းညွှန်]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Wallet စတင်သတ်မှတ်မှု |
| Multisig စတင်သတ်မှတ်မှုနှင့် စမ်းသပ်မှုများ | ✅ [လက်ခံခြင်းနှင့် မိမိထံသို့ ပြန်ပို့ခြင်း စမ်းသပ်မှုများ]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 မူဝါဒ စတင်သတ်မှတ်မှု၊ စမ်းသပ်မှုများ အတည်မပြုရသေး |
| သော့သိမ်းဆည်းမှု | ✅ [ဟာ့ဒ်ဝဲ လက်မှတ်ထိုးကိရိယာ]({{< ref-fallback "library/hardware-signer-only" >}}) mainnet တွင် မဖြစ်မနေလိုအပ်သည် | 🟡 ဟာ့ဒ်ဝဲ သို့မဟုတ် ဆော့ဖ်ဝဲ သော့များ |
| ဟာ့ဒ်ဝဲ ပံ့ပိုးမှု | ✅ [ထုတ်လုပ်သူ အများအပြား]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Miniscript နှင့် ကိုက်ညီသော စက်များ |
| Multisig အရန်သိမ်း PDF | ✅ [ပုံနှိပ်နိုင်သော descriptor]({{< ref-fallback "library/pdf-export" >}}) | 🟡 စာဝှက်ထားသော descriptor ဖိုင် |
| Miniscript | ❌ မူရင်းပါဝင်သော မူဝါဒများ မရှိပါ | ✅ [အသုံးစရိတ် မူဝါဒများ](https://lianawallet.com/) |
| အချိန်ကန့်သတ်ထားသော ပြန်လည်ရယူမှု | ❌ အမွေဆက်ခံမှု အကျဉ်းချုပ်သာ | ✅ ပြန်လည်ရယူရန် လမ်းကြောင်းများ |
| သီးသန့် ထပ်တူပြုခြင်း | ✅ [ကျစ်လျစ်သော filter များ]({{< ref-fallback "library/compact-block-filters" >}}); Electrum query များ မရှိပါ | 🟡 ကိုယ်ပိုင် node၊ အခြား backend များကို ရွေးချယ်နိုင်သည် |
| ပုံမှန်အားဖြင့် သီးသန့် ထပ်တူပြုခြင်း | ✅ [ကျစ်လျစ်သော filter များ]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ အတည်မပြုရသေး |
| ပလပ်အင်များ | ✅ [ပလပ်အင်များ]({{< ref-fallback "plugins" >}}) | ❓ မှတ်တမ်းတင်မထားပါ |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Open source](https://github.com/wizardsardine/liana) |
| လက်မှတ်ရေးထိုးထားသော ထုတ်ဝေမှုများ | ✅ [လက်မှတ်ရေးထိုးထားသော ထုတ်ဝေမှုများ]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [လက်မှတ်ရေးထိုးထားသော checksum များ](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| ပြန်လည်ထုတ်လုပ်နိုင်သော build များ | 🟡 [Linux; Windows (လက်မှတ် ဖယ်ရှားထားသည်)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS မပါဝင်ပါ | 🟡 [Linux build များ](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); လက်မှတ်မထိုးထားသော Windows နှင့် macOS |
| သီးခြား အတည်ပြုခြင်း | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[wallet နှိုင်းယှဉ်ချက်အားလုံးကို ကြည့်ရန်]({{< ref-fallback "library/wallet-comparisons" >}})
