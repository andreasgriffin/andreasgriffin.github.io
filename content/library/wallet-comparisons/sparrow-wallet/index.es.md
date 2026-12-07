---
title: "Comparación entre Bitcoin-Safe y Sparrow Wallet"
description: "Compara Bitcoin-Safe y Sparrow Wallet en cuanto a configuración del monedero, seguridad y funciones compatibles."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Función | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| Configuración de firma única | ✅ [Asistente de configuración]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Configuración del monedero](https://sparrowwallet.com/docs/quick-start.html) |
| Configuración y pruebas multisig | ✅ [Pruebas de recepción y envío a uno mismo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuración del monedero](https://sparrowwallet.com/features/); pruebas no verificadas |
| Hardware y multisig | ✅ [Hardware y multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Hardware y multisig |
| Almacenamiento de claves | ✅ [Firmante de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) Se requiere un firmante de hardware en la red principal | 🟡 Claves de hardware o de software |
| PDF de copia de seguridad multisig | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | ✅ Descriptor imprimible |
| Compartir con cosignatarios | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 Compartir los archivos PSBT por separado |
| Buscar monederos abiertos | ✅ [Buscar monederos abiertos]({{< ref-fallback "library/search" >}}) | ✅ [Buscar monederos abiertos](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| Análisis de transacciones | ✅ Control de monedas, [Flujo de fondos]({{< ref-fallback "library/money-flow-diagram" >}}) y [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ Control de monedas y Editor de transacciones |
| Complementos | ✅ [Complementos]({{< ref-fallback "plugins" >}}) | ❌ Solo funciones integradas |
| Sincronización privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); Sin consultas a Electrum | 🟡 Bitcoin Core o Electrum propios |
| Sincronización privada de forma predeterminada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [Servidor público](https://sparrowwallet.com/docs/quick-start.html); Nodo propio opcional |
| Compatibilidad con nodo propio | 🟡 [Par o servidor propio]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core o Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| Validación de nodo completo | 🟡 El nodo propio valida; los filtros no | ✅ A través del nodo Bitcoin Core propio |
| Código abierto | ✅ [Código abierto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Código abierto |
| Versiones firmadas | ✅ [Versiones firmadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Manifiesto firmado](https://sparrowwallet.com/download/) |
| Compilaciones reproducibles | 🟡 [Linux; Windows (firma eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no incluido | 🟡 [Binarios](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); antes del empaquetado |
| Verificación independiente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ Ver todas las comparaciones de monederos]({{< ref-fallback "library/wallet-comparisons" >}})
