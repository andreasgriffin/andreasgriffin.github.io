---
title: "Сравнение Bitcoin-Safe и Sparrow Wallet"
description: "Сравните Bitcoin-Safe и Sparrow Wallet по настройке кошелька, безопасности и поддерживаемым функциям."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Функция | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| Настройка с одной подписью | ✅ [Мастер настройки]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Настройка кошелька](https://sparrowwallet.com/docs/quick-start.html) |
| Настройка и тесты мультиподписи | ✅ [Тесты получения и отправки самому себе]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Настройка кошелька](https://sparrowwallet.com/features/); тесты не проверены |
| Аппаратные устройства и мультиподпись | ✅ [Аппаратные устройства и мультиподпись]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Аппаратные устройства и мультиподпись |
| Хранение ключей | ✅ [Аппаратный подписант]({{< ref-fallback "library/hardware-signer-only" >}}) в основной сети требуется аппаратный подписант | 🟡 Аппаратные или программные ключи |
| PDF-файл резервной копии мультиподписи | ✅ [Печатный дескриптор]({{< ref-fallback "library/pdf-export" >}}) | ✅ Печатный дескриптор |
| Обмен данными с со-подписантами | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 Отправляйте файлы PSBT отдельно |
| Поиск по открытым кошелькам | ✅ [Поиск по открытым кошелькам]({{< ref-fallback "library/search" >}}) | ✅ [Поиск по открытым кошелькам](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| Анализ транзакций | ✅ Управление монетами, [Движение средств]({{< ref-fallback "library/money-flow-diagram" >}}) и [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ Управление монетами и Редактор транзакций |
| Плагины | ✅ [Плагины]({{< ref-fallback "plugins" >}}) | ❌ Только встроенные функции |
| Приватная синхронизация | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}); Без запросов Electrum | 🟡 Собственный Bitcoin Core или Electrum |
| Приватная синхронизация по умолчанию | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [Публичный сервер](https://sparrowwallet.com/docs/quick-start.html); Собственный узел — по желанию |
| Поддержка собственного узла | 🟡 [Собственный пир или сервер]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core или Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| Проверка полным узлом | 🟡 Собственный узел проверяет; фильтры — нет | ✅ Через собственный узел Bitcoin Core |
| Открытый исходный код | ✅ [Открытый исходный код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Открытый исходный код |
| Подписанные релизы | ✅ [Подписанные релизы]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Подписанный манифест](https://sparrowwallet.com/download/) |
| Воспроизводимые сборки | 🟡 [Linux; Windows (подпись удалена)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охвачена | 🟡 [Бинарные файлы](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); до упаковки |
| Независимая проверка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ См. все сравнения кошельков]({{< ref-fallback "library/wallet-comparisons" >}})
