---
title: "Політика підпису коду та політика конфіденційності Bitcoin-Safe"
description: "Політика підпису коду"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
---


## Політика підпису коду


Безкоштовний підпис коду надається [SignPath.io](https://about.signpath.io/), сертифікат від [SignPath Foundation](https://signpath.org/)


## Політика конфіденційності
Ця програма за замовчуванням
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) для отримання та локальної перевірки даних від вузлів Bitcoin без запитів до сервера Electrum про адреси гаманця
- отримує інформацію про комісії мемпулу з [mempool.space](https://mempool.space/)

У налаштуваннях мережі можна вказати власний сервер Electrum, Esplora або RPC. Існуючі гаманці можуть зберегти попередні налаштування мережі.

Під час увімкнення функції Sync&Chat використовуються [релеи за замовчуванням](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) для передавання зашифрованих даних на ваші довірені пристрої. Ви можете вказати власні релеї в налаштуваннях Sync&Chat.

Вузли Bitcoin і мережеві служби можуть бачити метадані з’єднання, зокрема IP-адресу. Запитані блоки та вибрані сервери або реле також впливають на конфіденційність.
