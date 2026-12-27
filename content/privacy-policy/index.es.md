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

## Sitio web

Este sitio web no recopila datos ni instala cookies.
