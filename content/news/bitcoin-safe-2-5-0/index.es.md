---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0: la versión Proof-of-Keys"
date: "2026-12-30"
draft: false
description: "Un panel de monedero más claro, pagos más sencillos, nuevas formas de cuidar tus claves y una visión de la autocustodia de Bitcoin para 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Anuncio de lanzamiento</p>
    <h2 class="display-6 mb-3">Una visión más clara de tus bitcoins. Una visión más ambiciosa de la autocustodia.</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0 hace que las tareas cotidianas del monedero resulten un poco más naturales. También nos acerca a un futuro en el que particulares, familias y empresas puedan gestionar su almacenamiento en frío con confianza.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Descargar Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Explorar esta versión</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Una nueva perspectiva de tu monedero</h2><p class="mb-0">Un panel rediseñado y un proceso de envío más sencillo ponen en primer plano lo que necesitas.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Herramientas que crecen contigo</h2><p class="mb-0">Los complementos gratuitos de autocustodia y las herramientas empresariales de pago se adaptan a distintas formas de usar Bitcoin.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Mirando hacia 2027</h2><p class="mb-0">Un espacio a largo plazo para el almacenamiento en frío, desarrollado abiertamente y sostenido por su comunidad.</p></div></div></a></div>
</div>

## Un monedero que se siente como en casa {#dashboard}

El almacenamiento en frío está pensado para el largo plazo, pero cada vez que abras tu monedero deberías sentirte cómodo utilizándolo. El panel rediseñado reúne tu saldo, el historial y las direcciones de recepción en una vista más clara. Las categorías ayudan a dar contexto a esas cifras: un objetivo de ahorro familiar y una reserva empresarial pueden tener cada uno su propio espacio.

![El panel rediseñado del monedero Bitcoin-Safe, con un gráfico del saldo, categorías, direcciones de recepción e historial de transacciones](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Enviar también es más sencillo. Elige las categorías de gasto directamente en la pantalla Enviar y deja contraído el panel de entradas si prefieres un proceso de pago despejado. Cuando quieras elegir monedas concretas, amplíalo para seleccionar UTXO con todo detalle. Las listas de monederos, las búsquedas de direcciones y los controles de categorías también son ahora más rápidos.

## Los pequeños detalles marcan la diferencia

Un escaneo más fluido o una copia de seguridad más clara quizá no parezcan cambios espectaculares, pero son precisamente estos detalles los que hacen que la autocustodia resulte más cómoda en la práctica.

- **Mejor lectura de códigos QR:** en las pruebas, la detección mejoró del 25 % al 46 %, mientras que el uso de CPU se redujo un 44 %.
- **Más opciones de hardware:** ahora son compatibles [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) y [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}). También puedes consultar el firmware del dispositivo firmante y las actualizaciones disponibles desde su menú.
- **Una [hoja de copia de seguridad en PDF]({{< ref-fallback "library/pdf-export" >}}) rediseñada:** una hoja renovada con información que podrías necesitar al recuperar un monedero. Complementa la [exportación para herencias]({{< ref-fallback "library/inheritance-export" >}}), que ayuda a tus herederos a entender tus monederos, y el [estado de saldo]({{< ref-fallback "library/balance-statement" >}}), que ofrece un resumen de tu saldo en PDF.
- **Instalación más sencilla en macOS:** [Homebrew]({{< ref-fallback "download" >}}#macos) permite instalar Bitcoin-Safe de forma fluida con un solo comando, además de las opciones de descarga existentes.

## Un conjunto de herramientas para tu forma de usar Bitcoin {#plugins}

En [la versión 2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}), presentamos los cimientos del sistema de complementos. Ahora esos cimientos se están convirtiendo en una caja de herramientas: conserva las funciones que te ayudan y deja que Bitcoin-Safe se adapte a medida que cambien tus necesidades.

Para la autocustodia cotidiana, los complementos gratuitos incluyen [Key Health]({{< ref-fallback "plugins/key-health" >}}), que te ayuda a seguir la actividad de los dispositivos firmantes y a comprobar que un dispositivo puede firmar, y [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), que permite que dispositivos de confianza compartan etiquetas, mensajes y transacciones para firmar de forma colaborativa. [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) ofrece otra manera de explorar el historial de tus monedas.

Las empresas y las personas con procesos más complejos también pueden elegir complementos de pago. [Schedule]({{< ref-fallback "plugins/schedule" >}}) ayuda a organizar pagos puntuales o recurrentes; cuando llega la fecha de pago, tú mismo lo revisas, lo firmas y lo transmites a la red. [Notifications]({{< ref-fallback "plugins/notifications" >}}) puede enviar alertas seleccionadas del monedero y de la aplicación a canales como el correo electrónico, calendarios, Nostr o webhooks. En conjunto, estas herramientas ayudan a incorporar Bitcoin a la rutina de trabajo sin que pierdas el control.

## Una conversación con una persona cuando la necesitas

La autocustodia puede plantear preguntas que merecen algo más que abrir otra pestaña del navegador. Por eso hemos introducido un servicio de [consultoría]({{< ref-fallback "consulting" >}}) con orientación personalizada, individual, sobre Bitcoin, la seguridad de los monederos y Bitcoin-Safe, tanto si estás empezando como si estás valorando una configuración multisig más avanzada.

## El camino por delante: 2027 y más allá {#vision}

Nuestra visión es que Bitcoin-Safe se convierta en un lugar central para gestionar el almacenamiento en frío: una herramienta que una persona pueda entender, que una familia pueda usar en conjunto y que una empresa pueda integrar en sus propios procesos. Debería ayudar a las personas a ver lo que tienen, coordinarse cuando necesiten actuar y cuidar las claves y copias de seguridad que hacen posible la autocustodia.

En 2027 queremos seguir avanzando hacia esa visión haciendo más claras las tareas cotidianas, reforzando las herramientas para el cuidado de las claves a largo plazo y la colaboración, y desarrollando flujos de trabajo prácticos para organizaciones. También queremos que más personas puedan utilizar Bitcoin-Safe en su propio idioma. Estas son líneas de trabajo para el camino que tenemos por delante, no promesas de funciones o fechas concretas; tu experiencia y tus comentarios ayudarán a dar forma a lo que venga después.

## Desarrollado abiertamente, con el apoyo de todos

El software libre y de código abierto necesita algo más que buenas intenciones para perdurar. Necesita tiempo para el desarrollo, las revisiones, el mantenimiento, las traducciones y el trabajo paciente de ayudar a las personas. Los complementos de pago y la consultoría forman parte de nuestro esfuerzo por hacer sostenible ese trabajo, manteniendo Bitcoin-Safe y sus herramientas esenciales de autocustodia al alcance de todos.

Hay muchas formas de participar: ayuda a alguien a dar sus primeros pasos, [cuéntanos qué podríamos mejorar](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [informa de un error](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [mejora una traducción](https://hosted.weblate.org/engage/bitcoin-safe/) o [apoya el proyecto]({{< ref-fallback "donate" >}}). Cada contribución ayuda a hacer posible el próximo capítulo.

Gracias a todas las personas que han probado, traducido, contribuido, donado y compartido Bitcoin-Safe. Sigamos haciendo que la autocustodia sea un poco más accesible, juntos.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">¿Listo para descubrir Bitcoin-Safe 2.5.0?</h2>
  <p class="mb-3">Prueba el nuevo panel y descubre las herramientas que encajan con tu propio camino hacia el almacenamiento en frío.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Descargar Bitcoin-Safe</a>
</div>
