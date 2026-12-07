---
title: "Kod İmzalama Politikası ve Bitcoin-Safe Gizlilik Politikası"
description: "Kod imzalama politikası"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
---


## Kod imzalama politikası


Ücretsiz kod imzalama hizmeti [SignPath.io](https://about.signpath.io/) tarafından sağlanır, sertifika [SignPath Foundation](https://signpath.org/) tarafından verilir.


## Gizlilik politikası
Bu program varsayılan olarak
- cüzdan adreslerini bir Electrum sunucusuna sorgulamadan Bitcoin eşlerinden blok zinciri verilerini almak ve yerel olarak taramak için [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) kullanır
- mempool ücret bilgilerini [mempool.space](https://mempool.space/) sitesinden alır

Ağ ayarlarında kendi Electrum, Esplora veya RPC sunucunuzu yapılandırabilirsiniz. Mevcut cüzdanlar önceki ağ ayarlarını koruyabilir.

Sync&Chat özelliğini etkinleştirdiğinizde, onayladığınız güvenilir cihazlara şifreli veri iletmek için [default relays](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) kullanılır. Kendi röle(lerin)izi Sync&Chat ayarlarında belirleyebilirsiniz.

Bitcoin eşleri ve ağ hizmetleri IP adresiniz gibi bağlantı üst verilerini görebilir. İstenen bloklar ve seçtiğiniz sunucular veya röleler de gizliliği etkileyebilir.
