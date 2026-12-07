---
title: "Bitcoin-Safe и Electrum: сравнение"
description: "Сравните Bitcoin-Safe и Electrum по настройке кошелька, безопасности и поддерживаемым функциям."
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| Функция | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| Настройка с одной подписью | ✅ [Мастер настройки]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Мастер кошелька |
| Настройка мультиподписи и тесты | ✅ [Тесты получения и отправки самому себе]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [Ручная настройка](https://electrum.readthedocs.io/en/latest/multisig.html): отдельный кошелёк для каждого подписанта; обмен публичными ключами |
| Аппаратные устройства и мультиподпись | ✅ [Аппаратные устройства и мультиподпись]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Аппаратные устройства и мультиподпись |
| Хранение ключей | ✅ [Аппаратный подписант]({{< ref-fallback "library/hardware-signer-only" >}}) обязателен в основной сети | 🟡 Аппаратные или программные ключи |
| Платежи Lightning | ❌ Только ончейн-транзакции | ✅ Lightning |
| Обмен данными между со-подписантами | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Плагины для со-подписантов |
| Синхронизация меток | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Плагин LabelSync |
| Плагины | ✅ [Плагины]({{< ref-fallback "plugins" >}}) | ✅ [Плагины](https://plugins.electrum.org/) |
| Приватная синхронизация | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}); без запросов к Electrum | 🟡 Собственный сервер Electrum |
| Приватная синхронизация по умолчанию | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 Публичный сервер по умолчанию |
| Открытый исходный код | ✅ [Открытый исходный код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Открытый исходный код |
| Подписанные релизы | ✅ [Подписанные релизы]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Подписано](https://electrum.org/download.html) |
| Воспроизводимые сборки | 🟡 [Linux; Windows (подпись удалена)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охвачена | ✅ [Релизные сборки](https://electrum.org/download.html) |
| Независимая проверка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[Все сравнения кошельков]({{< ref-fallback "library/wallet-comparisons" >}})
