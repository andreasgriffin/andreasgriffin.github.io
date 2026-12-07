---
title: "Bitcoin-Safe en comparació amb Casa"
description: "Compara Bitcoin-Safe i Casa pel que fa a la configuració multisignatura, la privadesa, la recuperació i el cost."
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| Característica | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| Configuració d'una sola signatura | ✅ [Assistent de configuració]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| Configuració multisignatura i proves | ✅ [Proves de recepció i d’enviament a un mateix]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Configuració guiada; proves no verificades |
| Assistència personal | 🟡 Guies; organitza't l'ajuda pel teu compte | ✅ Inclosa; varia segons el pla |
| El proveïdor té una clau | ✅ No; tu tries els titulars de les claus | 🟡 Sí; clau de recuperació |
| Gastar sense el proveïdor | ✅ Sí; els signants triats assoleixen el llindar | ✅ Sí, per a les caixes fortes individuals |
| Sincronització privada | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}); sense consultes a Electrum | ❓ El proveïdor gestiona les dades del moneder |
| Sincronització privada per defecte | ✅ [Filtres compactes]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Mètode de sincronització no verificat |
| Privadesa | ✅ No cal cap compte de custòdia | 🟡 Es comparteixen el compte i les dades del moneder |
| Cost | ✅ Programari gratuït; el maquinari té un cost addicional | 🟡 Volta de pagament; Casa Pay és gratuït |
| Herència | 🟡 [Resum imprimible]({{< ref-fallback "library/inheritance-export" >}}); sense servei gestionat | ✅ [Servei d’herència](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv); varia segons el pla |
| Informació de recuperació | ✅ [PDF del descriptor]({{< ref-fallback "library/pdf-export" >}}) i [resum de l’herència]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Recuperació sobirana](https://casa.io/vault) |
| Codi obert | ✅ [Codi obert](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [Aplicació de codi tancat](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| Versions signades | ✅ [Versions signades]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ No verificat |
| Compilacions reproduïbles | 🟡 [Linux; Windows (signatura eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no està cobert | ❓ No verificat |
| Verificació independent | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[Consulta totes les comparacions de moneders]({< ref "library/wallet-comparisons" >})
