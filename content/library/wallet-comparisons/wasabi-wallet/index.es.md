---
title: "Comparación entre Bitcoin-Safe y Wasabi Wallet"
description: "Compara Bitcoin-Safe y Wasabi Wallet en cuanto a configuración de la cartera, seguridad y funciones compatibles."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Función | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| Configuración de firma única | ✅ [Asistente de configuración]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuración de la cartera y del hardware |
| Configuración y pruebas de multifirma | ✅ [Pruebas de recepción y de envío a uno mismo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ Sin multifirma nativa |
| Almacenamiento de claves | ✅ [Dispositivo de firma de hardware]({{< ref-fallback "library/hardware-signer-only" >}}) es obligatorio en la red principal | 🟡 Hardware o claves en caliente para CoinJoin |
| Compatibilidad con hardware | ✅ [Varios fabricantes]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); solo USB |
| PDF de copia de seguridad de multifirma | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | — Sin multifirma nativa |
| Sincronización privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sin consultas de Electrum | ✅ [Filtros compactos](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| Sincronización privada de forma predeterminada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ Filtros compactos |
| CoinJoin | ❌ No incluido | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin con clave de hardware | — Sin CoinJoin | ❌ [Se requieren claves en caliente](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Complementos | ✅ [Complementos]({{< ref-fallback "plugins" >}}) | ❓ No documentado |
| Código abierto | ✅ [Código abierto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Código abierto |
| Versiones firmadas | ✅ [Versiones firmadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ No verificado |
| Compilaciones reproducibles | 🟡 [Linux; Windows (firma eliminada); macOS no incluido]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [Instrucciones de compilación](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| Verificación independiente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): resultados dispares |
{ .table .table-striped .align-middle }

</div>

[Ver todas las comparaciones de carteras]({{< ref-fallback "library/wallet-comparisons" >}})
