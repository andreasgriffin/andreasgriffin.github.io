---
title: "Bitcoin-Safe 2.5.0: la versión Proof-of-Keys"
date: "2026-12-30"
draft: false
description: "Un panel más claro, pagos más sencillos, nuevas formas de cuidar tus claves y una visión de la autocustodia de Bitcoin en 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4"><div class="card-body p-4 p-lg-5 text-start">
<p class="text-uppercase text-muted fw-semibold mb-2">Anuncio de lanzamiento</p>
<h2 class="display-6 mb-3">Una visión más clara de tus bitcoins. Una visión más amplia de la autocustodia.</h2>
<p class="lead mb-4">Bitcoin-Safe 2.5.0 hace más naturales las tareas cotidianas de tu monedero. También nos acerca a un espacio donde personas, familias y empresas pueden gestionar su almacenamiento en frío con confianza.</p>
<div class="d-flex justify-content-start gap-3 flex-wrap"><a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Descargar Bitcoin-Safe</a><a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Descubrir la versión</a></div>
</div></div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
<div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Una nueva perspectiva de tu monedero</h2><p class="mb-0">Un panel renovado y un proceso de envío más sencillo ponen lo que necesitas a la vista.</p></div></div></a></div>
<div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Herramientas que crecen contigo</h2><p class="mb-0">Complementos gratuitos de autocustodia y herramientas empresariales de pago para distintas formas de usar Bitcoin.</p></div></div></a></div>
<div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Mirando hacia 2027</h2><p class="mb-0">Un hogar duradero para el almacenamiento en frío, desarrollado de forma abierta y sostenido por su comunidad.</p></div></div></a></div>
</div>

## Un monedero donde sentirte en casa {#dashboard}

El almacenamiento en frío está pensado para el largo plazo, pero también deberías sentirte cómodo cada vez que abres tu monedero. El panel renovado reúne tu saldo, historial y direcciones de recepción en una vista más clara. Las categorías dan contexto a esas cifras: una meta de ahorro familiar y una reserva empresarial pueden tener cada una su lugar.

![El renovado panel de Bitcoin-Safe muestra un gráfico de saldo, categorías, direcciones de recepción e historial de transacciones](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Enviar también es más sencillo. Elige las categorías de gasto directamente en la pantalla de envío y deja el panel de entradas cerrado cuando quieras un proceso de pago despejado. Si quieres elegir monedas concretas, despliega el panel para seleccionar UTXO en detalle. Las listas de monederos, las búsquedas de direcciones y los controles de categorías también son más rápidos.

## Los pequeños detalles cuentan

Un escaneo más fluido o una copia de seguridad más clara pueden parecer cambios pequeños, pero hacen que la autocustodia sea más cómoda en la práctica.

- **Mejor lectura de códigos QR:** en las pruebas, la detección pasó del 25 % al 46 %, mientras que el uso de CPU cayó un 44 %.
- **Más opciones de hardware:** ahora son compatibles [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) y [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}). También puedes consultar el firmware del dispositivo de firma y las actualizaciones disponibles desde su menú.
- **Una [hoja de copia de seguridad en PDF]({{< ref-fallback "library/pdf-export" >}}) renovada:** reúne información que puedes necesitar para recuperar un monedero. Complementa la [exportación para herencia]({{< ref-fallback "library/inheritance-export" >}}), que ayuda a tus herederos a entender tus monederos, y el [estado de saldo]({{< ref-fallback "library/balance-statement" >}}), que ofrece una vista general de tu saldo en PDF.
- **Una instalación más sencilla en macOS:** [Homebrew]({{< ref-fallback "download" >}}#macos) permite instalar Bitcoin-Safe con un solo comando, además de las opciones de descarga existentes.

## Una caja de herramientas para tu forma de usar Bitcoin {#plugins}

En la [versión 2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}) presentamos la base para los complementos. Esa base se está convirtiendo en una caja de herramientas: conserva las funciones que te ayudan y deja que Bitcoin-Safe se adapte a tus necesidades.

Para la autocustodia diaria, los complementos gratuitos incluyen [Key Health]({{< ref-fallback "plugins/key-health" >}}), que ayuda a seguir la actividad de los dispositivos de firma y comprobar que pueden firmar, y [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), que permite a dispositivos de confianza compartir etiquetas, mensajes y transacciones para la firma colaborativa. [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) ofrece otra forma de explorar el historial de tus monedas.

Las empresas y las personas con procesos más complejos también pueden elegir complementos de pago. [Schedule]({{< ref-fallback "plugins/schedule" >}}) ayuda a organizar pagos únicos o recurrentes; cuando llega el vencimiento, tú mismo revisas, firmas y transmites el pago. [Notifications]({{< ref-fallback "plugins/notifications" >}}) puede enviar las alertas seleccionadas del monedero y la aplicación a canales como correo electrónico, calendarios, Nostr o webhooks. Juntos ayudan a integrar Bitcoin en la rutina de trabajo mientras mantienes el control.

## Una conversación humana cuando la necesitas

La autocustodia puede plantear preguntas que merecen algo más que otra pestaña del navegador. Hemos introducido la [asesoría]({{< ref-fallback "consulting" >}}), con orientación individual sobre Bitcoin, seguridad de monederos y Bitcoin-Safe, tanto si estás empezando como si estás considerando una configuración multifirma más avanzada.

## El camino por delante: 2027 y más allá {#vision}

Nuestra visión es que Bitcoin-Safe se convierta en un lugar central para gestionar el almacenamiento en frío: una herramienta que una persona pueda comprender, una familia pueda usar en conjunto y una empresa pueda incorporar a sus procesos. Debe ayudar a las personas a ver lo que tienen, coordinarse cuando necesiten actuar y cuidar las claves y copias de seguridad que hacen posible la autocustodia.

En 2027 queremos seguir avanzando hacia esa visión: aclarar las tareas cotidianas, fortalecer las herramientas para el cuidado de claves a largo plazo y la colaboración, y desarrollar procesos prácticos para organizaciones. También queremos que Bitcoin-Safe llegue a más personas en sus propios idiomas. Son líneas de trabajo, no promesas de funciones o fechas concretas; tus experiencias y comentarios ayudarán a definir lo que viene.

## Desarrollado de forma abierta, sostenido entre todos

Para perdurar, el software libre y de código abierto necesita más que buenas intenciones. Necesita tiempo para el desarrollo, la revisión, el mantenimiento, las traducciones y la labor paciente de ayudar a las personas. Los complementos de pago y la asesoría forman parte de nuestro esfuerzo por hacer sostenible ese trabajo, manteniendo accesibles Bitcoin-Safe y sus herramientas principales de autocustodia.

Hay muchas formas de participar: ayudar a alguien a empezar, [decirnos qué podemos mejorar](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [informar de un error](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [mejorar una traducción](https://hosted.weblate.org/engage/bitcoin-safe/) o [apoyar el proyecto]({{< ref-fallback "donate" >}}). Cada contribución ayuda a hacer posible el siguiente capítulo.

Gracias a todas las personas que han probado, traducido, contribuido, donado y compartido Bitcoin-Safe. Sigamos haciendo que la autocustodia sea un poco más accesible, juntos.

<div class="alert alert-primary text-start my-5" role="alert"><h2 class="h4 mb-2">¿Listo para descubrir Bitcoin-Safe 2.5.0?</h2><p class="mb-3">Prueba el nuevo panel y descubre las herramientas que se adaptan a tu camino hacia el almacenamiento en frío.</p><a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Descargar Bitcoin-Safe</a></div>
