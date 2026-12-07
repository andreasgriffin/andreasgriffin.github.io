---
title: "Bitcoin-Safe vs Electrum"
description: "Compara Bitcoin-Safe y Electrum en cuanto a configuración del monedero, seguridad y funciones compatibles."
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| Característica | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| Configuración de firma única | ✅ [Asistente de configuración]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Asistente del monedero |
| Configuración multifirma y pruebas | ✅ [Pruebas de recepción y de envío a uno mismo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [Configuración manual](https://electrum.readthedocs.io/en/latest/multisig.html): un monedero por firmante; intercambiar las claves públicas |
| Hardware y multifirma | ✅ [Hardware y multifirma]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Hardware y multifirma |
| Almacenamiento de claves | ✅ [Dispositivo de firma de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obligatorio en la red principal | 🟡 Claves de hardware o software |
| Pagos Lightning | ❌ Solo en cadena | ✅ Lightning |
| Compartir entre cosignatarios | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Complementos para cosignatarios |
| Sincronización de etiquetas | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Complemento LabelSync |
| Complementos | ✅ [Complementos]({{< ref-fallback "plugins" >}}) | ✅ [Complementos](https://plugins.electrum.org/) |
| Sincronización privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sin consultas a Electrum | 🟡 Servidor Electrum propio |
| Sincronización privada de forma predeterminada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 Servidor público de forma predeterminada |
| Código abierto | ✅ [Código abierto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Código abierto |
| Versiones firmadas | ✅ [Versiones firmadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Firmado](https://electrum.org/download.html) |
| Compilaciones reproducibles | 🟡 [Linux; Windows (firma eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no cubierto | ✅ [Compilaciones de lanzamiento](https://electrum.org/download.html) |
| Verificación independiente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[Ver todas las comparaciones de monederos]({{< ref-fallback "library/wallet-comparisons" >}})
