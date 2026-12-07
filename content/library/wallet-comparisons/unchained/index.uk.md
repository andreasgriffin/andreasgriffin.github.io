---
title: "Порівняння Bitcoin-Safe та Unchained"
description: "Порівняйте Bitcoin-Safe та Unchained за налаштуванням мультипідпису, конфіденційністю, відновленням і вартістю."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| Функція | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| Налаштування з одним підписом | [Майстер налаштування]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | Початкове налаштування з акцентом на мультипідпис |
| Налаштування та тестування мультипідпису | [Тести отримання та надсилання самому собі]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [Посібник із налаштування](https://diy.unchained.com/build-a-vault); тести не перевірені |
| Персональна допомога | Посібники; допомогу потрібно організувати самостійно | Доступна персональна підтримка |
| Провайдер зберігає один ключ | Ні; ви самі обираєте власників ключів | Так; один ключ сховища |
| Витрачання без провайдера | Так; обрані підписанти досягають порогового значення | Так; клієнт зберігає два ключі |
| Приватна синхронізація | [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}); без запитів Electrum | Провайдер отримує відкриті ключі |
| Приватна синхронізація за замовчуванням | [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}) | Метод синхронізації не перевірено |
| Конфіденційність | Обліковий запис для зберігання коштів не потрібен | Обліковий запис, посвідчення особи та відкриті ключі |
| Вартість | Безкоштовне ПЗ; апаратне забезпечення оплачується окремо | Платне сховище; послуги персональної підтримки оплачуються окремо |
| Спадкування | [Огляд для друку]({{< ref-fallback "library/inheritance-export" >}}); без керованого сервісу | [Протокол спадкування](https://help.unchained.com/unchained-inheritance-materials) |
| Інформація для відновлення | [PDF дескриптора]({{< ref-fallback "library/pdf-export" >}}) та [огляд спадкування]({{< ref-fallback "library/inheritance-export" >}}) | Файл конфігурації та [Caravan](https://help.unchained.com/what-is-caravan) |
| Відкритий код | [Відкритий код](https://github.com/andreasgriffin/bitcoin-safe) | Хостингова платформа; [Caravan](https://help.unchained.com/what-is-caravan) має відкритий код |
| Підписані релізи | [Підписані релізи]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Хостинговий сервіс |
| Відтворювані збірки | [Linux; Windows (підпис видалено)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охоплено | — Хостинговий сервіс |
| Незалежна перевірка | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Хостинговий сервіс |
{ .table .table-striped .align-middle }

</div>

[Переглянути всі порівняння гаманців]({{< ref-fallback "library/wallet-comparisons" >}})
