---
aliases:
  - "/pt-br/knowledge/tor-config/"
title: Configuração do Tor
description: Use o seu próprio nó via Start9 ou Umbrel
draft: false
bucket: knowledge
images:
- logo.png
keywords:
- secure Bitcoin wallet for families
- bitcoin
- bitcoin saving
- hardware signer
- Bitcoin Custodians
- Financial Advisors
- bitcoin wallet
- trezor
- usa bitcoin
- BTC
- HODL
- BitcoinSecurity
- Tor Configuration
weight: 0
---

### {{< page-title >}}


- Defina o proxy para `127.0.0.1:9050` se tiver um Tor a correr
- Defina o servidor Electrum para `abcdef.onion:50001`, onde `50001` é a porta por defeito para transporte Electrum não encriptado (o Tor é encriptado na mesma)
- Defina a instância do Mempool Space para `http://abcdef.onion` ou `http://abcdef.onion:80` (deverá também funcionar no Tor Browser)

 </br>


 ![tor config](config.png)
 { .img-fluid .mb-5 }
