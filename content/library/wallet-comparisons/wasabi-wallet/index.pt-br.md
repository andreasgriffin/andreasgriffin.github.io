---
title: "Comparação entre Bitcoin-Safe e Wasabi Wallet"
description: "Compare o Bitcoin-Safe e o Wasabi Wallet em relação à configuração da carteira, à segurança e aos recursos compatíveis."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Recurso | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuração da carteira e do hardware |
| Configuração e testes de multisig | ✅ [Testes de recebimento e envio para si mesmo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ Sem multisig nativo |
| Armazenamento de chaves | ✅ [Dispositivo de assinatura por hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obrigatório na mainnet | 🟡 Hardware ou chaves quentes para CoinJoin |
| Suporte a hardware | ✅ [Vários fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); somente USB |
| PDF de backup de multisig | ✅ [Descritor imprimível]({{< ref-fallback "library/pdf-export" >}}) | — Sem multisig nativo |
| Sincronização privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sem consultas Electrum | ✅ [Filtros compactos](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| Sincronização privada por padrão | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ Filtros compactos |
| CoinJoin | ❌ Não incluído | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin com chave de hardware | — Sem CoinJoin | ❌ [Chaves quentes necessárias](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Não documentado |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Código aberto |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Não verificado |
| Compilações reproduzíveis | 🟡 [Linux; Windows (assinatura removida); macOS não contemplado]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [Instruções de compilação](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): resultados mistos |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})
