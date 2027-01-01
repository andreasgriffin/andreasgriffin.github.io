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

### Cüzdan ve mali hesap meta verileri

Bitcoin-Safe, cüzdan durumunu ve ilgili meta verileri cihazınızdaki yerel bir cüzdan veritabanında saklar. Kullandığınız cüzdanlara ve özelliklere bağlı olarak bunlar şunları içerebilir:

- Cüzdan ve hesap adları ve hesap yapısı.
- Çıkış tanımlayıcıları, genişletilmiş genel anahtarlar (xpub'lar), ana parmak izleri, türetme yolları ve imzalayan yapılandırması.
- Adresleri, işlem kimliklerini ve geçmişini, harcanmamış işlem çıktılarını (UTXO'lar), bakiyeleri ve ilgili blockchain durumunu alın ve değiştirin.
- Adres ve işlem etiketleri, madeni para kategorileri, notlar veya notlar ve diğer cüzdan meta verileri.
- Desteklenen cüzdan uygulamalarından veya cüzdan yedekleme dosyalarından içe aktarılan genel hesap meta verileri.

Bu bilgiler, cüzdan sahipliğini, bakiyeleri, finansal faaliyetleri veya adresler arasındaki ilişkileri ortaya çıkarabilir. Özel anahtarlar veya kurtarma ifadeleri yerine genel anahtarlardan veya genel blockchain verilerinden oluşsa bile hassas finansal bilgiler olabilir.

### Yerel cüzdan veritabanı ve şifreleme

M-cüzdan veritabanı cihazınızda kalır. **Bitcoin-Safe, cüzdan veritabanını hiçbir zaman bir web sitesine yüklemez.** Veritabanı, Bitcoin-Safe'in web sitesine gönderilmez veya veritabanı dosyası olarak başka bir web sitesine yüklenmez.

Bir cüzdan şifresi ayarlarsanız cihazınızda saklanan cüzdan verileri bu şifre kullanılarak şifrelenir. M-cüzdan şifresi ayarlamazsanız bu şifre tabanlı şifreleme etkinleştirilmez. Cihazınızı ve dışa aktarılan cüzdan dosyalarını veya yedeklemelerini güvende tutun.

Veritabanının yüklenmemiş olması, cüzdanla ilgili hiçbir bilginin aktarılmadığı anlamına gelmez. Bazı ağ bağlantıları ve isteğe bağlı özellikler, aşağıda açıklandığı gibi belirli istekler veya şifreli mesajlar gönderir. Bu iletimler, yerel cüzdan veritabanının yüklenmesinden ayrıdır.

### Ağ hizmetleri ve isteğe bağlı özellikler

- **Bitcoin eşleri ve ücret bilgileri:** Bitcoin-Safe, varsayılan olarak cüzdan adresleri için bir Electrum sunucusunu sorgulamadan, Kompakt Blok Filtreleri ile blockchain verilerini almak ve taramak için Bitcoin eşlerini kullanır. Ayrıca [mempool.space](https://mempool.space/) adresinden ücret bilgilerini de ister. Bu hizmetler, IP adresiniz gibi bağlantı meta verilerini ve aldıkları ağ isteklerini gözlemleyebilir.
- **Özel sunucular:** Bir Electrum, Esplora veya RPC sunucusu yapılandırırsanız, Bitcoin-Safe, kullandığınız cüzdan işlevleri için gereken istekleri bu sunucuya gönderir. Sunucuya ve protokole bağlı olarak operatör, adresler, komut dosyaları, işlem kimlikleri veya bağlantınızla ilişkili etkinlik gibi cüzdanla ilgili bilgileri görebilir.
- **Senkronizasyon ve Sohbet:** Senkronizasyon ve Sohbet'i etkinleştirirseniz, Bitcoin-Safe, onaylı cihazlarınızın bilgi alışverişinde bulunabilmesi için yapılandırılmış aktarma sunucularına ayrı şifreli senkronizasyon ve işbirliği mesajları gönderir. Bu, cüzdan veritabanının yüklenmesi değildir. Aktarma operatörleri IP adresleri, bağlantı süreleri ve trafik düzenleri gibi bağlantı meta verilerini hâlâ gözlemleyebilir. Özelliğin ayarlarında kendi rölelerinizi yapılandırabilirsiniz.
- **Üçüncü taraf eklentileri:** Eklentilere, etiketler, adresler ve işlemler de dahil olmak üzere cüzdan bilgilerine erişim izni verilebilir. Bir eklenti, işlevselliğine ve yayıncısının uygulamalarına göre erişebildiği bilgileri işleyebilir veya iletebilir. Yalnızca güvendiğiniz yayıncıların eklentilerini yükleyin ve onların gizlilik bilgilerini inceleyin.
- **İçe aktarma ve dışa aktarma:** İçe aktarmayı seçtiğiniz dosyalar, istenen içe aktarma işlemi için Bitcoin-Safe tarafından işlenir. Dışa aktarılan cüzdan dosyaları ve yedeklemeler ayrı kopyalardır ve hassas cüzdan veya hesap meta verileri içerebilir; onları dikkatle koruyun.

Bitcoin-Safe projesi, harici düğüm operatörlerinin, sunucu sağlayıcılarının, aktarma operatörlerinin veya üçüncü taraf eklenti yayıncılarının gizlilik uygulamalarını kontrol etmez. Hizmetlerini kullandığınızda kendi politikaları ve ayarları geçerli olur.

## Web Sitesi

Bu web sitesi veri toplamaz ve çerez ayarlamaz.
