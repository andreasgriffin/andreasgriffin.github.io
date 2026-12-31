---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0: Proof-of-Keys sürümü"
date: "2026-12-30"
draft: false
description: "Daha anlaşılır bir cüzdan panosu, daha kolay ödemeler, anahtarlarınızı korumanın yeni yolları ve 2027'de Bitcoin'in kendi kendine saklanmasına yönelik bir vizyon."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Sürüm duyurusu</p>
    <h2 class="display-6 mb-3">Bitcoin'inizi daha net görün. Kendi kendine saklama için daha büyük bir vizyon.</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0, günlük cüzdan işlemlerini daha doğal hâle getiriyor. Ayrıca bireylerin, ailelerin ve işletmelerin soğuk depolama varlıklarını güvenle yönetebileceği bir geleceğe bizi biraz daha yaklaştırıyor.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Bitcoin-Safe'i indir</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Sürümü keşfet</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Cüzdanınıza yeni bir bakış</h2><p class="mb-0">Yeniden tasarlanan pano ve basitleştirilen gönderim akışı, ihtiyacınız olan bilgileri öne çıkarıyor.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Sizinle birlikte gelişen araçlar</h2><p class="mb-0">Ücretsiz kendi kendine saklama eklentileri ve ücretli işletme araçları, Bitcoin'i farklı şekillerde kullanmanızı destekliyor.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">2027'ye doğru</h2><p class="mb-0">Açık şekilde geliştirilen ve topluluğu tarafından sürdürülen, soğuk depolama için uzun vadeli bir yuva.</p></div></div></a></div>
</div>

## Kendinizi evinizde hissettiren bir cüzdan {#dashboard}

Soğuk depolama uzun vadeli kullanım için tasarlanmıştır; ancak cüzdanınızı her açtığınızda kendinizi evinizde hissetmelisiniz. Yeniden tasarlanan pano; bakiyenizi, geçmişinizi ve alma adreslerinizi daha anlaşılır bir görünümde bir araya getiriyor. Kategoriler bu rakamlara bağlam kazandırıyor: aile tasarruf hedefinin de işletme rezervinin de görünümde kendine ait bir yeri olabilir.

![Bakiye grafiği, kategoriler, alma adresleri ve işlem geçmişini gösteren yeniden tasarlanmış Bitcoin-Safe cüzdan panosu](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Gönderim işlemi de artık daha kolay. Harcama kategorilerini doğrudan Gönder ekranında seçebilir, sade bir ödeme akışı istediğinizde girdiler panelini kapalı tutabilirsiniz. Tek tek coin seçmek istediğinizde paneli genişleterek ayrıntılı UTXO seçimi yapabilirsiniz. Cüzdan listeleri, adres aramaları ve kategori kontrolleri de artık daha hızlı.

## Küçük iyileştirmeler birikir

Daha akıcı bir tarama veya daha anlaşılır bir yedekleme kulağa büyük bir değişiklik gibi gelmeyebilir; ancak kendi kendine saklamayı günlük kullanımda daha rahat hâle getiren anlar bunlardır.

- **Daha iyi QR taraması:** testlerde algılama oranı %25'ten %46'ya yükselirken CPU kullanımı %44 azaldı.
- **Daha fazla donanım seçeneği:** artık [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) ve [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}) destekleniyor. İmzalayıcı menüsünden imzalayıcı donanım yazılımını ve mevcut güncellemeleri de kontrol edebilirsiniz.
- **Yeniden tasarlanmış [PDF yedekleme formu]({{< ref-fallback "library/pdf-export" >}}):** cüzdanı kurtarırken ihtiyaç duyabileceğiniz bilgiler için yenilenmiş bir form. Bu form, mirasçıların cüzdanlarınızı anlamasına yardımcı olan [miras dışa aktarımını]({{< ref-fallback "library/inheritance-export" >}}) ve bakiyenizin PDF özetini sunan [bakiye ekstresini]({{< ref-fallback "library/balance-statement" >}}) tamamlıyor.
- **macOS'te daha kolay kurulum:** [Homebrew]({{< ref-fallback "download" >}}#macos), mevcut indirme seçeneklerinin yanı sıra Bitcoin-Safe'i tek komutla sorunsuzca kurmanızı sağlıyor.

## Bitcoin'i kullanma şeklinize uygun bir araç kutusu {#plugins}

[Eklentilerin]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}) temelini 2.0 sürümünde oluşturduk. Şimdi bu temel bir araç kutusuna dönüşüyor: size yardımcı olan özellikleri kullanın ve ihtiyaçlarınız değiştikçe Bitcoin-Safe'in de uyum sağlamasına izin verin.

Günlük kendi kendine saklama için ücretsiz eklentiler arasında, imzalayıcı etkinliğini takip etmenize ve bir cihazın imza atabildiğini test etmenize yardımcı olan [Key Health]({{< ref-fallback "plugins/key-health" >}}) ile güvenilir cihazların ortak imzalama için etiketleri, mesajları ve işlemleri paylaşmasını sağlayan [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) bulunuyor. [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) ise coin'lerinizin geçmişini keşfetmek için başka bir yol sunuyor.

Daha kapsamlı iş akışlarına sahip işletmeler ve kişiler ücretli eklentileri de seçebilir. [Schedule]({{< ref-fallback "plugins/schedule" >}}), tek seferlik veya yinelenen ödemeleri düzenlemenize yardımcı olur; ödeme zamanı geldiğinde inceleme, imzalama ve ağa yayınlama işlemlerini kendiniz yaparsınız. [Notifications]({{< ref-fallback "plugins/notifications" >}}), seçtiğiniz cüzdan ve uygulama uyarılarını e-posta, takvimler, Nostr veya webhook'lar gibi kanallara gönderebilir. Birlikte, kontrolü sizde tutarken Bitcoin'i günlük çalışma düzeninizin bir parçası hâline getirmenize yardımcı olurlar.

## İhtiyaç duyduğunuzda gerçek bir insanla konuşun

Kendi kendine saklama, başka bir tarayıcı sekmesinden fazlasını gerektiren sorular doğurabilir. İster yeni başlıyor olun ister daha gelişmiş bir çoklu imza kurulumu üzerinde düşünüyor olun, Bitcoin, cüzdan güvenliği ve Bitcoin-Safe hakkında bire bir kişisel rehberlik sunan [danışmanlık]({{< ref-fallback "consulting" >}}) hizmetimizi başlattık.

## Önümüzdeki yol: 2027 ve sonrası {#vision}

Vizyonumuz, Bitcoin-Safe'in soğuk depolamayı yönetmek için merkezi bir yer hâline gelmesi: bireyin anlayabileceği, ailenin birlikte kullanabileceği ve işletmenin kendi süreçlerine dâhil edebileceği bir araç. İnsanların neleri olduğunu görmelerine, harekete geçmeleri gerektiğinde eşgüdüm sağlamalarına ve kendi kendine saklamayı mümkün kılan anahtarlarla yedekleri korumalarına yardımcı olmalı.

2027'de günlük görevleri daha anlaşılır hâle getirerek, uzun vadeli anahtar koruma ve iş birliği araçlarını güçlendirerek ve kuruluşlar için pratik iş akışları geliştirerek bu vizyona yaklaşmayı sürdürmek istiyoruz. Bitcoin-Safe'in daha fazla insana kendi dillerinde ulaşmasını da istiyoruz. Bunlar belirli özellikler veya tarihler için verilmiş sözler değil, yolculuğumuzun yönünü gösteriyor; deneyiminiz ve geri bildiriminiz bundan sonra neler olacağını şekillendirmemize yardımcı olacak.

## Açık geliştirme, birlikte destek

Ücretsiz ve açık kaynaklı yazılımların kalıcı olması için iyi niyet yeterli değildir. Geliştirme, inceleme, bakım, çeviri ve insanlara sabırla yardımcı olma çalışmaları için zamana ihtiyaç vardır. Ücretli eklentiler ve danışmanlık, Bitcoin-Safe'i ve temel kendi kendine saklama araçlarını erişilebilir tutarken bu çalışmayı sürdürülebilir kılma çabamızın bir parçasıdır.

Bu çalışmaya katkıda bulunmanın birçok yolu var: birinin başlamasına yardımcı olun, [nelerin daha iyi olabileceğini bize bildirin](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [hata bildirin](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [bir çeviriyi iyileştirin](https://hosted.weblate.org/engage/bitcoin-safe/) veya [projeyi destekleyin]({{< ref-fallback "donate" >}}). Her katkı bir sonraki bölümü mümkün kılar.

Bitcoin-Safe'i test eden, çeviren, katkıda bulunan, bağış yapan ve paylaşan herkese teşekkür ederiz. Kendi kendine saklamayı birlikte biraz daha erişilebilir hâle getirelim.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Bitcoin-Safe 2.5.0'ı keşfetmeye hazır mısınız?</h2>
  <p class="mb-3">Yeni panoyu deneyin ve kendi soğuk depolama yolculuğunuza uygun araçları keşfedin.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Bitcoin-Safe'i indir</a>
</div>
