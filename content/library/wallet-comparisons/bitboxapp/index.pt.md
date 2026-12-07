---
title: "Comparação entre Bitcoin-Safe e BitBoxApp"
description: "Compare Bitcoin-Safe e BitBoxApp em termos de configuração da carteira, segurança e funcionalidades suportadas."
draft: false
logo_url: "https://bitbox.swiss/assets/favicons/favicon-196-be2bf1dec26f852b949102c2bac31743.png"
logo_name: "BitBox"
---

# {{< page-title >}}

<div class="table-responsive">

| Funcionalidade | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BitBoxApp |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Orientação na aplicação |
| Configuração e testes multisig | ✅ [Testes de receção e envio para si próprio]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 É necessária uma aplicação de terceiros |
| Armazenamento de chaves | ✅ [Dispositivo de assinatura de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obrigatório na mainnet | ✅ Chaves na BitBox |
| Suporte de hardware | ✅ [Vários fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Dispositivos BitBox |
| PDF de cópia de segurança multisig | ✅ [Descritor imprimível]({{< ref-fallback "library/pdf-export" >}}) | — É necessária uma aplicação de terceiros |
| Sincronização privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sem consultas Electrum | 🟡 [Servidor Electrum próprio](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing); remova os outros servidores |
| Sincronização privada por predefinição | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Servidores BitBox](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing) |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Não documentado |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Código aberto](https://bitbox.swiss/bitbox02/security-features/) |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Não verificado |
| Compilações reproduzíveis | 🟡 [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não abrangido | ❓ Não verificado |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Não verificado |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})
