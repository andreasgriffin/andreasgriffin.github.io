---
title: "Comparação entre Bitcoin-Safe e Ledger Wallet"
description: "Compare o Bitcoin-Safe e o Ledger Wallet quanto à configuração da carteira, à segurança e às funcionalidades suportadas."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| Funcionalidade | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuração do dispositivo e da conta |
| Configuração e testes multisig | ✅ [Testes de receção e envio para si próprio]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 É necessária uma aplicação de terceiros |
| Armazenamento de chaves | ✅ [Dispositivo de assinatura de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obrigatório na mainnet | ✅ Chaves na Ledger |
| Suporte de hardware | ✅ [Vários fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Dispositivos Ledger |
| PDF de cópia de segurança multisig | ✅ [Descritor imprimível]({{< ref-fallback "library/pdf-export" >}}) | — É necessária uma aplicação de terceiros |
| Sincronização privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); Sem consultas Electrum | ❌ [Exploradores da Ledger](https://support.ledger.com/article/360012207759-zd); [Nó próprio não suportado](https://support.ledger.com/article/360017551659-zd) |
| Sincronização privada por predefinição | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Exploradores da Ledger](https://support.ledger.com/article/360012207759-zd) |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Não documentado |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [Código-fonte disponível](https://github.com/LedgerHQ/ledger-live); Licença não verificada |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Não verificado |
| Compilações reproduzíveis | 🟡 [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não abrangido | ❓ Não verificado |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Não verificado |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})
