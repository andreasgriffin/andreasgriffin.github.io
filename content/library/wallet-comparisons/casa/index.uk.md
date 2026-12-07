---
title: "Bitcoin-Safe і Casa: порівняння"
description: "Порівняйте Bitcoin-Safe і Casa за налаштуванням мультипідпису, конфіденційністю, відновленням і вартістю."
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| Характеристика | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| Налаштування з одним підписом | ✅ [Майстер налаштування]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| Налаштування мультипідпису й тести | ✅ [Тести отримання та надсилання самому собі]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Налаштування з інструкціями; тести не перевірено |
| Персональна допомога | 🟡 Посібники; допомогу потрібно організувати самостійно | ✅ Включена; залежить від тарифу |
| Провайдер зберігає ключ | ✅ Ні; ви самі обираєте власників ключів | 🟡 Так; ключ відновлення |
| Витрачання без провайдера | ✅ Так; вибрані підписанти досягають необхідного порога | ✅ Так, для окремих сховищ |
| Приватна синхронізація | ✅ [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}); без запитів до Electrum | ❓ Провайдер обробляє дані гаманця |
| Приватна синхронізація за замовчуванням | ✅ [Компактні фільтри]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Метод синхронізації не перевірено |
| Конфіденційність | ✅ Кастодіальний обліковий запис не потрібен | 🟡 Дані облікового запису й гаманця передаються |
| Вартість | ✅ Безкоштовне ПЗ; обладнання оплачується окремо | 🟡 Платне сховище; Casa Pay безкоштовний |
| Спадкування | 🟡 [Огляд для друку]({{< ref-fallback "library/inheritance-export" >}}); керованого сервісу немає | ✅ [Сервіс спадкування](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv); залежить від тарифу |
| Інформація для відновлення | ✅ [PDF із дескриптором]({{< ref-fallback "library/pdf-export" >}}) та [огляд спадкування]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Самостійне відновлення](https://casa.io/vault) |
| Відкритий код | ✅ [Відкритий код](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [Застосунок із закритим кодом](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| Підписані релізи | ✅ [Підписані релізи]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Не перевірено |
| Відтворювані збірки | 🟡 [Linux; Windows (підпис видалено)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS не охоплено | ❓ Не перевірено |
| Незалежна перевірка | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[Переглянути всі порівняння гаманців]({< ref "library/wallet-comparisons" >})
