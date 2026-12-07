---
title: "Bitcoin-Safe vs. Blockstream Green"
description: "Compare o Bitcoin-Safe e o Blockstream Green quanto à configuração da carteira, segurança e funcionalidades suportadas."
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| Funcionalidade | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} aplicação Blockstream |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuração da carteira e do Jade |
| Configuração multisig e testes | ✅ [Testes de receção e de envio para si próprio]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuração de 2FA](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account); testes não verificados |
| Armazenamento de chaves | ✅ [dispositivo de assinatura de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obrigatório na mainnet | 🟡 chaves Jade ou de software |
| Suporte de hardware | ✅ [Vários fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade; varia consoante a plataforma |
| PDF de cópia de segurança multisig | ✅ [descritor imprimível]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Depende do tipo de conta |
| Sincronização privada | ✅ [filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sem consultas Electrum | 🟡 [servidor Electrum próprio](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) para assinatura única |
| Sincronização privada por predefinição | ✅ [filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ É necessária configuração |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Não documentado |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Código aberto](https://github.com/Blockstream/green_qt) |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Não verificado |
| Compilações reproduzíveis | 🟡 [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não abrangido | ❌ Algumas compilações Linux são diferentes |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})
