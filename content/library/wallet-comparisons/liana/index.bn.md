---
title: "Bitcoin-Safe vs Liana"
description: "ওয়ালেট সেটআপ, নিরাপত্তা এবং সমর্থিত বৈশিষ্ট্যের দিক থেকে Bitcoin-Safe ও Liana-এর তুলনা করুন।"
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| বৈশিষ্ট্য | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| একক-স্বাক্ষর সেটআপ | ✅ [সেটআপ উইজার্ড]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ ওয়ালেট সেটআপ |
| মাল্টিসিগ সেটআপ ও পরীক্ষা | ✅ [গ্রহণ এবং নিজেকে পাঠানোর পরীক্ষা]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 নীতি সেটআপ; পরীক্ষা যাচাই করা হয়নি |
| কী সংরক্ষণ | ✅ [হার্ডওয়্যার সাইনার]({{< ref-fallback "library/hardware-signer-only" >}}) মেইননেটে আবশ্যক | 🟡 হার্ডওয়্যার বা সফটওয়্যার কী |
| হার্ডওয়্যার সমর্থন | ✅ [একাধিক নির্মাতা]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Miniscript-সামঞ্জস্যপূর্ণ ডিভাইস |
| মাল্টিসিগ ব্যাকআপ PDF | ✅ [মুদ্রণযোগ্য ডেসক্রিপ্টর]({{< ref-fallback "library/pdf-export" >}}) | 🟡 এনক্রিপ্ট করা ডেসক্রিপ্টর ফাইল |
| Miniscript | ❌ কোনো নেটিভ নীতি নেই | ✅ [ব্যয় নীতি](https://lianawallet.com/) |
| টাইমলকড পুনরুদ্ধার | ❌ শুধু উত্তরাধিকার সম্পর্কে সংক্ষিপ্ত বিবরণ | ✅ পুনরুদ্ধারের পথ |
| ব্যক্তিগত সিঙ্ক | ✅ [কমপ্যাক্ট ফিল্টার]({{< ref-fallback "library/compact-block-filters" >}}); কোনো Electrum কোয়েরি নেই | 🟡 নিজস্ব নোড; অন্যান্য ব্যাকএন্ড ঐচ্ছিক |
| ডিফল্টভাবে ব্যক্তিগত সিঙ্ক | ✅ [কমপ্যাক্ট ফিল্টার]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ যাচাই করা হয়নি |
| প্লাগইন | ✅ [প্লাগইন]({{< ref-fallback "plugins" >}}) | ❓ নথিভুক্ত নয় |
| ওপেন সোর্স | ✅ [ওপেন সোর্স](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [ওপেন সোর্স](https://github.com/wizardsardine/liana) |
| স্বাক্ষরিত রিলিজ | ✅ [স্বাক্ষরিত রিলিজ]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [স্বাক্ষরিত চেকসাম](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| পুনরুৎপাদনযোগ্য বিল্ড | 🟡 [Linux; Windows (স্বাক্ষর সরানো হয়েছে)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS অন্তর্ভুক্ত নয় | 🟡 [Linux বিল্ড](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); স্বাক্ষরবিহীন Windows ও macOS |
| স্বাধীন যাচাই | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[সব ওয়ালেট তুলনা দেখুন]({{< ref-fallback "library/wallet-comparisons" >}})
