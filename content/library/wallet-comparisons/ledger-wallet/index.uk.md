---
title: "Порівняння Bitcoin-Safe і Ledger Wallet"
description: "Порівняйте Bitcoin-Safe і Ledger Wallet за налаштуванням гаманця, безпекою та підтримуваними функціями."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| Функція | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| Налаштування з одним підписом | ✅ [Майстер налаштування]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Налаштування пристрою й облікового запису |
| Налаштування та тестування мультипідпису | ✅ [Тести отримання та надсилання самому собі]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Потрібен сторонній застосунок |
| Зберігання ключів | ✅ [Апаратний пристрій для підпису]({{< ref-fallback "library/hardware-signer-only" >}}) обов’язковий в основній мережі | ✅ Ключі на Ledger |
| Підтримка апаратних пристроїв | ✅ [Кілька виробників]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Пристрої Ledger |
| PDF резервної копії мультипідпису | ✅ [Дескриптор для друку]({{< ref-fallback "library/pdf-export" >}}) | — Потрібен сторонній застосунок |
| Приватна синхронізація | ✅ [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}); Без запитів до Electrum | ❌ [Оглядачі Ledger](https://support.ledger.com/article/360012207759-zd); [Власний вузол не підтримується](https://support.ledger.com/article/360017551659-zd) |
| Приватна синхронізація за замовчуванням | ✅ [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Оглядачі Ledger](https://support.ledger.com/article/360012207759-zd) |
| Плагіни | ✅ [Плагіни]({{< ref-fallback "plugins" >}}) | ❓ Не задокументовано |
| Відкритий код | ✅ [Відкритий код](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [Вихідний код доступний](https://github.com/LedgerHQ/ledger-live); Ліцензію не перевірено |
| Підписані релізи | ✅ [Підписані релізи]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Не перевірено |
| Відтворювані збірки | 🟡 [Linux; Windows (підпис видалено)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охоплено | ❓ Не перевірено |
| Незалежна перевірка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Не перевірено |
{ .table .table-striped .align-middle }

</div>

[Переглянути всі порівняння гаманців]({{< ref-fallback "library/wallet-comparisons" >}})
