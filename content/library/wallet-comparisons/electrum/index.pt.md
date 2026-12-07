---
title: "Bitcoin-Safe vs. Electrum"
description: "Compare o Bitcoin-Safe e o Electrum no que diz respeito à configuração da carteira, à segurança e às funcionalidades suportadas."
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| Funcionalidade | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Assistente da carteira |
| Configuração multisig e testes | ✅ [Testes de receção e envio para si próprio]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [Configuração manual](https://electrum.readthedocs.io/en/latest/multisig.html): uma carteira por signatário; troque as chaves públicas |
| Hardware e multisig | ✅ [Hardware e multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Hardware e multisig |
| Armazenamento de chaves | ✅ [Dispositivo de assinatura de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obrigatório na mainnet | 🟡 Chaves de hardware ou software |
| Pagamentos Lightning | ❌ Apenas on-chain | ✅ Lightning |
| Partilha entre cosignatários | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Plugins de cosignatários |
| Sincronização de etiquetas | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Plugin LabelSync |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ✅ [Plugins](https://plugins.electrum.org/) |
| Sincronização privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sem consultas ao Electrum | 🟡 Servidor Electrum próprio |
| Sincronização privada por predefinição | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 Servidor público por predefinição |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Código aberto |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Assinado](https://electrum.org/download.html) |
| Compilações reproduzíveis | 🟡 [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não abrangido | ✅ [Compilações de lançamento](https://electrum.org/download.html) |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})
