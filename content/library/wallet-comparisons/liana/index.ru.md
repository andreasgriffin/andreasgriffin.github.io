---
title: "Bitcoin-Safe vs Liana"
description: "Сравните Bitcoin-Safe и Liana по настройке кошелька, безопасности и поддерживаемым функциям."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| Функция | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| Настройка с одной подписью | ✅ [Мастер настройки]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Настройка кошелька |
| Настройка мультиподписи и тесты | ✅ [Тесты получения и отправки самому себе]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Настройка политики; тесты не проверены |
| Хранение ключей | ✅ [Аппаратное устройство для подписи]({{< ref-fallback "library/hardware-signer-only" >}}) обязательно в основной сети | 🟡 Аппаратные или программные ключи |
| Поддержка аппаратных устройств | ✅ [Несколько производителей]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Устройства, совместимые с Miniscript |
| PDF-файл резервной копии мультиподписи | ✅ [Печатаемый дескриптор]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Зашифрованный файл дескриптора |
| Miniscript | ❌ Нет встроенных политик | ✅ [Политики расходования](https://lianawallet.com/) |
| Восстановление с временной блокировкой | ❌ Только обзор наследования | ✅ Пути восстановления |
| Приватная синхронизация | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}); без запросов Electrum | 🟡 Собственный узел; другие бэкенды необязательны |
| Приватная синхронизация по умолчанию | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Не проверено |
| Плагины | ✅ [Плагины]({{< ref-fallback "plugins" >}}) | ❓ Не документировано |
| Открытый исходный код | ✅ [Открытый исходный код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Открытый исходный код](https://github.com/wizardsardine/liana) |
| Подписанные релизы | ✅ [Подписанные релизы]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Подписанные контрольные суммы](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Воспроизводимые сборки | 🟡 [Linux; Windows (подпись удалена)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охвачена | 🟡 [Сборки для Linux](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Windows и macOS без подписи |
| Независимая проверка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[Смотреть все сравнения кошельков]({{< ref-fallback "library/wallet-comparisons" >}})
