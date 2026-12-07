---
title: "Bitcoin-Safe vs Liana"
description: "Compare Bitcoin-Safe e Liana quanto à configuração da carteira, à segurança e às funcionalidades suportadas."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| Funcionalidade | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuração da carteira |
| Configuração multisig e testes | ✅ [Testes de receção e de envio para si próprio]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Configuração de políticas; testes não verificados |
| Armazenamento de chaves | ✅ [Dispositivo de assinatura de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obrigatório na mainnet | 🟡 Chaves de hardware ou de software |
| Suporte de hardware | ✅ [Vários fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Dispositivos compatíveis com Miniscript |
| PDF de cópia de segurança multisig | ✅ [Descritor imprimível]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Ficheiro de descritor encriptado |
| Miniscript | ❌ Sem políticas nativas | ✅ [Políticas de despesa](https://lianawallet.com/) |
| Recuperação com bloqueio temporal | ❌ Apenas visão geral da herança | ✅ Caminhos de recuperação |
| Sincronização privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sem consultas Electrum | 🟡 Nó próprio; outros backends opcionais |
| Sincronização privada por predefinição | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Não verificado |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Não documentado |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Código aberto](https://github.com/wizardsardine/liana) |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Somas de verificação assinadas](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Compilações reproduzíveis | 🟡 [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não abrangido | 🟡 [Compilações Linux](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Windows e macOS sem assinatura |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})
