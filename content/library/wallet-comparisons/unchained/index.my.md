---
title: "Bitcoin-Safe နှင့် Unchained နှိုင်းယှဉ်ချက်"
description: "multisig စနစ်တပ်ဆင်မှု၊ ကိုယ်ရေးလုံခြုံမှု၊ ပြန်လည်ရယူမှုနှင့် ကုန်ကျစရိတ်တို့အရ Bitcoin-Safe နှင့် Unchained ကို နှိုင်းယှဉ်ပါ။"
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| အင်္ဂါရပ် | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| တစ်ဦးတည်းလက်မှတ်စနစ် တပ်ဆင်ခြင်း | [တပ်ဆင်မှုလမ်းညွှန်]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | multisig ကို အဓိကထားသော စတင်အသုံးပြုမှု |
| multisig တပ်ဆင်ခြင်းနှင့် စမ်းသပ်မှုများ | [လက်ခံခြင်းနှင့် ကိုယ့်ထံပြန်ပို့ခြင်း စမ်းသပ်မှုများ]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [တပ်ဆင်မှုလမ်းညွှန်](https://diy.unchained.com/build-a-vault)၊ စမ်းသပ်မှုများကို အတည်မပြုရသေး |
| ကိုယ်ရေးကိုယ်တာ အကူအညီ | လမ်းညွှန်များ၊ အကူအညီကို ကိုယ်တိုင်စီစဉ်ပါ | Concierge ပံ့ပိုးမှု ရရှိနိုင်သည် |
| ဝန်ဆောင်မှုပေးသူက သော့တစ်ချောင်း ကိုင်ထားသည် | မဟုတ်ပါ၊ သော့ကိုင်ဆောင်သူများကို သင်ရွေးချယ်သည် | ဟုတ်သည်၊ vault သော့တစ်ချောင်း |
| ဝန်ဆောင်မှုပေးသူမပါဘဲ သုံးစွဲခြင်း | ဟုတ်သည်၊ ရွေးချယ်ထားသော လက်မှတ်ရေးထိုးသူများက သတ်မှတ်ချက်ပြည့်မီသည် | ဟုတ်သည်၊ သုံးစွဲသူက သော့နှစ်ချောင်း ကိုင်ထားသည် |
| သီးသန့်စင့်ခ်လုပ်ခြင်း | [Compact filters]({{< ref-fallback "library/compact-block-filters" >}})၊ Electrum query များမရှိ | ဝန်ဆောင်မှုပေးသူသည် အများသုံးသော့များကို လက်ခံရရှိသည် |
| မူလသတ်မှတ်ချက်အရ သီးသန့်စင့်ခ်လုပ်ခြင်း | [Compact filters]({{< ref-fallback "library/compact-block-filters" >}}) | စင့်ခ်လုပ်သည့်နည်းလမ်းကို အတည်မပြုရသေး |
| ကိုယ်ရေးလုံခြုံမှု | ထိန်းသိမ်းပေးသည့်အကောင့် မလိုအပ် | အကောင့်၊ မှတ်ပုံတင်အထောက်အထားနှင့် အများသုံးသော့များ |
| ကုန်ကျစရိတ် | အခမဲ့ဆော့ဖ်ဝဲ၊ ဟာ့ဒ်ဝဲအတွက် အပိုကုန်ကျစရိတ်ရှိသည် | အခကြေးငွေပေးရသော vault၊ concierge အတွက် အပိုကုန်ကျစရိတ်ရှိသည် |
| အမွေဆက်ခံခြင်း | [ပုံနှိပ်နိုင်သော အကျဉ်းချုပ်]({{< ref-fallback "library/inheritance-export" >}})၊ စီမံခန့်ခွဲပေးသည့် ဝန်ဆောင်မှုမရှိ | [အမွေဆက်ခံမှု ပရိုတိုကော](https://help.unchained.com/unchained-inheritance-materials) |
| ပြန်လည်ရယူရေး အချက်အလက် | [Descriptor PDF]({{< ref-fallback "library/pdf-export" >}}) နှင့် [အမွေဆက်ခံမှု အကျဉ်းချုပ်]({{< ref-fallback "library/inheritance-export" >}}) | ဖွဲ့စည်းပုံဖိုင်နှင့် [Caravan](https://help.unchained.com/what-is-caravan) |
| Open source | [Open source](https://github.com/andreasgriffin/bitcoin-safe) | Hosted platform၊ [Caravan](https://help.unchained.com/what-is-caravan) သည် open source ဖြစ်သည် |
| လက်မှတ်ထိုးထားသော ထုတ်ဝေမှုများ | [လက်မှတ်ထိုးထားသော ထုတ်ဝေမှုများ]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Hosted service |
| ပြန်လည်တည်ဆောက်နိုင်သော build များ | [Linux၊ Windows (လက်မှတ်ကို ဖယ်ရှားထားသည်)]({{< ref-fallback "library/reproducibility-and-security" >}})၊ macOS မပါဝင် | — Hosted service |
| လွတ်လပ်သော အတည်ပြုစစ်ဆေးမှု | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Hosted service |
{ .table .table-striped .align-middle }

</div>

[ပိုက်ဆံအိတ် နှိုင်းယှဉ်ချက်အားလုံးကို ကြည့်ပါ]({{< ref-fallback "library/wallet-comparisons" >}})
