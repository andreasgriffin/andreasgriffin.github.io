---
title: "Сравнение Bitcoin-Safe и BitBoxApp"
description: "Сравните Bitcoin-Safe и BitBoxApp по настройке кошелька, безопасности и поддерживаемым функциям."
draft: false
logo_url: "https://bitbox.swiss/assets/favicons/favicon-196-be2bf1dec26f852b949102c2bac31743.png"
logo_name: "BitBox"
---

# {{< page-title >}}

<div class="table-responsive">

| Функция | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BitBoxApp |
| --- | --- | --- |
| Настройка с одной подписью | ✅ [Мастер настройки]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Подсказки в приложении |
| Настройка и тесты мультиподписи | ✅ [Тесты получения и отправки самому себе]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Требуется стороннее приложение |
| Хранение ключей | ✅ [Аппаратный подписант]({{< ref-fallback "library/hardware-signer-only" >}}) обязателен в основной сети | ✅ Ключи на BitBox |
| Поддержка аппаратных устройств | ✅ [Несколько производителей]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Устройства BitBox |
| PDF резервной копии мультиподписи | ✅ [Печатный дескриптор]({{< ref-fallback "library/pdf-export" >}}) | — Требуется стороннее приложение |
| Приватная синхронизация | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}); без запросов Electrum | 🟡 [Собственный сервер Electrum](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing); удалите остальные серверы |
| Приватная синхронизация по умолчанию | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Серверы BitBox](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing) |
| Плагины | ✅ [Плагины]({{< ref-fallback "plugins" >}}) | ❓ Не документировано |
| Открытый исходный код | ✅ [Открытый исходный код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Открытый исходный код](https://bitbox.swiss/bitbox02/security-features/) |
| Подписанные релизы | ✅ [Подписанные релизы]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Не проверено |
| Воспроизводимые сборки | 🟡 [Linux; Windows (подпись удалена)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охватывается | ❓ Не проверено |
| Независимая проверка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Не проверено |
{ .table .table-striped .align-middle }

</div>

[Посмотреть все сравнения кошельков]({{< ref-fallback "library/wallet-comparisons" >}})
