---
title: "Bitcoin-Safe vs BlueWallet"
description: "Compare Bitcoin-Safe e BlueWallet em relação à configuração da carteira, segurança e recursos compatíveis."
draft: false
logo_url: "https://bluewallet.io/uploads/favicon.png"
logo_name: "BlueWallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Recurso | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BlueWallet |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuração da carteira |
| Configuração multisig e testes | ✅ [Testes de recebimento e envio para si mesmo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuração do Vault](https://bluewallet.io/docs/multisig-wallet/); testes não verificados |
| Armazenamento de chaves | ✅ [Dispositivo de assinatura de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obrigatório na mainnet | 🟡 Chaves de software ou hardware |
| Suporte a hardware | ✅ [Vários fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Dispositivos de assinatura PSBT](https://bluewallet.io/docs/multisig-wallet/) |
| PDF de backup multisig | ✅ [Descritor imprimível]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Backups do Vault e watch-only |
| Sincronização privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sem consultas ao Electrum | 🟡 [Servidor Electrum próprio](https://bluewallet.io/desktop-bitcoin-wallet/) |
| Sincronização privada por padrão | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Não verificado |
| Plugins | ✅ [Plugins]({{< ref-fallback "plugins" >}}) | ❓ Não documentado |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Código aberto](https://github.com/BlueWallet/BlueWallet) |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Não verificado |
| Compilações reproduzíveis | 🟡 [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não contemplado | 🟡 Android: varia conforme a origem |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/mobile/io.bluewallet.bluewallet/): Resultados mistos |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})

