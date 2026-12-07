---
title: "Bitcoin-Safe နှင့် Sparrow Wallet နှိုင်းယှဉ်ချက်"
description: "Wallet တပ်ဆင်သတ်မှတ်မှု၊ လုံခြုံရေးနှင့် ပံ့ပိုးထားသော လုပ်ဆောင်ချက်များအရ Bitcoin-Safe နှင့် Sparrow Wallet ကို နှိုင်းယှဉ်ပါ။"
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| လုပ်ဆောင်ချက် | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| လက်မှတ်တစ်ခုတည်း သတ်မှတ်ခြင်း | ✅ [တပ်ဆင်သတ်မှတ်မှု လမ်းညွှန်]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Wallet တပ်ဆင်သတ်မှတ်မှု](https://sparrowwallet.com/docs/quick-start.html) |
| Multisig တပ်ဆင်သတ်မှတ်မှုနှင့် စမ်းသပ်မှုများ | ✅ [လက်ခံခြင်းနှင့် ကိုယ့်ထံသို့ ပြန်ပို့ခြင်း စမ်းသပ်မှုများ]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Wallet တပ်ဆင်သတ်မှတ်မှု](https://sparrowwallet.com/features/); စမ်းသပ်မှုများကို အတည်မပြုရသေးပါ |
| ဟာ့ဒ်ဝဲနှင့် multisig | ✅ [ဟာ့ဒ်ဝဲနှင့် multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ ဟာ့ဒ်ဝဲနှင့် multisig |
| သော့သိမ်းဆည်းမှု | ✅ [ဟာ့ဒ်ဝဲလက်မှတ်ထိုးကိရိယာ]({{< ref-fallback "library/hardware-signer-only" >}}) Mainnet တွင် ဟာ့ဒ်ဝဲလက်မှတ်ထိုးကိရိယာ လိုအပ်သည် | 🟡 ဟာ့ဒ်ဝဲ သို့မဟုတ် ဆော့ဖ်ဝဲ သော့များ |
| Multisig အရန်သိမ်း PDF | ✅ [ပုံနှိပ်နိုင်သော descriptor]({{< ref-fallback "library/pdf-export" >}}) | ✅ ပုံနှိပ်နိုင်သော descriptor |
| ပူးတွဲလက်မှတ်ထိုးသူများနှင့် မျှဝေခြင်း | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 PSBT ဖိုင်များကို သီးခြားမျှဝေပါ |
| ဖွင့်ထားသော Wallet များကို ရှာဖွေပါ | ✅ [ဖွင့်ထားသော Wallet များကို ရှာဖွေပါ]({{< ref-fallback "library/search" >}}) | ✅ [ဖွင့်ထားသော Wallet များကို ရှာဖွေပါ](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| ငွေလွှဲမှု ခွဲခြမ်းစိတ်ဖြာခြင်း | ✅ Coin control, [ငွေကြေးစီးဆင်းမှု]({{< ref-fallback "library/money-flow-diagram" >}}) နှင့် [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ Coin control နှင့် ငွေလွှဲမှု တည်းဖြတ်ကိရိယာ |
| ပလပ်အင်များ | ✅ [ပလပ်အင်များ]({{< ref-fallback "plugins" >}}) | ❌ ထည့်သွင်းပါရှိသော လုပ်ဆောင်ချက်များသာ |
| သီးသန့် စင့်ခ်လုပ်ခြင်း | ✅ [ကျစ်လျစ်သော filter များ]({{< ref-fallback "library/compact-block-filters" >}}); Electrum သို့ မေးမြန်းချက်များ မရှိပါ | 🟡 ကိုယ်ပိုင် Bitcoin Core သို့မဟုတ် Electrum |
| မူလသတ်မှတ်ချက်အရ သီးသန့် စင့်ခ်လုပ်ခြင်း | ✅ [ကျစ်လျစ်သော filter များ]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [အများသုံးဆာဗာ](https://sparrowwallet.com/docs/quick-start.html); ကိုယ်ပိုင် node သည် ရွေးချယ်နိုင်သည် |
| ကိုယ်ပိုင် node ပံ့ပိုးမှု | 🟡 [ကိုယ်ပိုင် peer သို့မဟုတ် server]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core သို့မဟုတ် Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| Full-node အတည်ပြုခြင်း | 🟡 ကိုယ်ပိုင် node က အတည်ပြုသည်၊ filter များက မအတည်ပြုပါ | ✅ ကိုယ်ပိုင် Bitcoin Core node မှတစ်ဆင့် |
| Open source | ✅ [Open source](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Open source |
| လက်မှတ်ရေးထိုးထားသော ထုတ်ဝေမှုများ | ✅ [လက်မှတ်ရေးထိုးထားသော ထုတ်ဝေမှုများ]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [လက်မှတ်ရေးထိုးထားသော manifest](https://sparrowwallet.com/download/) |
| ပြန်လည်တည်ဆောက်နိုင်သော build များ | 🟡 [Linux; Windows (လက်မှတ် ဖယ်ရှားထားသည်)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS မပါဝင်ပါ | 🟡 [Binary များ](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); ထုပ်ပိုးခြင်းမပြုမီ |
| လွတ်လပ်သော အတည်ပြုစစ်ဆေးမှု | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ Wallet နှိုင်းယှဉ်ချက်အားလုံးကို ကြည့်ရန်]({{< ref-fallback "library/wallet-comparisons" >}})
