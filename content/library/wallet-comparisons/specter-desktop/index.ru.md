---
title: "Bitcoin-Safe и Specter Desktop: сравнение"
description: "Сравните Bitcoin-Safe и Specter Desktop по настройке кошелька, безопасности и поддерживаемым функциям."
draft: false
logo_url: "https://specter.solutions/assets/Specter_logo_1756046218246-Cuyd3_u2.png"
logo_name: "Specter Desktop"
---

# {{< page-title >}}

<div class="table-responsive">

| Функция | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Specter Desktop |
| --- | --- | --- |
| Настройка с одной подписью | ✅ [Мастер настройки]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Настройка устройства и кошелька |
| Настройка и тестирование мультиподписи | ✅ [Тесты получения и отправки самому себе]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Настройка кошелька и резервной копии; тесты не проверены |
| Аппаратные устройства и мультиподпись | ✅ [Аппаратные устройства и мультиподпись]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Аппаратные устройства и мультиподпись |
| PDF-файл резервной копии мультиподписи | ✅ [Печатаемый дескриптор]({{< ref-fallback "library/pdf-export" >}}) | ✅ Печатная резервная копия |
| Обмен данными с со-подписантами | ✅ [Синхронизация и чат]({{< ref-fallback "plugins/sync-chat" >}}) | ❓ Чат не документирован |
| Плагины | ✅ [Плагины]({{< ref-fallback "plugins" >}}) | ✅ [Расширения](https://specter-desktop-docs.netlify.app/extensions/intro/) |
| Приватная синхронизация | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}); без запросов Electrum | 🟡 Собственный узел или сервер Electrum |
| Приватная синхронизация по умолчанию | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Зависит от бэкенда; Spectrum использует публичный сервер |
| Поддержка собственного узла | 🟡 [Собственный узел или сервер]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core или Electrum](https://github.com/cryptoadvance/specter-desktop) |
| Проверка полным узлом | 🟡 Собственный узел проверяет; фильтры — нет | ✅ Через собственный узел Bitcoin Core |
| Открытый исходный код | ✅ [Открытый исходный код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Открытый исходный код |
| Подписанные релизы | ✅ [Подписанные релизы]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Не проверено |
| Воспроизводимые сборки | 🟡 [Linux; Windows (подпись удалена)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охвачен | ❌ Некоторые сборки Linux отличаются |
| Независимая проверка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/specter/) |
{ .table .table-striped .align-middle }

</div>

[Посмотреть все сравнения кошельков]({{< ref-fallback "library/wallet-comparisons" >}})

