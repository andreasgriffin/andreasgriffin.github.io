---
title: "Bitcoin-Safe frente a Unchained"
description: "Compara Bitcoin-Safe y Unchained en cuanto a configuración multifirma, privacidad, recuperación y coste."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| Característica | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| Configuración de firma única | [Asistente de configuración]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | Proceso de incorporación centrado en multifirma |
| Configuración y pruebas de multifirma | [Pruebas de recepción y autoenvío]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [Guía de configuración](https://diy.unchained.com/build-a-vault); pruebas sin verificar |
| Asistencia personal | Guías; organiza la ayuda por tu cuenta | Asistencia de conserjería disponible |
| El proveedor tiene una clave | No; tú eliges a los titulares de las claves | Sí; una clave de la bóveda |
| Gastar sin el proveedor | Sí; los firmantes elegidos alcanzan el umbral | Sí; el cliente tiene dos claves |
| Sincronización privada | [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sin consultas a Electrum | El proveedor recibe claves públicas |
| Sincronización privada de forma predeterminada | [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | Método de sincronización sin verificar |
| Privacidad | No se necesita una cuenta de custodia | Cuenta, documento de identidad y claves públicas |
| Coste | Software gratuito; el hardware tiene un coste adicional | Bóveda de pago; la asistencia de conserjería tiene un coste adicional |
| Herencia | [Resumen imprimible]({{< ref-fallback "library/inheritance-export" >}}); sin servicio gestionado | [Protocolo de herencia](https://help.unchained.com/unchained-inheritance-materials) |
| Información de recuperación | [PDF del descriptor]({{< ref-fallback "library/pdf-export" >}}) y [resumen de herencia]({{< ref-fallback "library/inheritance-export" >}}) | Archivo de configuración y [Caravan](https://help.unchained.com/what-is-caravan) |
| Código abierto | [Código abierto](https://github.com/andreasgriffin/bitcoin-safe) | Plataforma alojada; [Caravan](https://help.unchained.com/what-is-caravan) es de código abierto |
| Versiones firmadas | [Versiones firmadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Servicio alojado |
| Compilaciones reproducibles | [Linux; Windows (firma eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no incluido | — Servicio alojado |
| Verificación independiente | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Servicio alojado |
{ .table .table-striped .align-middle }

</div>

[Ver todas las comparativas de monederos]({{< ref-fallback "library/wallet-comparisons" >}})
