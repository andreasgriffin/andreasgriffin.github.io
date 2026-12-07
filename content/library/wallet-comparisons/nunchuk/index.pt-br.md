---
title: "Comparação entre Bitcoin-Safe e Nunchuk"
description: "Compare Bitcoin-Safe e Nunchuk em relação à configuração da carteira, segurança e recursos compatíveis."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| Recurso | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuração da carteira |
| Configuração multisig e testes | ✅ [Testes de recebimento e envio para si mesmo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuração multisig](https://resources.nunchuk.io/getting-started/multidevicemultisig/); testes não verificados |
| Armazenamento de chaves | ✅ [Assinador de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obrigatório na mainnet | 🟡 Chaves de hardware ou software |
| Suporte a hardware | ✅ [Vários fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Vários métodos](https://nunchuk.io/learn/multi-vendor-multisig-guide); varia conforme o dispositivo |
| PDF de backup multisig | ✅ [Descritor imprimível]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [Exportação da configuração](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ Sem políticas nativas | 🟡 [Herança on-chain](https://nunchuk.io/en/faq) |
| Colaboração entre coassinantes | ✅ [Sincronização e chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [Chat no aplicativo](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Sincronização privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sem consultas Electrum | 🟡 [Nó próprio via Electrum](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| Sincronização privada por padrão | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Não verificado |
| Multisig assistida | ❌ Sem serviço de assistência; [visão geral imprimível]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Planos de assistência pagos](https://nunchuk.io/en/faq); opção gratuita autogerenciada |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Não documentado |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Código aberto](https://github.com/nunchuk-io/nunchuk-desktop) |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Hashes assinados](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Compilações reproduzíveis | 🟡 [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não contemplado | 🟡 [Instruções para Linux](https://github.com/nunchuk-io/nunchuk-desktop) |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): resultados mistos |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})
