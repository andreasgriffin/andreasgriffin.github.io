---
title: "Порівняння Bitcoin-Safe і BitBoxApp"
description: "Порівняйте Bitcoin-Safe і BitBoxApp за налаштуванням гаманця, безпекою та підтримуваними функціями."
draft: false
logo_url: "https://bitbox.swiss/assets/favicons/favicon-196-be2bf1dec26f852b949102c2bac31743.png"
logo_name: "BitBox"
---

# {{< page-title >}}

<div class="table-responsive">

| Функція | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BitBoxApp |
| --- | --- | --- |
| Налаштування з одним підписом | ✅ [Майстер налаштування]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Підказки в застосунку |
| Налаштування та тести мультипідпису | ✅ [Тести отримання та надсилання самому собі]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Потрібен сторонній застосунок |
| Зберігання ключів | ✅ [Апаратний пристрій для підпису]({{< ref-fallback "library/hardware-signer-only" >}}) обов’язковий у mainnet | ✅ Ключі на BitBox |
| Підтримка апаратних пристроїв | ✅ [Кілька виробників]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Пристрої BitBox |
| PDF резервної копії мультипідпису | ✅ [Друкований дескриптор]({{< ref-fallback "library/pdf-export" >}}) | — Потрібен сторонній застосунок |
| Приватна синхронізація | ✅ [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}); без запитів Electrum | 🟡 [Власний сервер Electrum](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing); видаліть інші сервери |
| Приватна синхронізація за замовчуванням | ✅ [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Сервери BitBox](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing) |
| Плагіни | ✅ [Плагіни]({{< ref-fallback "plugins" >}}) | ❓ Не задокументовано |
| Відкритий код | ✅ [Відкритий код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Відкритий код](https://bitbox.swiss/bitbox02/security-features/) |
| Підписані релізи | ✅ [Підписані релізи]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Не перевірено |
| Відтворювані збірки | 🟡 [Linux; Windows (підпис видалено)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охоплено | ❓ Не перевірено |
| Незалежна перевірка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Не перевірено |
{ .table .table-striped .align-middle }

</div>

[Переглянути всі порівняння гаманців]({{< ref-fallback "library/wallet-comparisons" >}})
