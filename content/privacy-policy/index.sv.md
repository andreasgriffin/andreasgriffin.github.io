---
title: "Sekretesspolicy"
description: "Sekretesspolicy – Bitcoin-Safe-appen, Webbplats"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/sv/code-signing-policy/"
  - "/sv/bitcoin-safe-privacy-policy/"
---

# Sekretesspolicy

## Bitcoin-Safe-appen

Detta program använder som standard
- [Kompakta blockfilter]({{< ref-fallback "library/compact-block-filters" >}}) att hämta och skanna blockchain-data genom Bitcoin-peers, utan att fråga en Electrum-server efter plånboksadresser
- hämtar information om mempoolavgift från [mempool.space](https://mempool.space/)

Du kan konfigurera din egen Electrum-, Esplora- eller RPC-server i "Nätverksinställningar". Befintliga plånböcker kan behålla sina tidigare nätverksinställningar.

När du aktiverar funktionen Sync&Chat [standardreläer](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) används för att överföra krypterad data till dina godkända betrodda enheter. Du kan ange dina egna relä(er) i Sync&Chat-inställningarna.

Bitcoin-kamrater och nätverkstjänster kan se anslutningsmetadata som din IP-adress. Begärda blockeringar och de servrar eller reläer du väljer kan också påverka integriteten.

### Metadata för plånbok och finansiella konton

Bitcoin-Safe lagrar plånboksstatus och relaterad metadata i en lokal plånboksdatabas på din enhet. Beroende på vilka plånböcker och funktioner du använder kan detta inkludera:

- Plånbok och kontonamn och kontostruktur.
- Utdatadeskriptorer, utökade publika nycklar (xpubs), huvudfingeravtryck, härledningsvägar och signerarkonfiguration.
- Ta emot och ändra adresser, transaktions-ID och historik, outnyttjade transaktionsutdata (UTXO), saldon och relaterat blockkedjetillstånd.
- Adress- och transaktionsetiketter, myntkategorier, sedlar eller anteckningar och annan plånboksmetadata.
- Metadata för offentligt konto importeras från plånboksapplikationer som stöds eller säkerhetskopieringsfiler för plånbok.

Denna information kan avslöja plånboksägande, saldon, finansiell aktivitet eller relationer mellan adresser. Det kan vara känslig finansiell information även när den består av offentliga nycklar eller offentlig blockkedjedata snarare än privata nycklar eller återställningsfraser.

### Lokal plånboksdatabas och kryptering

Plånboksdatabasen finns kvar på din enhet. **Bitcoin-Safe laddar aldrig upp själva plånboksdatabasen till en webbplats.** Databasen skickas inte till Bitcoin-Safes webbplats eller laddas upp som en databasfil till en annan webbplats.

Om du ställer in ett plånbokslösenord krypteras plånboksdata som lagras på din enhet med det lösenordet. Om du inte anger ett plånbokslösenord är denna lösenordsbaserade kryptering inte aktiverad. Håll din enhet och alla exporterade plånboksfiler eller säkerhetskopior säkra.

Det faktum att databasen inte laddas upp betyder inte att ingen individuell plånboksrelaterad information någonsin överförs. Vissa nätverksanslutningar och valfria funktioner skickar specifika förfrågningar eller krypterade meddelanden, enligt beskrivningen nedan. Dessa överföringar är separata från att ladda upp den lokala plånboksdatabasen.

### Nätverkstjänster och tillvalsfunktioner

- **Bitcoin-peers och avgiftsinformation:** Bitcoin-Safe använder Bitcoin-peers för att hämta och skanna blockchain-data med kompakta blockfilter, utan att som standard fråga en Electrum-server efter plånboksadresser. Den begär också avgiftsinformation från [mempool.space](https://mempool.space/). Dessa tjänster kan observera anslutningsmetadata som din IP-adress och de nätverksförfrågningar de tar emot.
- **Anpassade servrar:** Om du konfigurerar en Electrum-, Esplora- eller RPC-server, skickar Bitcoin-Safe den servern de förfrågningar som behövs för de plånboksfunktioner du använder. Beroende på server och protokoll kan operatören se plånboksrelaterad information som adresser, skript, transaktions-ID:n eller aktivitet som är kopplad till din anslutning.
- **Sync & Chat:** Om du aktiverar Sync & Chat, skickar Bitcoin-Safe separata krypterade synkroniserings- och samarbetsmeddelanden till de konfigurerade reläservrarna så att dina godkända enheter kan utbyta information. Detta är inte en uppladdning av plånboksdatabasen. Reläoperatörer kan fortfarande observera anslutningsmetadata, såsom IP-adresser, anslutningstider och trafikmönster. Du kan konfigurera dina egna reläer i funktionens inställningar.
- **Tredjeparts plugins:** Plugins kan ges åtkomst till plånboksinformation, inklusive etiketter, adresser och transaktioner. Ett plugin kan bearbeta eller överföra information som det kan komma åt i enlighet med dess funktionalitet och dess utgivares praxis. Installera plugins endast från utgivare som du litar på och granska deras sekretessinformation.
- **Importer och exporter:** Filer du väljer att importera bearbetas av Bitcoin-Safe för den begärda importen. Exporterade plånboksfiler och säkerhetskopior är separata kopior och kan innehålla känslig plånboks- eller kontometadata; skydda dem noggrant.

Bitcoin-Safe-projektet kontrollerar inte sekretesspraxis för externa nodoperatörer, serverleverantörer, reläoperatörer eller tredjepartsutgivare av plugin. Deras egna policyer och inställningar gäller när du använder deras tjänster.

## Webbplats

Den här webbplatsen samlar inte in några uppgifter och sparar inga kakor.
