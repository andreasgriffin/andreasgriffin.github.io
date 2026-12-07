---
title: "Comparação entre Bitcoin-Safe e Sparrow Wallet"
description: "Compare Bitcoin-Safe e Sparrow Wallet em relação à configuração da carteira, à segurança e aos recursos compatíveis."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Recurso | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Configuração da carteira](https://sparrowwallet.com/docs/quick-start.html) |
| Configuração e testes multisig | ✅ [Testes de recebimento e envio para si mesmo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuração da carteira](https://sparrowwallet.com/features/); testes não verificados |
| Hardware e multisig | ✅ [Hardware e multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Hardware e multisig |
| Armazenamento de chaves | ✅ [Assinador de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) é necessário um assinador de hardware na mainnet | 🟡 Chaves de hardware ou software |
| PDF de backup multisig | ✅ [Descritor imprimível]({{< ref-fallback "library/pdf-export" >}}) | ✅ Descritor imprimível |
| Compartilhamento entre cosignatários | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 Compartilhe arquivos PSBT separadamente |
| Pesquisar carteiras abertas | ✅ [Pesquisar carteiras abertas]({{< ref-fallback "library/search" >}}) | ✅ [Pesquisar carteiras abertas](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| Análise de transações | ✅ Controle de moedas, [Fluxo de fundos]({{< ref-fallback "library/money-flow-diagram" >}}) e [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ Controle de moedas e Editor de transações |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❌ Apenas recursos integrados |
| Sincronização privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); Sem consultas Electrum | 🟡 Bitcoin Core ou Electrum próprio |
| Sincronização privada por padrão | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [Servidor público](https://sparrowwallet.com/docs/quick-start.html); Nó próprio opcional |
| Suporte a nó próprio | 🟡 [Peer ou servidor próprio]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core ou Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| Validação de nó completo | 🟡 O nó próprio valida; os filtros não | ✅ Via nó Bitcoin Core próprio |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Código aberto |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Manifesto assinado](https://sparrowwallet.com/download/) |
| Compilações reproduzíveis | 🟡 [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não contemplado | 🟡 [Binários](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); antes do empacotamento |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ Veja todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})
