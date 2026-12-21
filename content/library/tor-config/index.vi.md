---
aliases:
  - "/vi/knowledge/tor-config/"
title: "Cấu hình Tor"
description: "Sử dụng nút của riêng bạn thông qua Start9 hoặc Umbrel"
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


- Đặt proxy thành `127.0.0.1:9050` nếu bạn có tor đang chạy
- Đặt máy chủ electrum thành `abcdef.onion:50001` trong đó `50001` là cổng mặc định để truyền tải electrum không được mã hóa (tor dù sao cũng được mã hóa)
- Đặt phiên bản không gian mempool thành `http://abcdef.onion` hoặc `http://abcdef.onion:80` (nó cũng sẽ hoạt động trong trình duyệt tor)

 </br>


 ![cấu hình cấu hình](config.png)
 { .img-fluid .mb-5 }
