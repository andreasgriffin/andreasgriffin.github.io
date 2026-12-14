---
aliases:
  - "/knowledge/supported-hardware-signers/metrovault/"
  - "/en/knowledge/supported-hardware-signers/metrovault/"
title: "MetroVault Offline Signer with Bitcoin-Safe"
description: "Use a dedicated offline Android device with MetroVault and Bitcoin-Safe. Review the setup and security precautions before signing."
signer: metrovault
bucket: knowledge
---


## What to Expect

- Reset an old Android device before installation and use it only as a fully featured bitcoin signer.
- **Do not** install other apps, sign in to accounts, insert a SIM card, or reconnect the device to the internet.
- **The security is not as high as a dedicated bitcoin hardware signer**, so do not use single-sig with large funds.

## Reset Android Device And Use It Only As An Offline Signer

MetroVault now has a comprehensive [device setup guide](https://github.com/gorunjinian/MetroVault/blob/main/docs/DEVICE_SETUP.md). We strongly recommend following it step by step and treating it as a requirement: use a dedicated, factory-reset **OFFLINE phone** that stays disconnected from the internet after setup and is used only for signing.

1. Factory reset the phone before installation.
2. Skip Google account setup and keep the device offline.
3. Leave Airplane mode enabled permanently.
4. Disable Wi-Fi, Bluetooth, NFC, and mobile data.
5. Remove the SIM card.
6. Disable USB debugging.
7. Do not install other apps or use the phone for anything except signing.

If you **cannot keep the device offline**, **DO NOT USE IT** and buy a dedicated hardware signer instead.
