---
title: "Порівняння Bitcoin-Safe і Wasabi Wallet"
description: "Порівняйте Bitcoin-Safe і Wasabi Wallet за налаштуванням гаманця, безпекою та підтримуваними функціями."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Функція | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| Налаштування з одним підписом | ✅ [Майстер налаштування]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Налаштування гаманця й апаратного пристрою |
| Налаштування та тестування мультипідпису | ✅ [Тести отримання та надсилання самому собі]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ Немає вбудованої підтримки мультипідпису |
| Зберігання ключів | ✅ [Апаратний пристрій для підпису]({{< ref-fallback "library/hardware-signer-only" >}}) потрібен у mainnet | 🟡 Апаратний пристрій або гарячі ключі для CoinJoin |
| Підтримка апаратних пристроїв | ✅ [Кілька виробників]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); лише USB |
| PDF резервної копії мультипідпису | ✅ [Дескриптор для друку]({{< ref-fallback "library/pdf-export" >}}) | — Немає вбудованої підтримки мультипідпису |
| Приватна синхронізація | ✅ [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}); без запитів Electrum | ✅ [Компактні фільтри](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| Приватна синхронізація за замовчуванням | ✅ [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ Компактні фільтри |
| CoinJoin | ❌ Не входить | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin з апаратним ключем | — CoinJoin немає | ❌ [Потрібні гарячі ключі](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Плагіни | ✅ [Плагіни]({{< ref-fallback "plugins" >}}) | ❓ Не задокументовано |
| Відкритий код | ✅ [Відкритий код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Відкритий код |
| Підписані релізи | ✅ [Підписані релізи]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Не перевірено |
| Відтворювані збірки | 🟡 [Linux; Windows (підпис видалено); macOS не охоплено]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [Інструкції зі збирання](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| Незалежна перевірка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): неоднозначні результати |
{ .table .table-striped .align-middle }

</div>

[Переглянути всі порівняння гаманців]({{< ref-fallback "library/wallet-comparisons" >}})
