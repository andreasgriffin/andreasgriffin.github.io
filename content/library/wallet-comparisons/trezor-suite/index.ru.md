---
title: "Сравнение Bitcoin-Safe и Trezor Suite"
description: "Сравните Bitcoin-Safe и Trezor Suite по настройке кошелька, безопасности и поддерживаемым функциям."
draft: false
logo_url: "https://trezor.io/favicon/android-chrome-512x512.png"
logo_name: "Trezor"
---

# {{< page-title >}}

<div class="table-responsive">

| Функция | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Trezor Suite |
| --- | --- | --- |
| Настройка с одной подписью | ✅ [Мастер настройки]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Настройка устройства и аккаунта |
| Настройка и тесты мультиподписи | ✅ [Тесты получения и отправки самому себе]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Требуется стороннее приложение |
| Хранение ключей | ✅ [Аппаратное устройство для подписи]({{< ref-fallback "library/hardware-signer-only" >}}) обязательно в основной сети | ✅ Ключи на Trezor |
| Поддержка аппаратных устройств | ✅ [Несколько производителей]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Устройства Trezor |
| PDF-файл резервной копии мультиподписи | ✅ [Печатный дескриптор]({{< ref-fallback "library/pdf-export" >}}) | — Требуется стороннее приложение |
| Приватная синхронизация | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}); без запросов Electrum | 🟡 [Собственный Electrum или Blockbook](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) |
| Приватная синхронизация по умолчанию | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Серверы Trezor](https://trezor.io/guides/trezor-suite/connect-trezor-suite-to-your-own-node) |
| Плагины | ✅ [Плагины]({{< ref-fallback "plugins" >}}) | ❓ Не документировано |
| Открытый исходный код | ✅ [Открытый исходный код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Исходный код доступен](https://github.com/trezor/trezor-suite) |
| Подписанные релизы | ✅ [Подписанные релизы]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Не проверено |
| Воспроизводимые сборки | 🟡 [Linux; Windows (подпись удалена)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охвачена | ❓ Не проверено |
| Независимая проверка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Не проверено |
{ .table .table-striped .align-middle }

</div>

[Смотреть все сравнения кошельков]({{< ref-fallback "library/wallet-comparisons" >}})
