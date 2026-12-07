---
title: "Bitcoin-Safe vs. Specter Desktop"
description: "Compare o Bitcoin-Safe e o Specter Desktop em termos de configuração da carteira, segurança e funcionalidades suportadas."
draft: false
logo_url: "https://specter.solutions/assets/Specter_logo_1756046218246-Cuyd3_u2.png"
logo_name: "Specter Desktop"
---

# {{< page-title >}}

<div class="table-responsive">

| Funcionalidade | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Specter Desktop |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuração do dispositivo e da carteira |
| Configuração e testes multisig | ✅ [Testes de receção e envio para si próprio]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Configuração da carteira e da cópia de segurança; testes não verificados |
| Hardware e multisig | ✅ [Hardware e multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Hardware e multisig |
| PDF de cópia de segurança multisig | ✅ [Descritor imprimível]({{< ref-fallback "library/pdf-export" >}}) | ✅ Cópia de segurança imprimível |
| Partilha com coassinantes | ✅ [Sincronização e Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ❓ Chat não documentado |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ✅ [Extensões](https://specter-desktop-docs.netlify.app/extensions/intro/) |
| Sincronização privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sem consultas Electrum | 🟡 Nó próprio ou servidor Electrum |
| Sincronização privada por predefinição | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Depende do backend; o Spectrum utiliza um servidor público |
| Suporte para nó próprio | 🟡 [Peer ou servidor próprio]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core ou Electrum](https://github.com/cryptoadvance/specter-desktop) |
| Validação por nó completo | 🟡 O nó próprio valida; os filtros não | ✅ Através do próprio nó Bitcoin Core |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Código aberto |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Não verificado |
| Compilações reproduzíveis | 🟡 [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não abrangido | ❌ Algumas compilações Linux são diferentes |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/specter/) |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})

