---
title: "Comparación entre Bitcoin-Safe y BitBoxApp"
description: "Compara Bitcoin-Safe y BitBoxApp en cuanto a la configuración de la cartera, la seguridad y las funciones compatibles."
draft: false
logo_url: "https://bitbox.swiss/assets/favicons/favicon-196-be2bf1dec26f852b949102c2bac31743.png"
logo_name: "BitBox"
---

# {{< page-title >}}

<div class="table-responsive">

| Característica | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} BitBoxApp |
| --- | --- | --- |
| Configuración de firma única | ✅ [Asistente de configuración]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Guía integrada en la aplicación |
| Configuración y pruebas multifirma | ✅ [Pruebas de recepción y envío a uno mismo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Se requiere una aplicación de terceros |
| Almacenamiento de claves | ✅ [Firmante de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obligatorio en la red principal | ✅ Claves en BitBox |
| Compatibilidad con hardware | ✅ [Varios fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Dispositivos BitBox |
| PDF de copia de seguridad multifirma | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | — Se requiere una aplicación de terceros |
| Sincronización privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sin consultas de Electrum | 🟡 [Servidor Electrum propio](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing); elimina los demás servidores |
| Sincronización privada de forma predeterminada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Servidores de BitBox](https://support.bitbox.swiss/en_US/bitboxapp-data-sharing) |
| Complementos | ✅ [Complementos]({{< ref-fallback "plugins" >}}) | ❓ No documentado |
| Código abierto | ✅ [Código abierto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Código abierto](https://bitbox.swiss/bitbox02/security-features/) |
| Versiones firmadas | ✅ [Versiones firmadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ No verificado |
| Compilaciones reproducibles | 🟡 [Linux; Windows (firma eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no incluido | ❓ No verificado |
| Verificación independiente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ No verificado |
{ .table .table-striped .align-middle }

</div>

[Ver todas las comparaciones de carteras]({{< ref-fallback "library/wallet-comparisons" >}})
