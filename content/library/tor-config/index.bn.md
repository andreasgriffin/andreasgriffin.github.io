---
aliases:
  - "/bn/knowledge/tor-config/"
title: "টর কনফিগারেশন"
description: "Start9 বা Umbrel এর মাধ্যমে আপনার নিজস্ব নোড ব্যবহার করুন"
draft: false
bucket: knowledge
images: ["logo.png" ]
keywords: [
  "secure Bitcoin wallet for families",
  "bitcoin",
  "bitcoin saving",
  "hardware signer",
  "Bitcoin Custodians",
  "Financial Advisors",
  "bitcoin wallet",
  "trezor",
  "usa bitcoin",
  "BTC",
  "HODL",
  "BitcoinSecurity",
  "Tor Configuration"
]

# embedding videos can be done with
# {{< youtube-embed link="https://www.youtube.com/watch?v=dbSmQmt0uDI" >}}
# or the list will be rendered below the content
# videos:
#   - "https://www.youtube.com/watch?v=GykmXP6Z1zM"
weight: 0
---

# {{< page-title >}} {.h3}


- আপনার যদি টর চালু থাকে তবে প্রক্সিটিকে `127.0.0.1:9050` এ সেট করুন৷
- ইলেক্ট্রাম সার্ভারকে `abcdef.onion:50001` এ সেট করুন যেখানে `50001` হল নন-এনক্রিপ্ট করা ইলেকট্রাম পরিবহনের জন্য ডিফল্ট পোর্ট (টর যাইহোক এনক্রিপ্ট করা হয়)
- মেম্পুল স্পেস ইনস্ট্যান্স `http://abcdef.onion` বা `http://abcdef.onion:80` এ সেট করুন (এটি টর ব্রাউজারেও কাজ করা উচিত)

 </br>


 ![tor config](config.png)
 { .img-fluid .mb-5 }
