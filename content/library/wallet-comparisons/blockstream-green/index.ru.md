---
title: "Bitcoin-Safe и Blockstream Green: сравнение"
description: "Сравните Bitcoin-Safe и Blockstream Green по настройке кошелька, безопасности и поддерживаемым функциям."
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| Возможность | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} приложение Blockstream |
| --- | --- | --- |
| Настройка с одной подписью | ✅ [Мастер настройки]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Настройка кошелька и Jade |
| Настройка мультиподписи и тесты | ✅ [Тесты получения и отправки самому себе]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Настройка 2FA](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account); тесты не проверены |
| Хранение ключей | ✅ [аппаратный подписант]({{< ref-fallback "library/hardware-signer-only" >}}) обязательно в основной сети | 🟡 ключи Jade или программные ключи |
| Поддержка аппаратных устройств | ✅ [Несколько производителей]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade; зависит от платформы |
| PDF-файл резервной копии мультиподписи | ✅ [Дескриптор для печати]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Зависит от типа аккаунта |
| Приватная синхронизация | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}); без запросов Electrum | 🟡 [Собственный сервер Electrum](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) для кошельков с одной подписью |
| Приватная синхронизация по умолчанию | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ Требуется настройка |
| Плагины | ✅ [Плагины]({{< ref-fallback "plugins" >}}) | ❓ Не документировано |
| Открытый исходный код | ✅ [Открытый исходный код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Открытый исходный код](https://github.com/Blockstream/green_qt) |
| Подписанные релизы | ✅ [Подписанные релизы]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Не проверено |
| Воспроизводимые сборки | 🟡 [Linux; Windows (подпись удалена)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охватывается | ❌ Некоторые сборки Linux отличаются |
| Независимая проверка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[Посмотреть все сравнения кошельков]({{< ref-fallback "library/wallet-comparisons" >}})
