---
title: Seed COLDCARD insegura
date: '2026-08-02'
images:
- https://raw.githubusercontent.com/thebitcoinhole/database/refs/heads/master/item-types/hardware-wallets/img/coldcard-mk5-thumb.webp
draft: false
description: Guia mínimo para transferir fundos de uma seed gerada num dispositivo Coinkite.
---

[A Coinkite divulgou uma falha na geração de seeds no firmware COLDCARD afetado](https://blog.coinkite.com/coldcard-mk3-seed-generation-warning/). Veja também [a análise técnica da Block sobre o mecanismo de fallback previsível do RNG e a reinicialização de 32 bits](https://engineering.block.xyz/blog/predictable-rng-fallback-and-32-bit-reseed-in-coldcard-firmware). Atualizar o firmware não corrige uma seed existente.

**Se você criou uma seed com qualquer produto da Coinkite, faça a migração O QUANTO ANTES!**

## Lista de verificação da migração

1. Gere uma seed completamente nova em um **dispositivo de assinatura que não seja COLDCARD** ([veja os dispositivos compatíveis]({{< ref-fallback "library/supported-hardware-signers" >}})). Não reutilize a seed antiga. Em seguida, use esse dispositivo com o assistente de configuração do Bitcoin-Safe para criar uma nova [carteira de assinatura única]({{< ref-fallback "library/setup-singlesig-wallet" >}}) ou [carteira multisig]({{< ref-fallback "library/setup-multisig-wallet" >}}).
   - Se não houver um dispositivo de assinatura de hardware que não seja COLDCARD disponível, o [MetroVault]({{< ref-fallback "library/supported-hardware-signers/metrovault" >}}) é uma opção em um dispositivo Android dedicado, restaurado para as configurações de fábrica, mantido offline e usado apenas para assinar.
   - Conclua o teste de recebimento e envio do assistente para garantir que a nova carteira esteja configurada corretamente: verifique o backup e um endereço de recebimento no novo dispositivo, receba um pequeno valor de teste e envie-o para outro endereço verificado da nova carteira.
2. Assine a transação de migração:
   - **Se a carteira afetada for de assinatura única:** transmita a transação normalmente com uma taxa alta para que seja confirmada rapidamente.
   - **Se a carteira afetada for multisig:** não transmita a transação normalmente, pois isso revela suas chaves públicas na mempool pública. Copie a transação bruta assinada e envie-a diretamente pelo [MARA Slipstream](https://slipstream.mara.com/).
3. Mantenha o COLDCARD antigo até que todo o saldo tenha chegado e sido confirmado na nova carteira; depois, atualize-o para o firmware mais recente.

Se estiver ajudando alguém a fazer a migração, nunca peça que compartilhe, fotografe ou digite as palavras da seed. A seed deve permanecer privada e ser inserida apenas no dispositivo de assinatura.
