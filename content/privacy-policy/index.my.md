---
title: "ကိုယ်ရေးကိုယ်တာ လုံခြုံရေး မူဝါဒ"
description: "ကိုယ်ရေးကိုယ်တာ လုံခြုံရေး မူဝါဒ – Bitcoin-Safe အက်ပ်, ဝဘ်ဆိုက်"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/my/code-signing-policy/"
  - "/my/bitcoin-safe-privacy-policy/"
---

# ကိုယ်ရေးကိုယ်တာ လုံခြုံရေး မူဝါဒ

## Bitcoin-Safe အက်ပ်

ဒီအစီအစဉ်သည် ပုံမှန်အားဖြင့် အောက်ပါဝန်ဆောင်မှုများကို အသုံးပြုသည်
- Bitcoin peer များမှ blockchain ဒေတာကို ရယူပြီး စက်ပေါ်တွင် စစ်ဆေးရန် [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) ကို အသုံးပြုသည်။ Electrum server သို့ wallet လိပ်စာများ မေးမြန်းရန် မလိုပါ
- mempool ကြေးဆိုင်ရာ သတင်းအချက်အလက်ကို [mempool.space](https://mempool.space/) မှ ရယူသည်

Network settings တွင် ကိုယ်ပိုင် Electrum၊ Esplora သို့မဟုတ် RPC server ကို သတ်မှတ်နိုင်သည်။ ရှိပြီးသား wallet များတွင် ယခင် network settings များ ကျန်ရှိနိုင်သည်။

Sync&Chat လုပ်ဆောင်ချက်ကို ဖွင့်လျှင် အချက်အလက်များကို စာရင်းဇယားကာကွယ်ထားသော ပုံစံဖြင့် သင်၏ ယုံကြည်စိတ်ချရသော စက်ပစ္စည်းများသို့ ပို့ရန် [default relays](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) များကို အသုံးပြုသည်။ သင်၏ ကိုယ်ပိုင် relay(များ) ကို Sync&Chat ဆက်တင်များတွင် သတ်မှတ်နိုင်သည်။

Bitcoin peer များနှင့် network service များသည် သင့် IP address ကဲ့သို့ connection metadata ကို မြင်နိုင်သည်။ တောင်းယူသော block များနှင့် ရွေးချယ်ထားသော server သို့မဟုတ် relay များသည်လည်း ကိုယ်ရေးလုံခြုံမှုကို သက်ရောက်နိုင်သည်။

## ဝဘ်ဆိုက်

ဤဝဘ်ဆိုက်သည် မည်သည့်ဒေတာကိုမျှ မစုဆောင်းသကဲ့သို့ ကွတ်ကီးများကိုလည်း မသတ်မှတ်ပါ။
