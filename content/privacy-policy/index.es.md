---
title: "Política de privacidad"
description: "Política de privacidad – Aplicación Bitcoin-Safe, Sitio web"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/es/code-signing-policy/"
  - "/es/bitcoin-safe-privacy-policy/"
---

# Política de privacidad

## Aplicación Bitcoin-Safe

Este programa utiliza por defecto
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) para obtener y analizar datos de la cadena mediante nodos Bitcoin, sin consultar las direcciones de la cartera a un servidor Electrum
- obtiene información de tarifas del mempool de [mempool.space](https://mempool.space/)

Puedes configurar tu propio servidor Electrum, Esplora o RPC en «Ajustes de red». Las carteras existentes pueden conservar su configuración de red anterior.

Al habilitar la función Sync&Chat se utilizan [relays predeterminados](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) para transmitir datos cifrados a tus dispositivos confiables aprobados. Puedes especificar tus propios relays en los ajustes de Sync&Chat.

Los nodos Bitcoin y los servicios de red pueden ver metadatos de conexión, como tu dirección IP. Los bloques solicitados y los servidores o repetidores elegidos también pueden afectar a tu privacidad.

### Metadatos de billetera y cuenta financiera

Bitcoin-Safe almacena el estado de la billetera y los metadatos relacionados en una base de datos de billetera local en su dispositivo. Dependiendo de las billeteras y las funciones que utilice, esto puede incluir:

- Nombres de billetera y cuenta y estructura de cuenta.
- Descriptores de salida, claves públicas extendidas (xpubs), huellas digitales maestras, rutas de derivación y configuración del firmante.
- Recibir y cambiar direcciones, ID e historial de transacciones, salidas de transacciones no gastadas (UTXO), saldos y estado de blockchain relacionado.
- Etiquetas de direcciones y transacciones, categorías de monedas, notas o memorandos y otros metadatos de billetera.
- Metadatos de cuentas públicas importados desde aplicaciones de billetera compatibles o archivos de respaldo de billetera.

Esta información puede revelar la propiedad de la billetera, los saldos, la actividad financiera o las relaciones entre direcciones. Puede ser información financiera confidencial incluso cuando consta de claves públicas o datos públicos de blockchain en lugar de claves privadas o frases de recuperación.

### Base de datos y cifrado de billetera local

La base de datos de la billetera permanece en su dispositivo. **Bitcoin-Safe nunca carga la base de datos de la billetera en un sitio web.** La base de datos no se envía al sitio web de Bitcoin-Safe ni se carga como un archivo de base de datos en otro sitio web.

Si establece una contraseña de billetera, los datos de la billetera almacenados en su dispositivo se cifran usando esa contraseña. Si no establece una contraseña de billetera, este cifrado basado en contraseña no está habilitado. Mantenga seguros su dispositivo y cualquier archivo de billetera o copia de seguridad exportados.

El hecho de que la base de datos no se cargue no significa que nunca se transmita información individual relacionada con la billetera. Algunas conexiones de red y funciones opcionales envían solicitudes específicas o mensajes cifrados, como se describe a continuación. Esas transmisiones son independientes de la carga de la base de datos de la billetera local.

### Servicios de red y funciones opcionales

- **Información de tarifas y pares de Bitcoin:** Bitcoin-Safe utiliza pares de Bitcoin para recuperar y escanear datos de blockchain con filtros de bloque compacto, sin consultar un servidor Electrum para obtener direcciones de billetera de forma predeterminada. También solicita información sobre tarifas de [mempool.space](https://mempool.space/). Estos servicios pueden observar metadatos de conexión, como su dirección IP y las solicitudes de red que reciben.
- **Servidores personalizados:** Si configura un servidor Electrum, Esplora o RPC, Bitcoin-Safe envía a ese servidor las solicitudes necesarias para las funciones de billetera que utiliza. Dependiendo del servidor y el protocolo, el operador puede ver información relacionada con la billetera, como direcciones, scripts, ID de transacciones o actividad asociada con su conexión.
- **Sincronización y chat:** Si habilita Sincronización y chat, Bitcoin-Safe envía mensajes cifrados separados de sincronización y colaboración a los servidores de retransmisión configurados para que sus dispositivos aprobados puedan intercambiar información. Esta no es una carga de la base de datos de la billetera. Los operadores de retransmisión aún pueden observar metadatos de conexión, como direcciones IP, tiempos de conexión y patrones de tráfico. Puede configurar sus propios relés en la configuración de la función.
- **Complementos de terceros:** A los complementos se les puede otorgar acceso a la información de la billetera, incluidas etiquetas, direcciones y transacciones. Un complemento puede procesar o transmitir información a la que puede acceder según su funcionalidad y las prácticas de su editor. Instale complementos solo de editores en los que confíe y revise su información de privacidad.
- **Importaciones y exportaciones:** Bitcoin-Safe procesa los archivos que elija importar para la importación solicitada. Los archivos de billetera exportados y las copias de seguridad son copias separadas y pueden contener metadatos confidenciales de la cuenta o la billetera; protéjalos con cuidado.

El proyecto Bitcoin-Safe no controla las prácticas de privacidad de operadores de nodos externos, proveedores de servidores, operadores de retransmisión ni editores de complementos de terceros. Sus propias políticas y configuraciones se aplican cuando utiliza sus servicios.

## Sitio web

Este sitio web no recopila datos ni instala cookies.
