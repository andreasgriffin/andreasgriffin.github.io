---
title: "Comparación entre Bitcoin-Safe y Ledger Wallet"
description: "Compara Bitcoin-Safe y Ledger Wallet en cuanto a configuración de la cartera, seguridad y funciones compatibles."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| Característica | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| Configuración de firma única | ✅ [Asistente de configuración]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuración del dispositivo y de la cuenta |
| Configuración y pruebas multifirma | ✅ [Pruebas de recepción y de envío a uno mismo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Se requiere una aplicación de terceros |
| Almacenamiento de claves | ✅ [Dispositivo de firma de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obligatorio en la red principal | ✅ Claves en Ledger |
| Compatibilidad con hardware | ✅ [Varios fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Dispositivos Ledger |
| PDF de copia de seguridad multifirma | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | — Se requiere una aplicación de terceros |
| Sincronización privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); Sin consultas de Electrum | ❌ [Exploradores de Ledger](https://support.ledger.com/article/360012207759-zd); [Nodo propio no compatible](https://support.ledger.com/article/360017551659-zd) |
| Sincronización privada de forma predeterminada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Exploradores de Ledger](https://support.ledger.com/article/360012207759-zd) |
| Complementos | ✅ [Complementos]({{< ref-fallback "plugins" >}}) | ❓ No documentado |
| Código abierto | ✅ [Código abierto](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [Código fuente disponible](https://github.com/LedgerHQ/ledger-live); Licencia no comprobada |
| Versiones firmadas | ✅ [Versiones firmadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ No verificado |
| Compilaciones reproducibles | 🟡 [Linux; Windows (firma eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no incluido | ❓ No verificado |
| Verificación independiente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ No verificado |
{ .table .table-striped .align-middle }

</div>

[Ver todas las comparaciones de carteras]({{< ref-fallback "library/wallet-comparisons" >}})
