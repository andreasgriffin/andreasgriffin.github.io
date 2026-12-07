---
title: "Comparação entre Bitcoin-Safe e BitBoxApp"
description: "Compare Bitcoin-Safe e BitBoxApp em relação à configuração da carteira, à segurança e aos recursos compatíveis."
draft: false
logo_url: "https://bitbox.swiss/assets/favicons/favicon-196-be2bf1dec26f852b949102c2bac31743.png"
logo_name: "BitBox"
---

# {{< page-title >}}

<div class="table-responsive">

| Recurso | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BitBoxApp |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Orientação no aplicativo |
| Configuração e testes multisig | ✅ [Testes de recebimento e envio para si mesmo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 É necessário um app de terceiros |
| Armazenamento de chaves | ✅ [Assinador de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obrigatório na mainnet | ✅ Chaves na BitBox |
| Suporte a hardware | ✅ [Vários fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Dispositivos BitBox |
| PDF de backup multisig | ✅ [Descritor imprimível]({{< ref-fallback "library/pdf-export" >}}) | — É necessário um app de terceiros |
| Sincronização privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sem consultas Electrum | 🟡 [Servidor Electrum próprio](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing); remova os outros servidores |
| Sincronização privada por padrão | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Servidores da BitBox](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing) |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Não documentado |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Código aberto](https://bitbox.swiss/bitbox02/security-features/) |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Não verificado |
| Compilações reproduzíveis | 🟡 [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não contemplado | ❓ Não verificado |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Não verificado |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})
