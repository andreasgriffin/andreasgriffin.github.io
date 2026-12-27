---
aliases:
  - "/hi/features/reproducibility-and-security/"
title: "सुरक्षा और पुनरुत्पादकता"
description: "Bitcoin-Safe बाइनरी सुरक्षा के लिए उच्च मानकों का पालन करता है: पुनरुत्पादक बिल्ड, हस्ताक्षरित कमिट, हस्ताक्षरित रिलीज़ और स्वतंत्र बाहरी निगरानी।"
draft: false
bucket: features
tags: ["Featured", "Security"]
images: ["logo.png"]
keywords: ["reproducible builds", "verify binaries", "signed commits", "signed releases", "appimage", "flatpak", "windows exe", "binary security"]
weight: 18
---

### {{< page-title >}}
{{< page-description >}}
<br>

![Bitcoin-Safe के लिए पुनरुत्पादक बिल्ड आउटपुट](logo.png)
{ .img-fluid .mb-5 .float-end style="max-width: 500px;" }

हमने वेबसाइट पर डाउनलोड की अखंडता की सुरक्षा के लिए कई स्तर लागू किए हैं, ताकि जो ऐप आप डाउनलोड करते हैं वह वास्तव में सार्वजनिक स्रोत कोड से मेल खाए:

- **पुनरुत्पादक बिल्ड**: Linux के `deb`, `AppImage` और `Flatpak` बिल्ड पुनरुत्पादित किए जा सकते हैं। Windows के `portable exe` और `setup exe` की तुलना से पहले वितरित फ़ाइल का कोड हस्ताक्षर हटाया जाता है। इस दावे में macOS शामिल नहीं है।
- **हस्ताक्षरित रिपॉज़िटरी इतिहास**: [Bitcoin-Safe GitHub रिपॉज़िटरी](https://github.com/andreasgriffin/bitcoin-safe/commits/main) सत्यापित हस्ताक्षरित कमिट प्रकाशित करती है, ताकि समीक्षक जांच सकें कि रिलीज़ में शामिल कोड किसने लिखा।
- **हस्ताक्षरित बाइनरी**: रिलीज़ फ़ाइलें Bitcoin-Safe की [सार्वजनिक PGP कुंजी]({{< gpg_key_link >}}) से हस्ताक्षरित होती हैं, और Windows बाइनरी भी [कोड साइनिंग नीति]({{< ref-fallback "download#download-windows" >}}) का पालन करती हैं।
- **स्वतंत्र पुनरुत्पादकता जांच**: [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) स्वतंत्र रूप से Bitcoin-Safe को ट्रैक करता है और डेस्कटॉप रिलीज़ के लिए पुनरुत्पादक सत्यापन की स्थिति दिखाता है।
- **लगातार हस्ताक्षर निगरानी**: [BinaryWatch](https://binarywatch.org/) नियमित रूप से Bitcoin-Safe रिलीज़ फ़ाइलों की जांच करता है और यह भी देखता है कि उनके हस्ताक्षर अभी भी Bitcoin-Safe की [सार्वजनिक PGP कुंजी]({{< gpg_key_link >}}) के विरुद्ध मान्य हैं या नहीं।
- **अपडेट सत्यापन**: अपडेट Bitcoin-Safe में दिखाए जाते हैं, और उनके हस्ताक्षर स्वचालित रूप से सत्यापित किए जाते हैं।

इन सभी उपायों को मिलाकर, Bitcoin-Safe उन कम परियोजनाओं में शामिल हो जाता है जो बाइनरी सुरक्षा को उपयोगकर्ता सुरक्षा का मूल हिस्सा मानती हैं, न कि बाद में जोड़ी गई चीज़।

### Bitcoin-Safe के हर पहलू में सुरक्षा सबसे महत्वपूर्ण विचार है

बाइनरी अखंडता से आगे बढ़कर, Bitcoin-Safe सुरक्षित डिफ़ॉल्ट्स, अच्छी परिचालन प्रक्रियाओं और स्पष्ट उपयोगकर्ता मार्गदर्शन पर आधारित है। कुछ उदाहरण:

- **हार्डवेयर-केंद्रित कस्टडी**: Bitcoin-Safe को [हार्डवेयर साइनर्स]({{< ref-fallback "library/supported-hardware-signers" >}}) की आवश्यकता होती है, ताकि seed समर्पित उपकरणों पर ही रहें और किसी सामान्य कंप्यूटर पर hot secret न बनें।
- **अधिक सुरक्षित सेटअप प्रवाह**: सेटअप विज़ार्ड उपयोगकर्ताओं को ऐसे wallet बनाने में मदद करता है जो वास्तव में वास्तविक उपयोग के लिए तैयार हों, जिसमें [हार्डवेयर साइनर]({{< ref-fallback "library/supported-hardware-signers" >}}) परीक्षण, [PDF बैकअप शीट्स]({{< ref-fallback "library/pdf-export/" >}}), और हार्डवेयर साइनर्स व seed बैकअप को कैसे सुरक्षित रखें इस पर मार्गदर्शन शामिल है।
- **रिसीव एड्रेस सत्यापन**: Bitcoin-Safe [रिसीव एड्रेस]({{< ref-fallback "library/verify-receive-address/" >}}) को शेयर करने से पहले सीधे साइनर पर सत्यापित करना आसान बनाता है।
- **address poisoning पहचान**: यह संदिग्ध [मिलते-जुलते एड्रेस]({{< ref-fallback "library/address-poisoning/" >}}) के बारे में चेतावनी देता है।
- **multisig सुरक्षा**: Bitcoin-Safe multisig wallets को समर्थन देता है, ताकि बड़े धन को एकल failure point के बजाय कई डिवाइसों या लोगों द्वारा सुरक्षित किया जा सके।
- **ऐसा सहयोग जो multisig को आसान बनाता है**: Bitcoin-Safe [multisignature collaboration]({{< ref-fallback "library/collaboration/" >}}) को व्यावहारिक बनाता है, जिससे वास्तविक उपयोग में सेटअप और signing का समन्वय करना बहुत आसान हो जाता है।
- **स्पष्ट signing flows**: डिवाइस-विशिष्ट signing स्क्रीन PSBT समीक्षा के दौरान भ्रम कम करती हैं और उपयोगकर्ताओं को सही signer पर सही कार्रवाई करने में मदद करती हैं।
