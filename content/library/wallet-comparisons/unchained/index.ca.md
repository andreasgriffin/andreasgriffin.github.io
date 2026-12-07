---
title: "Comparació entre Bitcoin-Safe i Unchained"
description: "Compareu Bitcoin-Safe i Unchained pel que fa a la configuració multisignatura, la privadesa, la recuperació i el cost."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| Funció | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| Configuració d'una sola signatura | [Assistent de configuració]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | Procés d'inici centrat en la multisignatura |
| Configuració i proves de multisignatura | [Proves de recepció i d’enviament a un mateix]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [Guia de configuració](https://diy.unchained.com/build-a-vault); proves no verificades |
| Assistència personal | Guies; organitzeu-vos l’ajuda | Servei d’assistència personalitzada disponible |
| El proveïdor té una clau | No; trieu qui té les claus | Sí; una clau de la caixa forta |
| Gastar sense el proveïdor | Sí; els signants triats compleixen el llindar | Sí; el client té dues claus |
| Sincronització privada | [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}); sense consultes Electrum | El proveïdor rep les claus públiques |
| Sincronització privada per defecte | [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}) | Mètode de sincronització no verificat |
| Privadesa | No cal cap compte de custòdia | Compte, document d’identitat i claus públiques |
| Cost | Programari gratuït; el maquinari té un cost addicional | Caixa forta de pagament; el servei personalitzat té un cost addicional |
| Herència | [Resum imprimible]({{< ref-fallback "library/inheritance-export" >}}); sense servei gestionat | [Protocol d’herència](https://help.unchained.com/unchained-inheritance-materials) |
| Informació de recuperació | [PDF del descriptor]({{< ref-fallback "library/pdf-export" >}}) i [resum d’herència]({{< ref-fallback "library/inheritance-export" >}}) | Fitxer de configuració i [Caravan](https://help.unchained.com/what-is-caravan) |
| Codi obert | [Codi obert](https://github.com/andreasgriffin/bitcoin-safe) | Plataforma allotjada; [Caravan](https://help.unchained.com/what-is-caravan) és de codi obert |
| Versions signades | [Versions signades]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Servei allotjat |
| Compilacions reproduïbles | [Linux; Windows (signatura eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no està cobert | — Servei allotjat |
| Verificació independent | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Servei allotjat |
{ .table .table-striped .align-middle }

</div>

[Vegeu totes les comparacions de carteres]({{< ref-fallback "library/wallet-comparisons" >}})
