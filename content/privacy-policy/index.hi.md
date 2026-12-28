---
title: "गोपनीयता नीति"
description: "गोपनीयता नीति – Bitcoin-Safe ऐप, वेबसाइट"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/hi/code-signing-policy/"
  - "/hi/bitcoin-safe-privacy-policy/"
---

# गोपनीयता नीति

## Bitcoin-Safe ऐप

यह प्रोग्राम डिफ़ॉल्ट रूप से निम्न का उपयोग करता है
- [Compact Block Filters]({{< ref-fallback "library/compact-block-filters" >}}) से Bitcoin पीयरों से ब्लॉकचेन डेटा प्राप्त कर स्थानीय रूप से जांचता है, बिना Electrum सर्वर से वॉलेट पते पूछे
- [mempool.space](https://mempool.space/) से mempool शुल्क की जानकारी प्राप्त करता है

नेटवर्क सेटिंग्स में आप अपना Electrum, Esplora या RPC सर्वर सेट कर सकते हैं। मौजूदा वॉलेट अपनी पुरानी नेटवर्क सेटिंग्स रख सकते हैं।

जब आप "सिंक और चैट" सुविधा सक्षम करते हैं तो आपके अनुमोदित भरोसेमंद उपकरणों को एन्क्रिप्ट किया गया डेटा भेजने के लिए [डिफ़ॉल्ट रिले](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) उपयोग किए जाते हैं। आप "सिंक और चैट सेटिंग्स" में अपने स्वयं के रिले(ओं) को निर्दिष्ट कर सकते हैं।

Bitcoin पीयर और नेटवर्क सेवाएं आपके IP पते जैसे कनेक्शन मेटाडेटा देख सकती हैं। अनुरोधित ब्लॉक और चुने गए सर्वर या रिले भी गोपनीयता को प्रभावित कर सकते हैं।

## वेबसाइट

यह वेबसाइट कोई डेटा एकत्र नहीं करती और कोई कुकी सेट नहीं करती।
