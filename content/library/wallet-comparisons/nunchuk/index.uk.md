---
title: "Порівняння Bitcoin-Safe та Nunchuk"
description: "Порівняйте Bitcoin-Safe і Nunchuk за налаштуванням гаманця, безпекою та підтримуваними функціями."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| Функція | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| Налаштування з одним підписом | ✅ [Майстер налаштування]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Налаштування гаманця |
| Налаштування мультипідпису та тести | ✅ [Тести отримання та надсилання самому собі]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Налаштування мультипідпису](https://resources.nunchuk.io/getting-started/multidevicemultisig/); тести не перевірено |
| Зберігання ключів | ✅ [Апаратний пристрій для підпису]({{< ref-fallback "library/hardware-signer-only" >}}) обов’язковий у mainnet | 🟡 Апаратні або програмні ключі |
| Підтримка апаратних пристроїв | ✅ [Кілька виробників]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Кілька методів](https://nunchuk.io/learn/multi-vendor-multisig-guide); залежить від пристрою |
| PDF резервної копії мультипідпису | ✅ [Друкований дескриптор]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [Експорт конфігурації](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ Немає вбудованих політик | 🟡 [Спадкування в блокчейні](https://nunchuk.io/en/faq) |
| Співпраця співпідписантів | ✅ [Синхронізація та чат]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [Чат у застосунку](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Приватна синхронізація | ✅ [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}); без запитів Electrum | 🟡 [Власний вузол через Electrum](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| Приватна синхронізація за замовчуванням | ✅ [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Не перевірено |
| Мультипідпис із супроводом | ❌ Немає послуги супроводу; [друкований огляд]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Платні плани супроводу](https://nunchuk.io/en/faq); безкоштовний варіант самостійного керування |
| Плагіни | ✅ [Плагіни]({{< ref-fallback "plugins" >}}) | ❓ Не задокументовано |
| Відкритий код | ✅ [Відкритий код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Відкритий код](https://github.com/nunchuk-io/nunchuk-desktop) |
| Підписані релізи | ✅ [Підписані релізи]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Підписані контрольні суми](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Відтворювані збірки | 🟡 [Linux; Windows (підпис видалено)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охоплено | 🟡 [Інструкції для Linux](https://github.com/nunchuk-io/nunchuk-desktop) |
| Незалежна перевірка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): неоднозначні результати |
{ .table .table-striped .align-middle }

</div>

[Переглянути всі порівняння гаманців]({{< ref-fallback "library/wallet-comparisons" >}})
