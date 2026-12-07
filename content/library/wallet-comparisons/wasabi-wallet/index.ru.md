---
title: "Сравнение Bitcoin-Safe и Wasabi Wallet"
description: "Сравните Bitcoin-Safe и Wasabi Wallet по настройке кошелька, безопасности и поддерживаемым функциям."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Функция | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| Настройка с одной подписью | ✅ [Мастер настройки]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Настройка кошелька и аппаратного устройства |
| Настройка и тестирование мультиподписи | ✅ [Тесты получения и отправки самому себе]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ Нет встроенной поддержки мультиподписи |
| Хранение ключей | ✅ [Аппаратное устройство для подписи]({{< ref-fallback "library/hardware-signer-only" >}}) требуется в основной сети | 🟡 Аппаратное устройство или горячие ключи для CoinJoin |
| Поддержка аппаратных устройств | ✅ [Несколько производителей]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); только USB |
| PDF-файл резервной копии мультиподписи | ✅ [Печатный дескриптор]({{< ref-fallback "library/pdf-export" >}}) | — Нет встроенной поддержки мультиподписи |
| Приватная синхронизация | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}); без запросов Electrum | ✅ [Компактные фильтры](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| Приватная синхронизация по умолчанию | ✅ [Компактные фильтры]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ Компактные фильтры |
| CoinJoin | ❌ Не входит в комплект | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin с аппаратным ключом | — CoinJoin отсутствует | ❌ [Требуются горячие ключи](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Плагины | ✅ [Плагины]({{< ref-fallback "plugins" >}}) | ❓ Не документировано |
| Открытый исходный код | ✅ [Открытый исходный код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Открытый исходный код |
| Подписанные релизы | ✅ [Подписанные релизы]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Не проверено |
| Воспроизводимые сборки | 🟡 [Linux; Windows (подпись удалена); macOS не охватывается]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [Инструкции по сборке](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| Независимая проверка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): неоднозначные результаты |
{ .table .table-striped .align-middle }

</div>

[Все сравнения кошельков]({{< ref-fallback "library/wallet-comparisons" >}})
