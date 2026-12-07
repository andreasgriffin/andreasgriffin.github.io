---
title: "Comparação entre Bitcoin-Safe e Unchained"
description: "Compare Bitcoin-Safe e Unchained em termos de configuração multisig, privacidade, recuperação e custo."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| Funcionalidade | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| Configuração de assinatura única | [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | Integração inicial centrada em multisig |
| Configuração e testes multisig | [Testes de receção e de envio para si próprio]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [Guia de configuração](https://diy.unchained.com/build-a-vault); testes não verificados |
| Assistência pessoal | Guias; organize a ajuda por sua conta | Apoio de concierge disponível |
| O fornecedor detém uma chave | Não; escolhe os detentores das chaves | Sim; uma chave do cofre |
| Gastar sem o fornecedor | Sim; os signatários escolhidos atingem o limiar | Sim; o cliente detém duas chaves |
| Sincronização privada | [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sem consultas Electrum | O fornecedor recebe chaves públicas |
| Sincronização privada por predefinição | [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | Método de sincronização não verificado |
| Privacidade | Não é necessária uma conta de custódia | Conta, documento de identificação e chaves públicas |
| Custo | Software gratuito; o hardware tem um custo adicional | Cofre pago; concierge com custo adicional |
| Herança | [Resumo imprimível]({{< ref-fallback "library/inheritance-export" >}}); sem serviço gerido | [Protocolo de herança](https://help.unchained.com/unchained-inheritance-materials) |
| Informações de recuperação | [PDF do descritor]({{< ref-fallback "library/pdf-export" >}}) e [resumo da herança]({{< ref-fallback "library/inheritance-export" >}}) | Ficheiro de configuração e [Caravan](https://help.unchained.com/what-is-caravan) |
| Código aberto | [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | Plataforma alojada; [Caravan](https://help.unchained.com/what-is-caravan) é de código aberto |
| Versões assinadas | [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Serviço alojado |
| Compilações reproduzíveis | [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não abrangido | — Serviço alojado |
| Verificação independente | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Serviço alojado |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})
