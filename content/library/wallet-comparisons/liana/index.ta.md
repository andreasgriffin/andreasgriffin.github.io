---
title: "Bitcoin-Safe vs Liana"
description: "வாலட் அமைப்பு, பாதுகாப்பு மற்றும் ஆதரிக்கப்படும் அம்சங்கள் ஆகியவற்றின் அடிப்படையில் Bitcoin-Safe மற்றும் Liana-ஐ ஒப்பிடுங்கள்."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| அம்சம் | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| ஒற்றை கையொப்ப அமைப்பு | ✅ [அமைவு வழிகாட்டி]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ வாலட் அமைப்பு |
| பல்கையொப்ப அமைப்பு மற்றும் சோதனைகள் | ✅ [பெறுதல் மற்றும் தமக்கே அனுப்புதல் சோதனைகள்]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 கொள்கை அமைப்பு; சோதனைகள் சரிபார்க்கப்படவில்லை |
| விசை சேமிப்பு | ✅ [வன்பொருள் கையொப்ப சாதனம்]({{< ref-fallback "library/hardware-signer-only" >}}) மெயின்நெட்டில் அவசியம் | 🟡 வன்பொருள் அல்லது மென்பொருள் விசைகள் |
| வன்பொருள் ஆதரவு | ✅ [பல உற்பத்தியாளர்கள்]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Miniscript-உடன் இணக்கமான சாதனங்கள் |
| பல்கையொப்ப காப்புப் பிரதி PDF | ✅ [அச்சிடக்கூடிய விவரிப்பான்]({{< ref-fallback "library/pdf-export" >}}) | 🟡 குறியாக்கப்பட்ட விவரிப்பான் கோப்பு |
| Miniscript | ❌ உள்ளமைக்கப்பட்ட கொள்கைகள் இல்லை | ✅ [செலவழிப்பு கொள்கைகள்](https://lianawallet.com/) |
| நேரப் பூட்டுடன் மீட்பு | ❌ மரபுரிமை பற்றிய மேலோட்டம் மட்டும் | ✅ மீட்பு வழிகள் |
| தனிப்பட்ட ஒத்திசைவு | ✅ [கச்சிதமான வடிகட்டிகள்]({{< ref-fallback "library/compact-block-filters" >}}); Electrum வினவல்கள் இல்லை | 🟡 சொந்த முனை; பிற பின்தளங்கள் விருப்பத்தேர்வு |
| இயல்பாக தனிப்பட்ட ஒத்திசைவு | ✅ [கச்சிதமான வடிகட்டிகள்]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ சரிபார்க்கப்படவில்லை |
| செருகுநிரல்கள் | ✅ [செருகுநிரல்கள்]({{< ref-fallback "plugins" >}}) | ❓ ஆவணப்படுத்தப்படவில்லை |
| திறந்த மூல | ✅ [திறந்த மூல](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [திறந்த மூல](https://github.com/wizardsardine/liana) |
| கையொப்பமிடப்பட்ட வெளியீடுகள் | ✅ [கையொப்பமிடப்பட்ட வெளியீடுகள்]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [கையொப்பமிடப்பட்ட செக்சம்கள்](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| மீண்டும் உருவாக்கக்கூடிய கட்டமைப்புகள் | 🟡 [Linux; Windows (கையொப்பம் நீக்கப்பட்டது)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS சேர்க்கப்படவில்லை | 🟡 [Linux கட்டமைப்புகள்](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); கையொப்பமிடப்படாத Windows மற்றும் macOS |
| சுயாதீன சரிபார்ப்பு | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[அனைத்து வாலட் ஒப்பீடுகளையும் காண்க]({{< ref-fallback "library/wallet-comparisons" >}})
