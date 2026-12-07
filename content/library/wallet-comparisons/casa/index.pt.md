---
title: "Bitcoin-Safe vs. Casa"
description: "Compare o Bitcoin-Safe e a Casa quanto à configuração multisig, privacidade, recuperação e custo."
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| Funcionalidade | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| Configuração de assinatura única | ✅ [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| Configuração e testes multisig | ✅ [Testes de receção e envio para si próprio]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Configuração guiada; testes não verificados |
| Assistência pessoal | 🟡 Guias; organize a sua própria ajuda | ✅ Incluída; varia consoante o plano |
| O fornecedor detém uma chave | ✅ Não; escolhe os detentores das chaves | 🟡 Sim; chave de recuperação |
| Gastar sem o fornecedor | ✅ Sim; os signatários escolhidos atingem o limite necessário | ✅ Sim, para cofres individuais |
| Sincronização privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sem consultas ao Electrum | ❓ O fornecedor trata dos dados da carteira |
| Sincronização privada por predefinição | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Método de sincronização não verificado |
| Privacidade | ✅ Não é necessária uma conta de custódia | 🟡 A conta e os dados da carteira são partilhados |
| Custo | ✅ Software gratuito; o hardware tem um custo adicional | 🟡 Cofre pago; Casa Pay gratuito |
| Herança | 🟡 [Visão geral imprimível]({{< ref-fallback "library/inheritance-export" >}}); sem serviço gerido | ✅ [Serviço de herança](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv); varia consoante o plano |
| Informações de recuperação | ✅ [PDF do descritor]({{< ref-fallback "library/pdf-export" >}}) e [visão geral da herança]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Recuperação soberana](https://casa.io/vault) |
| Código aberto | ✅ [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [Aplicação de código fechado](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| Versões assinadas | ✅ [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Não verificado |
| Compilações reproduzíveis | 🟡 [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não está abrangido | ❓ Não verificado |
| Verificação independente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({< ref "library/wallet-comparisons" >})
