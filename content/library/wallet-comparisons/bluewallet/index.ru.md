---
title: "Bitcoin-Safe vs BlueWallet"
description: "Сравните Bitcoin-Safe и BlueWallet по настройке кошелька, безопасности и поддерживаемым функциям."
draft: false
logo_url: "https://bluewallet.io/uploads/favicon.png"
logo_name: "BlueWallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Функция | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BlueWallet |
| --- | --- | --- |
| Настройка с одной подписью | ✅ [Мастер настройки]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Настройка кошелька |
| Настройка мультиподписи и тесты | ✅ [Тесты получения и отправки самому себе]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Настройка Vault](https://bluewallet.io/docs/multisig-wallet/); тесты не проверены |
| Хранение ключей | ✅ [Аппаратное устройство для подписи]({{< ref-fallback "library/hardware-signer-only" >}}) обязательно в основной сети | 🟡 Программные или аппаратные ключи |
| Поддержка аппаратных устройств | ✅ [Несколько производителей]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Устройства для подписи PSBT](https://bluewallet.io/docs/multisig-wallet/) |
| PDF-файл резервной копии мультиподписи | ✅ [Печатный дескриптор]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Резервные копии Vault и кошелька только для просмотра |
| Приватная синхронизация | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}); без запросов к Electrum | 🟡 [Собственный сервер Electrum](https://bluewallet.io/desktop-bitcoin-wallet/) |
| Приватная синхронизация по умолчанию | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Не проверено |
| Плагины | ✅ [Плагины]({{< ref-fallback "plugins" >}}) | ❓ Не документировано |
| Открытый исходный код | ✅ [Открытый исходный код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Открытый исходный код](https://github.com/BlueWallet/BlueWallet) |
| Подписанные релизы | ✅ [Подписанные релизы]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Не проверено |
| Воспроизводимые сборки | 🟡 [Linux; Windows (подпись удалена)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охвачен | 🟡 Android: зависит от источника |
| Независимая проверка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/mobile/io.bluewallet.bluewallet/): Неоднозначные результаты |
{ .table .table-striped .align-middle }

</div>

[Смотреть все сравнения кошельков]({{< ref-fallback "library/wallet-comparisons" >}})

