---
title: "Bitcoin-Safe vs Liana"
description: "Compara Bitcoin-Safe y Liana en cuanto a configuración de la cartera, seguridad y funciones compatibles."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| Función | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| Configuración de firma única | ✅ [Asistente de configuración]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuración de la cartera |
| Configuración multifirma y pruebas | ✅ [Pruebas de recepción y de envío a uno mismo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Configuración de políticas; pruebas sin verificar |
| Almacenamiento de claves | ✅ [Dispositivo de firma por hardware]({{< ref-fallback "library/hardware-signer-only" >}}) obligatorio en la red principal | 🟡 Claves de hardware o de software |
| Compatibilidad con hardware | ✅ [Varios fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Dispositivos compatibles con Miniscript |
| PDF de copia de seguridad multifirma | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Archivo de descriptor cifrado |
| Miniscript | ❌ Sin políticas nativas | ✅ [Políticas de gasto](https://lianawallet.com/) |
| Recuperación con bloqueo temporal | ❌ Solo descripción general de la herencia | ✅ Vías de recuperación |
| Sincronización privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sin consultas de Electrum | 🟡 Nodo propio; otros backends opcionales |
| Sincronización privada de forma predeterminada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ No verificado |
| Complementos | ✅ [Complementos]({{< ref-fallback "plugins" >}}) | ❓ No documentado |
| Código abierto | ✅ [Código abierto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Código abierto](https://github.com/wizardsardine/liana) |
| Versiones firmadas | ✅ [Versiones firmadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Sumas de verificación firmadas](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Compilaciones reproducibles | 🟡 [Linux; Windows (firma eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no incluido | 🟡 [Compilaciones de Linux](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Windows y macOS sin firmar |
| Verificación independiente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[Ver todas las comparaciones de carteras]({{< ref-fallback "library/wallet-comparisons" >}})
