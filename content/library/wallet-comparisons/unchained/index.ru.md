---
title: "Сравнение Bitcoin-Safe и Unchained"
description: "Сравните Bitcoin-Safe и Unchained по настройке мультиподписи, конфиденциальности, восстановлению и стоимости."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| Функция | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| Настройка с одной подписью | [Мастер настройки]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | Подключение с акцентом на мультиподпись |
| Настройка и тестирование мультиподписи | [Тесты получения и отправки самому себе]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [Руководство по настройке](https://diy.unchained.com/build-a-vault); тесты не проверены |
| Персональная помощь | Руководства; помощь организуйте самостоятельно | Доступна персональная поддержка консьерж-службы |
| Провайдер хранит ключ | Нет; вы сами выбираете держателей ключей | Да; один ключ хранилища |
| Тратить без провайдера | Да; выбранные подписанты достигают порогового значения | Да; клиент хранит два ключа |
| Приватная синхронизация | [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}); без запросов Electrum | Провайдер получает открытые ключи |
| Приватная синхронизация по умолчанию | [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}) | Метод синхронизации не проверен |
| Конфиденциальность | Аккаунт кастодиального хранения не требуется | Аккаунт, удостоверение личности и открытые ключи |
| Стоимость | Бесплатное ПО; аппаратные устройства оплачиваются отдельно | Платное хранилище; услуги консьержа оплачиваются отдельно |
| Наследование | [Обзор для печати]({{< ref-fallback "library/inheritance-export" >}}); без управляемого сервиса | [Протокол наследования](https://help.unchained.com/unchained-inheritance-materials) |
| Информация для восстановления | [PDF с дескриптором]({{< ref-fallback "library/pdf-export" >}}) и [обзор наследования]({{< ref-fallback "library/inheritance-export" >}}) | Файл конфигурации и [Caravan](https://help.unchained.com/what-is-caravan) |
| Открытый исходный код | [Открытый исходный код](https://github.com/andreasgriffin/bitcoin-safe) | Хостинговая платформа; [Caravan](https://help.unchained.com/what-is-caravan) имеет открытый исходный код |
| Подписанные релизы | [Подписанные релизы]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Хостинговый сервис |
| Воспроизводимые сборки | [Linux; Windows (подпись удалена)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охвачена | — Хостинговый сервис |
| Независимая проверка | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Хостинговый сервис |
{ .table .table-striped .align-middle }

</div>

[Посмотреть все сравнения кошельков]({{< ref-fallback "library/wallet-comparisons" >}})
