---
title: "Сравнение Bitcoin-Safe и Nunchuk"
description: "Сравните Bitcoin-Safe и Nunchuk по настройке кошелька, безопасности и поддерживаемым функциям."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| Функция | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| Настройка с одной подписью | ✅ [Мастер настройки]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Настройка кошелька |
| Настройка мультиподписи и тесты | ✅ [Тесты получения и отправки самому себе]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Настройка мультиподписи](https://resources.nunchuk.io/getting-started/multidevicemultisig/); тесты не проверены |
| Хранение ключей | ✅ [Аппаратное устройство для подписи]({{< ref-fallback "library/hardware-signer-only" >}}) требуется в основной сети | 🟡 Аппаратные или программные ключи |
| Поддержка аппаратных устройств | ✅ [Несколько производителей]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Несколько способов](https://nunchuk.io/learn/multi-vendor-multisig-guide); зависит от устройства |
| PDF-файл резервной копии мультиподписи | ✅ [Печатный дескриптор]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [Экспорт конфигурации](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ Нет встроенных политик | 🟡 [Наследование в блокчейне](https://nunchuk.io/en/faq) |
| Совместная работа подписантов | ✅ [Синхронизация и чат]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [Встроенный чат](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Приватная синхронизация | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}); без запросов Electrum | 🟡 [Собственный узел через Electrum](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| Приватная синхронизация по умолчанию | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Не проверено |
| Мультиподпись с сопровождением | ❌ Нет услуги сопровождения; [печатный обзор]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Платные планы с сопровождением](https://nunchuk.io/en/faq); бесплатный вариант самостоятельного управления |
| Плагины | ✅ [Плагины]({{< ref-fallback "plugins" >}}) | ❓ Не документировано |
| Открытый исходный код | ✅ [Открытый исходный код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Открытый исходный код](https://github.com/nunchuk-io/nunchuk-desktop) |
| Подписанные релизы | ✅ [Подписанные релизы]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Подписанные контрольные суммы](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Воспроизводимые сборки | 🟡 [Linux; Windows (подпись удалена)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охвачена | 🟡 [Инструкции для Linux](https://github.com/nunchuk-io/nunchuk-desktop) |
| Независимая проверка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): неоднозначные результаты |
{ .table .table-striped .align-middle }

</div>

[Все сравнения кошельков]({{< ref-fallback "library/wallet-comparisons" >}})
