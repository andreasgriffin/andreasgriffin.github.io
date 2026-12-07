---
title: "Политика подписи кода и политика конфиденциальности Bitcoin-Safe"
description: "Политика подписи кода"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
---


## Политика подписи кода


Бесплатная подпись кода предоставляется [SignPath.io](https://about.signpath.io/), сертификат — от [SignPath Foundation](https://signpath.org/)


## Политика конфиденциальности
Эта программа по умолчанию использует
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) для получения и локальной проверки данных от узлов Bitcoin без запросов к серверу Electrum об адресах кошелька
- получает информацию о комиссиях мемпула с [mempool.space](https://mempool.space/)

В настройках сети можно указать собственный сервер Electrum, Esplora или RPC. Существующие кошельки могут сохранить прежние настройки сети.

При включении функции Sync&Chat используются [стандартные реле](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) для передачи зашифрованных данных на ваши одобренные доверенные устройства. Вы можете указать свои собственные реле в настройках Sync&Chat.

Узлы Bitcoin и сетевые службы могут видеть метаданные соединения, например ваш IP-адрес. Запрошенные блоки и выбранные серверы или реле также могут влиять на конфиденциальность.
