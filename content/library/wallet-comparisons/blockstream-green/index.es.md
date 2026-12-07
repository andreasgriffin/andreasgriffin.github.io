---
title: "Bitcoin-Safe frente a Blockstream Green"
description: "Compara Bitcoin-Safe y Blockstream Green en cuanto a configuración de la cartera, seguridad y funciones compatibles."
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| Característica | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} aplicación de Blockstream |
| --- | --- | --- |
| Configuración de firma única | ✅ [Asistente de configuración]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuración de la cartera y Jade |
| Configuración multifirma y pruebas | ✅ [Pruebas de recepción y envío a uno mismo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Configuración de 2FA](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account); pruebas sin verificar |
| Almacenamiento de claves | ✅ [dispositivo de firma de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obligatorio en la red principal | 🟡 claves Jade o de software |
| Compatibilidad con hardware | ✅ [Varios fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade; varía según la plataforma |
| PDF de copia de seguridad multifirma | ✅ [descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Depende del tipo de cuenta |
| Sincronización privada | ✅ [filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sin consultas a Electrum | 🟡 [servidor Electrum propio](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) para firma única |
| Sincronización privada de forma predeterminada | ✅ [filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ Se requiere configuración |
| Complementos | ✅ [Complementos]({{< ref-fallback "plugins" >}}) | ❓ No documentado |
| Código abierto | ✅ [Código abierto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Código abierto](https://github.com/Blockstream/green_qt) |
| Versiones firmadas | ✅ [Versiones firmadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Sin verificar |
| Compilaciones reproducibles | 🟡 [Linux; Windows (firma eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no está cubierto | ❌ Algunas compilaciones de Linux son diferentes |
| Verificación independiente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[Ver todas las comparaciones de carteras]({{< ref-fallback "library/wallet-comparisons" >}})
