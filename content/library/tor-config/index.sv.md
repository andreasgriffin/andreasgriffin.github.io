---
aliases:
  - "/sv/knowledge/tor-config/"
title: "Tor-konfiguration"
description: "Använd din egen nod via Start9 eller Umbrel"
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


- Ställ in proxyn på `127.0.0.1:9050` om du har en tor igång
- Ställ in electrum-servern på `abcdef.onion:50001` där `50001` är standardporten för icke-krypterad elektrumtransport (tor är krypterad ändå)
- Ställ in mempool space-instansen till `http://abcdef.onion` eller `http://abcdef.onion:80` (det bör också fungera i tor-webbläsaren)

 </br>


 ![tor config](config.png)
 { .img-fluid .mb-5 }
