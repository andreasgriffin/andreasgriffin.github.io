---
title: "Bitcoin-Safe vs Liana"
description: "Порівняйте Bitcoin-Safe і Liana за налаштуванням гаманця, безпекою та підтримуваними функціями."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| Функція | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| Налаштування з одним підписом | ✅ [Майстер налаштування]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Налаштування гаманця |
| Налаштування мультипідпису та тести | ✅ [Тести отримання та надсилання самому собі]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Налаштування політики; тести не перевірено |
| Зберігання ключів | ✅ [Апаратний пристрій для підпису]({{< ref-fallback "library/hardware-signer-only" >}}) обов’язковий у mainnet | 🟡 Апаратні або програмні ключі |
| Підтримка апаратних пристроїв | ✅ [Кілька виробників]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Пристрої, сумісні з Miniscript |
| PDF-резервна копія мультипідпису | ✅ [Друкований дескриптор]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Зашифрований файл дескриптора |
| Miniscript | ❌ Немає вбудованих політик | ✅ [Політики витрачання](https://lianawallet.com/) |
| Відновлення з часовим блокуванням | ❌ Лише огляд спадкування | ✅ Шляхи відновлення |
| Приватна синхронізація | ✅ [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}); без запитів Electrum | 🟡 Власний вузол; інші бекенди необов’язкові |
| Приватна синхронізація за замовчуванням | ✅ [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Не перевірено |
| Плагіни | ✅ [Плагіни]({{< ref-fallback "plugins" >}}) | ❓ Не задокументовано |
| Відкритий код | ✅ [Відкритий код](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Відкритий код](https://github.com/wizardsardine/liana) |
| Підписані релізи | ✅ [Підписані релізи]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Підписані контрольні суми](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Відтворювані збірки | 🟡 [Linux; Windows (підпис видалено)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охоплено | 🟡 [Збірки Linux](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Windows і macOS без підпису |
| Незалежна перевірка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[Переглянути всі порівняння гаманців]({{< ref-fallback "library/wallet-comparisons" >}})
