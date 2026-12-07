---
title: "Сравнение Bitcoin-Safe и Ledger Wallet"
description: "Сравните Bitcoin-Safe и Ledger Wallet по настройке кошелька, безопасности и поддерживаемым функциям."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| Функция | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| Настройка с одной подписью | ✅ [Мастер настройки]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Настройка устройства и учётной записи |
| Настройка и тестирование мультиподписи | ✅ [Тесты получения и отправки самому себе]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Требуется стороннее приложение |
| Хранение ключей | ✅ [Аппаратное устройство для подписи]({{< ref-fallback "library/hardware-signer-only" >}}) требуется в основной сети | ✅ Ключи на Ledger |
| Поддержка аппаратных устройств | ✅ [Несколько производителей]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Устройства Ledger |
| PDF-файл резервной копии мультиподписи | ✅ [Печатаемый дескриптор]({{< ref-fallback "library/pdf-export" >}}) | — Требуется стороннее приложение |
| Приватная синхронизация | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}); Без запросов Electrum | ❌ [Обозреватели Ledger](https://support.ledger.com/article/360012207759-zd); [Собственный узел не поддерживается](https://support.ledger.com/article/360017551659-zd) |
| Приватная синхронизация по умолчанию | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Обозреватели Ledger](https://support.ledger.com/article/360012207759-zd) |
| Плагины | ✅ [Плагины]({{< ref-fallback "plugins" >}}) | ❓ Не документировано |
| Открытый исходный код | ✅ [Открытый исходный код](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [Исходный код доступен](https://github.com/LedgerHQ/ledger-live); Лицензия не проверена |
| Подписанные релизы | ✅ [Подписанные релизы]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Не проверено |
| Воспроизводимые сборки | 🟡 [Linux; Windows (подпись удалена)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охватывается | ❓ Не проверено |
| Независимая проверка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Не проверено |
{ .table .table-striped .align-middle }

</div>

[См. все сравнения кошельков]({{< ref-fallback "library/wallet-comparisons" >}})
