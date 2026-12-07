---
title: "Comparación entre Bitcoin-Safe y Nunchuk"
description: "Compara Bitcoin-Safe y Nunchuk en cuanto a configuración de la cartera, seguridad y funciones compatibles."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| Función | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| Configuración de firma única | ✅ [Asistente de configuración]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuración de la cartera |
| Configuración multifirma y pruebas | ✅ [Pruebas de recepción y de envío a uno mismo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuración multifirma](https://resources.nunchuk.io/getting-started/multidevicemultisig/); pruebas no verificadas |
| Almacenamiento de claves | ✅ [Firmante de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) necesario en la red principal | 🟡 Claves de hardware o de software |
| Compatibilidad con hardware | ✅ [Varios fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Varios métodos](https://nunchuk.io/learn/multi-vendor-multisig-guide); varía según el dispositivo |
| PDF de copia de seguridad multifirma | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [Exportación de configuración](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ Sin políticas nativas | 🟡 [Herencia en cadena](https://nunchuk.io/en/faq) |
| Colaboración entre cosignatarios | ✅ [Sincronización y chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [Chat integrado](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Sincronización privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sin consultas de Electrum | 🟡 [Nodo propio mediante Electrum](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| Sincronización privada de forma predeterminada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ No verificado |
| Multifirma asistida | ❌ Sin servicio de asistencia; [resumen imprimible]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Planes de asistencia de pago](https://nunchuk.io/en/faq); opción gratuita autogestionada |
| Complementos | ✅ [Complementos]({{< ref-fallback "plugins" >}}) | ❓ No documentado |
| Código abierto | ✅ [Código abierto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Código abierto](https://github.com/nunchuk-io/nunchuk-desktop) |
| Versiones firmadas | ✅ [Versiones firmadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Sumas de comprobación firmadas](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Compilaciones reproducibles | 🟡 [Linux; Windows (firma eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no incluido | 🟡 [Instrucciones para Linux](https://github.com/nunchuk-io/nunchuk-desktop) |
| Verificación independiente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): resultados dispares |
{ .table .table-striped .align-middle }

</div>

[Ver todas las comparaciones de carteras]({{< ref-fallback "library/wallet-comparisons" >}})
