---
title: "Bitcoin-Safe и Casa: сравнение"
description: "Сравните Bitcoin-Safe и Casa по настройке мультиподписи, конфиденциальности, восстановлению и стоимости."
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| Характеристика | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| Настройка с одной подписью | ✅ [Мастер настройки]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| Настройка мультиподписи и тесты | ✅ [Тесты получения и отправки самому себе]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Настройка с сопровождением; тесты не проверены |
| Персональная помощь | 🟡 Руководства; помощь нужно организовать самостоятельно | ✅ Включена; зависит от тарифа |
| Провайдер хранит ключ | ✅ Нет; вы сами выбираете держателей ключей | 🟡 Да; ключ восстановления |
| Тратить без участия провайдера | ✅ Да; выбранные подписанты достигают порогового значения | ✅ Да, для отдельных хранилищ |
| Приватная синхронизация | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}); без запросов к Electrum | ❓ Провайдер обрабатывает данные кошелька |
| Приватная синхронизация по умолчанию | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Метод синхронизации не проверен |
| Конфиденциальность | ✅ Аккаунт с хранением средств не требуется | 🟡 Данные аккаунта и кошелька передаются |
| Стоимость | ✅ Бесплатное ПО; оборудование оплачивается отдельно | 🟡 Платное хранилище; Casa Pay бесплатно |
| Наследование | 🟡 [Версия для печати]({{< ref-fallback "library/inheritance-export" >}}); управляемого сервиса нет | ✅ [Сервис наследования](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv); зависит от тарифа |
| Информация для восстановления | ✅ [PDF с дескриптором]({{< ref-fallback "library/pdf-export" >}}) и [обзор наследования]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Самостоятельное восстановление](https://casa.io/vault) |
| Открытый исходный код | ✅ [Открытый исходный код](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [Приложение с закрытым исходным кодом](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| Подписанные релизы | ✅ [Подписанные релизы]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Не проверено |
| Воспроизводимые сборки | 🟡 [Linux; Windows (подпись удалена)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охвачен | ❓ Не проверено |
| Независимая проверка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[Посмотреть все сравнения кошельков]({< ref "library/wallet-comparisons" >})
