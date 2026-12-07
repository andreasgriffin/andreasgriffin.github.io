---
title: "Comparação entre Bitcoin-Safe e Sparrow Wallet"
description: "Compare o Bitcoin-Safe e o Sparrow Wallet quanto à configuração da carteira, segurança e funcionalidades suportadas."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Funcionalidade | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Configuração da carteira](https://sparrowwallet.com/docs/quick-start.html) |
| Configuração e testes multisig | ✅ [Testes de receção e envio para si próprio]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuração da carteira](https://sparrowwallet.com/features/); testes não verificados |
| Hardware e multisig | ✅ [Hardware e multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Hardware e multisig |
| Armazenamento de chaves | ✅ [Assinador de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) É necessário um assinador de hardware na mainnet | 🟡 Chaves de hardware ou de software |
| PDF de cópia de segurança multisig | ✅ [Descritor imprimível]({{< ref-fallback "library/pdf-export" >}}) | ✅ Descritor imprimível |
| Partilha entre coassinantes | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 Partilhar ficheiros PSBT separadamente |
| Pesquisar carteiras abertas | ✅ [Pesquisar carteiras abertas]({{< ref-fallback "library/search" >}}) | ✅ [Pesquisar carteiras abertas](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| Análise de transações | ✅ Controlo de moedas, [Fluxo de fundos]({{< ref-fallback "library/money-flow-diagram" >}}) e [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ Controlo de moedas e Editor de transações |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❌ Apenas funcionalidades integradas |
| Sincronização privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); Sem consultas Electrum | 🟡 Bitcoin Core ou Electrum próprios |
| Sincronização privada por predefinição | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [Servidor público](https://sparrowwallet.com/docs/quick-start.html); Nó próprio opcional |
| Suporte para nó próprio | 🟡 [Peer ou servidor próprio]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core ou Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| Validação por nó completo | 🟡 O nó próprio valida; os filtros não | ✅ Através do nó Bitcoin Core próprio |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Código aberto |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Manifesto assinado](https://sparrowwallet.com/download/) |
| Compilações reproduzíveis | 🟡 [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não abrangido | 🟡 [Binários](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); antes do empacotamento |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})
