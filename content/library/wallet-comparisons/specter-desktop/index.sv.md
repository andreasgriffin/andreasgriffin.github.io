---
title: "Bitcoin-Safe jämfört med Specter Desktop"
description: "Jämför Bitcoin-Safe och Specter Desktop när det gäller plånboksinställningar, säkerhet och funktioner som stöds."
draft: false
logo_url: "https://specter.solutions/assets/Specter_logo_1756046218246-Cuyd3_u2.png"
logo_name: "Specter Desktop"
---

# {{< page-title >}}

<div class="table-responsive">

| Funktion | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Specter Desktop |
| --- | --- | --- |
| Konfiguration med en signatur | ✅ [Installationsguide]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Konfiguration av enhet och plånbok |
| Konfiguration och tester för multisignatur | ✅ [Tester för att ta emot och skicka till sig själv]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Konfiguration av plånbok och säkerhetskopia; tester ej verifierade |
| Hårdvara och multisignatur | ✅ [Hårdvara och multisignatur]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Hårdvara och multisignatur |
| PDF för multisignaturbackup | ✅ [Utskrivbar deskriptor]({{< ref-fallback "library/pdf-export" >}}) | ✅ Utskrivbar säkerhetskopia |
| Delning med medundertecknare | ✅ [Synkronisering och chatt]({{< ref-fallback "plugins/sync-chat" >}}) | ❓ Chatt är inte dokumenterad |
| Tillägg | ✅ [Tillägg]({{< ref-fallback "plugins" >}}) | ✅ [Tillägg](https://specter-desktop-docs.netlify.app/extensions/intro/) |
| Privat synkronisering | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}); inga Electrum-förfrågningar | 🟡 Egen nod eller Electrum-server |
| Privat synkronisering som standard | ✅ [Kompaktfilter]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Beror på backend; Spectrum använder en offentlig server |
| Stöd för egen nod | 🟡 [Egen nod eller server]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core eller Electrum](https://github.com/cryptoadvance/specter-desktop) |
| Validering med full nod | 🟡 Den egna noden validerar; filtren gör det inte | ✅ Via egen Bitcoin Core-nod |
| Öppen källkod | ✅ [Öppen källkod](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Öppen källkod |
| Signerade versioner | ✅ [Signerade versioner]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Inte verifierat |
| Reproducerbara byggen | 🟡 [Linux; Windows (signaturen borttagen)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS omfattas inte | ❌ Vissa Linux-byggen skiljer sig åt |
| Oberoende verifiering | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/specter/) |
{ .table .table-striped .align-middle }

</div>

[Se alla jämförelser av plånböcker]({{< ref-fallback "library/wallet-comparisons" >}})

