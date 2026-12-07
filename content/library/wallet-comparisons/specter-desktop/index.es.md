---
title: "Bitcoin-Safe frente a Specter Desktop"
description: "Compara Bitcoin-Safe y Specter Desktop en cuanto a configuración de la cartera, seguridad y funciones compatibles."
draft: false
logo_url: "https://specter.solutions/assets/Specter_logo_1756046218246-Cuyd3_u2.png"
logo_name: "Specter Desktop"
---

# {{< page-title >}}

<div class="table-responsive">

| Función | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Specter Desktop |
| --- | --- | --- |
| Configuración de firma única | ✅ [Asistente de configuración]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Configuración del dispositivo y la cartera |
| Configuración y pruebas multisig | ✅ [Pruebas de recepción y envío a uno mismo]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Configuración de la cartera y la copia de seguridad; pruebas sin verificar |
| Hardware y multisig | ✅ [Hardware y multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Hardware y multisig |
| PDF de copia de seguridad multisig | ✅ [Descriptor imprimible]({{< ref-fallback "library/pdf-export" >}}) | ✅ Copia de seguridad imprimible |
| Compartir con cosignatarios | ✅ [Sincronización y chat]({{< ref-fallback "plugins/sync-chat" >}}) | ❓ Chat no documentado |
| Complementos | ✅ [Complementos]({{< ref-fallback "plugins" >}}) | ✅ [Extensiones](https://specter-desktop-docs.netlify.app/extensions/intro/) |
| Sincronización privada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}); sin consultas a Electrum | 🟡 Nodo propio o servidor Electrum |
| Sincronización privada de forma predeterminada | ✅ [Filtros compactos]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Depende del backend; Spectrum utiliza un servidor público |
| Compatibilidad con nodo propio | 🟡 [Nodo par o servidor propio]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core o Electrum](https://github.com/cryptoadvance/specter-desktop) |
| Validación mediante nodo completo | 🟡 El nodo propio valida; los filtros no | ✅ A través del propio nodo Bitcoin Core |
| Código abierto | ✅ [Código abierto](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Código abierto |
| Versiones firmadas | ✅ [Versiones firmadas]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ No verificado |
| Compilaciones reproducibles | 🟡 [Linux; Windows (firma eliminada)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS no está cubierto | ❌ Algunas compilaciones de Linux son diferentes |
| Verificación independiente | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/specter/) |
{ .table .table-striped .align-middle }

</div>

[Ver todas las comparaciones de carteras]({{< ref-fallback "library/wallet-comparisons" >}})

