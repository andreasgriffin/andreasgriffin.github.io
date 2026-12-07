---
title: "Bitcoin-Safe vs. Casa"
description: "Compare Bitcoin-Safe e Casa em relação à configuração multisig, privacidade, recuperação e custo."
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| Recurso | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| Configuração e testes multisig | ✅ [Testes de recebimento e envio para si mesmo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Configuração guiada; testes não verificados |
| Assistência pessoal | 🟡 Guias; organize sua própria ajuda | ✅ Incluída; varia conforme o plano |
| O provedor mantém uma chave | ✅ Não; você escolhe os detentores das chaves | 🟡 Sim; chave de recuperação |
| Gastar sem o provedor | ✅ Sim; os signatários escolhidos atingem o limite necessário | ✅ Sim, para cofres individuais |
| Sincronização privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sem consultas ao Electrum | ❓ O provedor processa os dados da carteira |
| Sincronização privada por padrão | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Método de sincronização não verificado |
| Privacidade | ✅ Não é necessária uma conta de custódia | 🟡 Conta e dados da carteira são compartilhados |
| Custo | ✅ Software gratuito; hardware tem custo extra | 🟡 Cofre pago; Casa Pay gratuito |
| Herança | 🟡 [Visão geral para impressão]({{< ref-fallback "library/inheritance-export" >}}); sem serviço gerenciado | ✅ [Serviço de herança](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv); varia conforme o plano |
| Informações de recuperação | ✅ [PDF do descritor]({{< ref-fallback "library/pdf-export" >}}) e [visão geral da herança]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Recuperação soberana](https://casa.io/vault) |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [Aplicativo de código fechado](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Não verificado |
| Builds reproduzíveis | 🟡 [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não é contemplado | ❓ Não verificado |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})
