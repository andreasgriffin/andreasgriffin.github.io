---
title: "COLDCARD: Osäker seed"
date: "2026-08-02"
images: ["https://raw.githubusercontent.com/thebitcoinhole/database/refs/heads/master/item-types/hardware-wallets/img/coldcard-mk5-thumb.webp"]
draft: false
description: "Minimal vägledning för att flytta pengar bort från ett frö som genereras på en Coinkite-enhet."
---

[Coinkite har avslöjat en svaghet i seedgenerering på påverkad COLDCARD-firmware](https://blog.coinkite.com/coldcard-mk3-seed-generation-warning/). Se även [Blocks tekniska analys av den förutsägbara RNG-fallbacken och 32-bitars reseed](https://engineering.block.xyz/blog/predictable-rng-fallback-and-32-bit-reseed-in-coldcard-firmware). Uppdatering av firmware reparerar inte ett befintligt frö.

**Om du skapade ett frö med någon Coinkite-produkt, migrera SNART!**

## Migreringschecklista

1. Generera ett helt nytt frön på en **signeringsenhet som inte är en COLDCARD** ([se enheter som stöds ]({{< ref-fallback "library/supported-hardware-signers" >}})). Återanvänd inte det gamla fröet. Använd sedan undertecknaren med Bitcoin-Safes installationsguide för att skapa antingen en ny [enkelsignaturplånbok]({{< ref-fallback "library/setup-singlesig-wallet" >}}) eller [multisignaturplånbok]({{< ref-fallback "library/setup-multisig-wallet" >}}).
   - Om ingen maskinvarusignerare som inte är COLDCARD är tillgänglig är [MetroVault]({{< ref-fallback "library/supported-hardware-signers/metrovault" >}}) ett alternativ på en dedikerad, fabriksåterställd Android-enhet som hålls offline och endast används för signering.
   - Slutför guidens mottagnings-och-sänd-test för att säkerställa att den nya plånboken är korrekt konfigurerad: verifiera dess säkerhetskopia och en mottagningsadress på den nya undertecknaren, ta emot ett litet testbelopp och lyckas självsända den till en annan verifierad adress i den nya plånboken.
2. Signera migreringstransaktionen:
   - **Om den drabbade plånboken är ensignatur: ** sänder den normalt med en hög avgift så den bekräftas snabbt.
   - **Om den berörda plånboken är multisignatur: ** sänd den inte normalt, eftersom det avslöjar dess publika nycklar i den offentliga mempoolen. Kopiera den undertecknade råtransaktionen och skicka in den direkt via [MARA Slipstream](https://slipstream.mara.com/).
3. Behåll det gamla COLDCARD tills hela saldot har kommit fram och bekräftats i den nya plånboken, uppgradera sedan till den senaste firmware.

Om du hjälper någon att migrera ska du aldrig be dem att dela, fotografera eller skriva in sina fröord. Fröet ska förbli privat och endast anges på signeringsenheten.
