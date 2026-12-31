---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0: wydanie Proof-of-Keys"
date: "2026-12-30"
draft: false
description: "Czytelniejszy panel portfela, łatwiejsze płatności, nowe sposoby dbania o klucze i wizja samodzielnego przechowywania bitcoinów w 2027 roku."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Informacja o wydaniu</p>
    <h2 class="display-6 mb-3">Czytelniejszy obraz Twoich bitcoinów. Śmielsza wizja samodzielnego przechowywania.</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0 sprawia, że codzienne zadania związane z portfelem stają się nieco bardziej intuicyjne. Przybliża nas również do świata, w którym osoby prywatne, rodziny i firmy mogą z pewnością siebie zarządzać swoim przechowywaniem offline.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Pobierz Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Poznaj nowe wydanie</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Nowe spojrzenie na Twój portfel</h2><p class="mb-0">Przeprojektowany panel i prostszy proces wysyłania pomagają skupić się na tym, co najważniejsze.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Narzędzia, które rozwijają się razem z Tobą</h2><p class="mb-0">Bezpłatne wtyczki do samodzielnego przechowywania i płatne narzędzia biznesowe wspierają różne sposoby korzystania z bitcoina.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Spojrzenie w stronę 2027 roku</h2><p class="mb-0">Długoterminowe miejsce do przechowywania offline, tworzone otwarcie i utrzymywane dzięki społeczności.</p></div></div></a></div>
</div>

## Portfel, w którym czujesz się jak w domu {#dashboard}

Przechowywanie offline jest przeznaczone na długi czas, ale za każdym razem, gdy otwierasz portfel, powinieneś czuć się w nim jak w domu. Przeprojektowany panel łączy saldo, historię i adresy do odbioru w czytelniejszym widoku. Kategorie nadają tym liczbom kontekst: rodzinny cel oszczędnościowy i rezerwa firmowa mogą mieć własne, wyraźnie określone miejsce.

![Przeprojektowany panel portfela Bitcoin-Safe z wykresem salda, kategoriami, adresami do odbioru i historią transakcji](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Wysyłanie środków również stało się prostsze. Wybieraj kategorie wydatków bezpośrednio na ekranie wysyłania i pozostawiaj zwinięty panel wejść, gdy zależy Ci na przejrzystym procesie płatności. Jeśli chcesz wybrać poszczególne monety, rozwiń go, aby uzyskać dostęp do szczegółowego wyboru UTXO. Listy portfeli, wyszukiwanie adresów i elementy sterujące kategoriami działają teraz szybciej.

## Drobne usprawnienia mają znaczenie

Sprawniejsze skanowanie czy czytelniejsza kopia zapasowa mogą nie brzmieć jak wielkie zmiany, ale to właśnie takie elementy sprawiają, że samodzielne przechowywanie jest w praktyce wygodniejsze.

- **Lepsze skanowanie kodów QR:** w testach skuteczność wykrywania wzrosła z 25% do 46%, a wykorzystanie CPU spadło o 44%.
- **Większy wybór urządzeń sprzętowych:** obsługiwane są już [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) i [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}). W menu urządzenia podpisującego możesz też sprawdzić jego oprogramowanie układowe i dostępne aktualizacje.
- **Przeprojektowany [arkusz kopii zapasowej PDF]({{< ref-fallback "library/pdf-export" >}}):** odświeżony arkusz zawierający informacje, które mogą być potrzebne podczas odzyskiwania portfela. Uzupełnia on [eksport na potrzeby dziedziczenia]({{< ref-fallback "library/inheritance-export" >}}), który pomaga spadkobiercom zrozumieć Twoje portfele, oraz [zestawienie salda]({{< ref-fallback "library/balance-statement" >}}), które przedstawia saldo w formacie PDF.
- **Łatwiejsza instalacja w systemie macOS:** [Homebrew]({{< ref-fallback "download" >}}#macos) umożliwia bezproblemową instalację Bitcoin-Safe jednym poleceniem, obok dotychczasowych opcji pobierania.

## Zestaw narzędzi dopasowany do sposobu, w jaki korzystasz z bitcoina {#plugins}

W wersji [2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}) przedstawiliśmy podstawy obsługi wtyczek. Teraz te podstawy przekształcają się w zestaw narzędzi: zachowaj funkcje, które Ci pomagają, i pozwól Bitcoin-Safe dostosowywać się do zmieniających się potrzeb.

Do codziennego samodzielnego przechowywania służą bezpłatne wtyczki, w tym [Key Health]({{< ref-fallback "plugins/key-health" >}}), która pomaga monitorować aktywność urządzeń podpisujących i sprawdzać, czy dane urządzenie potrafi podpisywać, oraz [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), która pozwala zaufanym urządzeniom udostępniać etykiety, wiadomości i transakcje na potrzeby wspólnego podpisywania. [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) oferuje kolejny sposób przeglądania historii Twoich monet.

Firmy i osoby korzystające z bardziej złożonych procesów mogą również wybrać płatne wtyczki. [Schedule]({{< ref-fallback "plugins/schedule" >}}) pomaga organizować płatności jednorazowe lub cykliczne; gdy nadejdzie termin płatności, samodzielnie ją sprawdzasz, podpisujesz i rozgłaszasz. [Notifications]({{< ref-fallback "plugins/notifications" >}}) może wysyłać wybrane powiadomienia z portfela i aplikacji do takich kanałów jak poczta elektroniczna, kalendarze, Nostr czy webhooki. Razem pomagają włączyć bitcoina do codziennej pracy, pozostawiając kontrolę w Twoich rękach.

## Rozmowa z człowiekiem, gdy jej potrzebujesz

Samodzielne przechowywanie może rodzić pytania, na które nie wystarczy odpowiedzieć, otwierając kolejną kartę przeglądarki. Uruchomiliśmy usługę [konsultacji]({{< ref-fallback "consulting" >}}), oferującą indywidualne wskazówki dotyczące bitcoina, bezpieczeństwa portfela i Bitcoin-Safe — niezależnie od tego, czy dopiero zaczynasz, czy rozważasz bardziej zaawansowaną konfigurację multisig.

## Co dalej: 2027 rok i kolejne lata {#vision}

Naszą wizją jest przekształcenie Bitcoin-Safe w centralne miejsce do zarządzania przechowywaniem offline: narzędzie zrozumiałe dla pojedynczej osoby, z którego rodzina może korzystać wspólnie i które firma może włączyć do własnych procesów. Powinno ono pomagać użytkownikom sprawdzać, co posiadają, koordynować działania, gdy trzeba podjąć decyzję, oraz dbać o klucze i kopie zapasowe umożliwiające samodzielne przechowywanie.

W 2027 roku chcemy nadal realizować tę wizję, upraszczając codzienne zadania, wzmacniając narzędzia do długoterminowej ochrony kluczy i współpracy oraz rozwijając praktyczne procesy dla organizacji. Chcemy również, aby Bitcoin-Safe docierał do większej liczby osób w ich własnych językach. To kierunki dalszego rozwoju, a nie obietnice konkretnych funkcji czy terminów; Twoje doświadczenia i opinie pomogą nam zdecydować, co będzie dalej.

## Tworzone otwarcie, wspierane wspólnie

Wolne i otwarte oprogramowanie potrzebuje czegoś więcej niż dobrych intencji, aby przetrwać. Potrzebuje czasu na rozwój, przeglądy, utrzymanie, tłumaczenia i cierpliwą pomoc użytkownikom. Płatne wtyczki i konsultacje są częścią naszych starań, by zapewnić trwałość tej pracy, a jednocześnie utrzymać dostępność Bitcoin-Safe i jego podstawowych narzędzi do samodzielnego przechowywania.

Można zaangażować się na wiele sposobów: pomóc komuś rozpocząć korzystanie z programu, [powiedzieć nam, co można ulepszyć](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [zgłosić błąd](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [ulepszyć tłumaczenie](https://hosted.weblate.org/engage/bitcoin-safe/), lub [wesprzeć projekt]({{< ref-fallback "donate" >}}). Każdy wkład pomaga przygotować kolejny rozdział.

Dziękujemy wszystkim, którzy testowali, tłumaczyli, wnosili wkład, przekazywali darowizny i polecali Bitcoin-Safe innym. Razem sprawmy, by samodzielne przechowywanie było nieco bardziej przystępne.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Chcesz poznać Bitcoin-Safe 2.5.0?</h2>
  <p class="mb-3">Wypróbuj nowy panel i odkryj narzędzia dopasowane do Twojej drogi do przechowywania offline.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Pobierz Bitcoin-Safe</a>
</div>
