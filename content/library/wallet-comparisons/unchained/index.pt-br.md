---
title: "Comparação entre Bitcoin-Safe e Unchained"
description: "Compare Bitcoin-Safe e Unchained em relação à configuração multisig, privacidade, recuperação e custo."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| Recurso | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| Configuração de assinatura única | [Assistente de configuração]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | Integração inicial focada em multisig |
| Configuração e testes de multisig | [Testes de recebimento e envio para si mesmo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [Guia de configuração](https://diy.unchained.com/build-a-vault); testes não verificados |
| Assistência pessoal | Guias; providencie ajuda por conta própria | Suporte de concierge disponível |
| O provedor mantém uma chave | Não; você escolhe os detentores das chaves | Sim; uma chave do cofre |
| Gastar sem o provedor | Sim; os signatários escolhidos atingem o limite exigido | Sim; o cliente mantém duas chaves |
| Sincronização privada | [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sem consultas Electrum | O provedor recebe chaves públicas |
| Sincronização privada por padrão | [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | Método de sincronização não verificado |
| Privacidade | Não é necessária uma conta de custódia | Conta, documento de identidade e chaves públicas |
| Custo | Software gratuito; hardware tem custo extra | Cofre pago; concierge custa extra |
| Herança | [Visão geral imprimível]({{< ref-fallback "library/inheritance-export" >}}); sem serviço gerenciado | [Protocolo de herança](https://help.unchained.com/unchained-inheritance-materials) |
| Informações de recuperação | [PDF do descritor]({{< ref-fallback "library/pdf-export" >}}) e [visão geral da herança]({{< ref-fallback "library/inheritance-export" >}}) | Arquivo de configuração e [Caravan](https://help.unchained.com/what-is-caravan) |
| Código aberto | [Código aberto](https://github.com/andreasgriffin/bitcoin-safe) | Plataforma hospedada; [Caravan](https://help.unchained.com/what-is-caravan) é de código aberto |
| Versões assinadas | [Versões assinadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Serviço hospedado |
| Compilações reproduzíveis | [Linux; Windows (assinatura removida)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS não incluído | — Serviço hospedado |
| Verificação independente | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Serviço hospedado |
{ .table .table-striped .align-middle }

</div>

[Ver todas as comparações de carteiras]({{< ref-fallback "library/wallet-comparisons" >}})
