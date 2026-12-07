---
title: "Bitcoin-Safe frente a Casa"
description: "Compara Bitcoin-Safe y Casa en cuanto a configuración multifirma, privacidad, recuperación y coste."
draft: false
logo_url: "https://casa.io/favicon.svg"
logo_name: "Casa"
---

# {{< page-title >}}

<div class="table-responsive">

| Característica | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Casa |
| --- | --- | --- |
| Configuración de firma única | ✅ [Asistente de configuración]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Casa Pay](https://support.casa.io/knowledge/casa-pay) |
| Configuración multifirma y pruebas | ✅ [Pruebas de recepción y envío a uno mismo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Configuración guiada; pruebas no verificadas |
| Asistencia personal | 🟡 Guías; organiza tu propia ayuda | ✅ Incluida; varía según el plan |
| El proveedor tiene una clave | ✅ No; tú eliges a los titulares de las claves | 🟡 Sí; clave de recuperación |
| Gastar sin el proveedor | ✅ Sí; los firmantes elegidos alcanzan el umbral | ✅ Sí, para bóvedas individuales |
| Sincronización privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sin consultas a Electrum | ❓ El proveedor gestiona los datos del monedero |
| Sincronización privada por defecto | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Método de sincronización no verificado |
| Privacidad | ✅ No se necesita una cuenta de custodia | 🟡 Se comparten la cuenta y los datos del monedero |
| Coste | ✅ Software gratuito; el hardware tiene un coste adicional | 🟡 Bóveda de pago; Casa Pay es gratis |
| Herencia | 🟡 [Resumen imprimible]({{< ref-fallback "library/inheritance-export" >}}); sin servicio gestionado | ✅ [Servicio de herencia](https://support.casa.io/knowledge/setting-up-inheritance-for-3kv); varía según el plan |
| Información de recuperación | ✅ [PDF del descriptor]({{< ref-fallback "library/pdf-export" >}}) y [resumen de herencia]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Recuperación soberana](https://casa.io/vault) |
| Código abierto | ✅ [Código abierto](https://github.com/andreasgriffin/bitcoin-safe) | ❌ [Aplicación de código cerrado](https://support.casa.io/knowledge/the-casa-app-and-open-source-software) |
| Versiones firmadas | ✅ [Versiones firmadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ No verificado |
| Compilaciones reproducibles | 🟡 [Linux; Windows (firma eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no está cubierto | ❓ No verificado |
| Verificación independiente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ [WalletScrutiny](https://walletscrutiny.com/mobile/casa.keymaster/) |
{ .table .table-striped .align-middle }

</div>

[Ver todas las comparaciones de monederos]({< ref "library/wallet-comparisons" >})
