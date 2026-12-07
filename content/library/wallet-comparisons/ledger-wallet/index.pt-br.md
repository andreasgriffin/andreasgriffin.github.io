---
title: "Comparação entre Bitcoin-Safe e Ledger Wallet"
description: "Compare Bitcoin-Safe e Ledger Wallet em relação à configuração da carteira, à segurança e aos recursos compatíveis."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| Recurso | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuração do dispositivo e da conta |
| Configuração e testes multisig | ✅ [Testes de recebimento e envio para si mesmo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 É necessário um aplicativo de terceiros |
| Armazenamento de chaves | ✅ [Dispositivo de assinatura de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obrigatório na mainnet | ✅ Chaves na Ledger |
| Suporte a hardware | ✅ [Vários fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Dispositivos Ledger |
| PDF de backup multisig | ✅ [Descritor imprimível]({{< ref-fallback "library/pdf-export" >}}) | — É necessário um aplicativo de terceiros |
| Sincronização privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); Sem consultas Electrum | ❌ [Exploradores da Ledger](https://support.ledger.com/article/360012207759-zd); [Nó próprio não compatível](https://support.ledger.com/article/360017551659-zd) |
| Sincronização privada por padrão | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Exploradores da Ledger](https://support.ledger.com/article/360012207759-zd) |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Não documentado |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [Código-fonte disponível](https://github.com/LedgerHQ/ledger-live); Licença não verificada |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Não verificado |
| Compilações reproduzíveis | 🟡 [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não contemplado | ❓ Não verificado |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Não verificado |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})
