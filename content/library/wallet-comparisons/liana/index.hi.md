---
title: "Bitcoin-Safe vs Liana"
description: "वॉलेट सेटअप, सुरक्षा और समर्थित सुविधाओं के संदर्भ में Bitcoin-Safe और Liana की तुलना करें।"
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| सुविधा | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| एकल-हस्ताक्षर सेटअप | ✅ [सेटअप विज़ार्ड]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ वॉलेट सेटअप |
| मल्टीसिग सेटअप और परीक्षण | ✅ [प्राप्त करने और स्वयं को भेजने के परीक्षण]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 नीति सेटअप; परीक्षण सत्यापित नहीं |
| कुंजी संग्रहण | ✅ [हार्डवेयर साइनर]({{< ref-fallback "library/hardware-signer-only" >}}) मेननेट पर आवश्यक | 🟡 हार्डवेयर या सॉफ़्टवेयर कुंजियाँ |
| हार्डवेयर समर्थन | ✅ [कई निर्माता]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Miniscript-संगत डिवाइस |
| मल्टीसिग बैकअप PDF | ✅ [प्रिंट करने योग्य डिस्क्रिप्टर]({{< ref-fallback "library/pdf-export" >}}) | 🟡 एन्क्रिप्टेड डिस्क्रिप्टर फ़ाइल |
| Miniscript | ❌ कोई नेटिव नीतियाँ नहीं | ✅ [खर्च करने की नीतियाँ](https://lianawallet.com/) |
| टाइमलॉक्ड रिकवरी | ❌ केवल विरासत का अवलोकन | ✅ रिकवरी पथ |
| निजी सिंक | ✅ [कॉम्पैक्ट फ़िल्टर]({{< ref-fallback "library/compact-block-filters" >}}); कोई Electrum क्वेरी नहीं | 🟡 अपना नोड; अन्य बैकएंड वैकल्पिक |
| डिफ़ॉल्ट रूप से निजी सिंक | ✅ [कॉम्पैक्ट फ़िल्टर]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ सत्यापित नहीं |
| प्लगइन्स | ✅ [प्लगइन्स]({{< ref-fallback "plugins" >}}) | ❓ दस्तावेज़ित नहीं |
| ओपन सोर्स | ✅ [ओपन सोर्स](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [ओपन सोर्स](https://github.com/wizardsardine/liana) |
| हस्ताक्षरित रिलीज़ | ✅ [हस्ताक्षरित रिलीज़]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [हस्ताक्षरित चेकसम](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| पुनरुत्पादनीय बिल्ड | 🟡 [Linux; Windows (हस्ताक्षर हटाया गया)]({{< ref-fallback "library/reproducibility-and-security" >}}); macOS शामिल नहीं | 🟡 [Linux बिल्ड](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); बिना हस्ताक्षर वाले Windows और macOS |
| स्वतंत्र सत्यापन | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[सभी वॉलेट तुलनाएँ देखें]({{< ref-fallback "library/wallet-comparisons" >}})
