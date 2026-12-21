---
aliases:
  - "/ta/knowledge/tor-config/"
title: "டோர் கட்டமைப்பு"
description: "Start9 அல்லது Umbrel வழியாக உங்கள் சொந்த முனையைப் பயன்படுத்தவும்"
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


- உங்களிடம் டார் இயங்கினால் ப்ராக்ஸியை `127.0.0.1:9050` ஆக அமைக்கவும்
- எலெக்ட்ரம் சர்வரை `abcdef.onion:50001` க்கு அமைக்கவும், அங்கு `50001` என்பது மறைகுறியாக்கப்படாத எலக்ட்ரம் போக்குவரத்திற்கான இயல்புநிலை போர்ட்டாகும் (டோர் எப்படியும் குறியாக்கம் செய்யப்படுகிறது)
- மெம்பூல் ஸ்பேஸ் நிகழ்வை `http://abcdef.onion` அல்லது `http://abcdef.onion:80` என அமைக்கவும் (இது டார் உலாவியிலும் வேலை செய்ய வேண்டும்)

 </br>


 ![tor config](config.png)
 { .img-fluid .mb-5 }
