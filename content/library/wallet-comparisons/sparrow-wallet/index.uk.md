---
title: "Порівняння Bitcoin-Safe та Sparrow Wallet"
description: "Порівняйте Bitcoin-Safe і Sparrow Wallet за налаштуванням гаманця, безпекою та підтримуваними функціями."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Функція | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| Налаштування з одним підписом | ✅ [Майстер налаштування]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Налаштування гаманця](https://sparrowwallet.com/docs/quick-start.html) |
| Налаштування та тестування мультипідпису | ✅ [Тести отримання та надсилання самому собі]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Налаштування гаманця](https://sparrowwallet.com/features/); тести не перевірено |
| Апаратне забезпечення та мультипідпис | ✅ [Апаратне забезпечення та мультипідпис]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Апаратне забезпечення та мультипідпис |
| Зберігання ключів | ✅ [Апаратний підписувач]({{< ref-fallback "library/hardware-signer-only" >}}) У mainnet потрібен апаратний підписувач | 🟡 Апаратні або програмні ключі |
| PDF резервної копії мультипідпису | ✅ [Друкований дескриптор]({{< ref-fallback "library/pdf-export" >}}) | ✅ Друкований дескриптор |
| Обмін даними зі співпідписантами | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 Окремо діліться файлами PSBT |
| Пошук у відкритих гаманцях | ✅ [Пошук у відкритих гаманцях]({{< ref-fallback "library/search" >}}) | ✅ [Пошук у відкритих гаманцях](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| Аналіз транзакцій | ✅ Керування монетами, [Рух коштів]({{< ref-fallback "library/money-flow-diagram" >}}) і [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ Керування монетами і Редактор транзакцій |
| Плагіни | ✅ [Плагіни]({{< ref-fallback "plugins" >}}) | ❌ Лише вбудовані функції |
| Приватна синхронізація | ✅ [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}); Без запитів Electrum | 🟡 Власний Bitcoin Core або Electrum |
| Приватна синхронізація за замовчуванням | ✅ [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [Публічний сервер](https://sparrowwallet.com/docs/quick-start.html); Власний вузол — необов'язково |
| Підтримка власного вузла | 🟡 [Власний пір або сервер]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core або Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| Перевірка повним вузлом | 🟡 Власний вузол перевіряє; фільтри — ні | ✅ Через власний вузол Bitcoin Core |
| Відкритий код | ✅ [Відкритий код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Відкритий код |
| Підписані випуски | ✅ [Підписані випуски]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Підписаний маніфест](https://sparrowwallet.com/download/) |
| Відтворювані збірки | 🟡 [Linux; Windows (підпис видалено)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охоплено | 🟡 [Бінарні файли](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); до пакування |
| Незалежна перевірка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ Переглянути всі порівняння гаманців]({{< ref-fallback "library/wallet-comparisons" >}})
