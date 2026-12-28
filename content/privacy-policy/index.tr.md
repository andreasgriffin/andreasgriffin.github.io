---
title: "Gizlilik Politikası"
description: "Gizlilik Politikası – Bitcoin-Safe uygulaması, Web Sitesi"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/tr/code-signing-policy/"
  - "/tr/bitcoin-safe-privacy-policy/"
---

# Gizlilik Politikası

## Bitcoin-Safe uygulaması

Bu program varsayılan olarak
- cüzdan adreslerini bir Electrum sunucusuna sorgulamadan Bitcoin eşlerinden blok zinciri verilerini almak ve yerel olarak taramak için [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) kullanır
- mempool ücret bilgilerini [mempool.space](https://mempool.space/) sitesinden alır

Ağ ayarlarında kendi Electrum, Esplora veya RPC sunucunuzu yapılandırabilirsiniz. Mevcut cüzdanlar önceki ağ ayarlarını koruyabilir.

Sync&Chat özelliğini etkinleştirdiğinizde, onayladığınız güvenilir cihazlara şifreli veri iletmek için [default relays](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) kullanılır. Kendi röle(lerin)izi Sync&Chat ayarlarında belirleyebilirsiniz.

Bitcoin eşleri ve ağ hizmetleri IP adresiniz gibi bağlantı üst verilerini görebilir. İstenen bloklar ve seçtiğiniz sunucular veya röleler de gizliliği etkileyebilir.

## Web Sitesi

Bu web sitesi veri toplamaz ve çerez ayarlamaz.
