---
title: "So sánh Bitcoin-Safe và Electrum"
description: "So sánh Bitcoin-Safe và Electrum về thiết lập ví, bảo mật và các tính năng được hỗ trợ."
draft: false
logo_url: "https://electrum.org/logo/electrum_logo.png"
logo_name: "Electrum"
---

# {{< page-title >}}

<div class="table-responsive">

| Tính năng | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Electrum |
| --- | --- | --- |
| Thiết lập chữ ký đơn | ✅ [Trình hướng dẫn thiết lập]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Trình hướng dẫn ví |
| Thiết lập đa chữ ký và kiểm thử | ✅ [Kiểm thử nhận và tự gửi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ [Thiết lập thủ công](https://electrum.readthedocs.io/en/latest/multisig.html): mỗi người ký có một ví; trao đổi khóa công khai |
| Phần cứng và đa chữ ký | ✅ [Phần cứng và đa chữ ký]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Phần cứng và đa chữ ký |
| Lưu trữ khóa | ✅ [Thiết bị ký phần cứng]({{< ref-fallback "library/hardware-signer-only" >}}) bắt buộc trên mainnet | 🟡 Khóa phần cứng hoặc phần mềm |
| Thanh toán Lightning | ❌ Chỉ giao dịch on-chain | ✅ Lightning |
| Chia sẻ giữa những người đồng ký | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Plugin dành cho người đồng ký |
| Đồng bộ nhãn | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ Plugin LabelSync |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ✅ [Plugin](https://plugins.electrum.org/) |
| Đồng bộ riêng tư | ✅ [Bộ lọc gọn]({{< ref-fallback "library/compact-block-filters" >}}); không truy vấn Electrum | 🟡 Máy chủ Electrum riêng |
| Đồng bộ riêng tư theo mặc định | ✅ [Bộ lọc gọn]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 Máy chủ công khai theo mặc định |
| Mã nguồn mở | ✅ [Mã nguồn mở](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Mã nguồn mở |
| Bản phát hành có chữ ký | ✅ [Bản phát hành có chữ ký]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Đã ký](https://electrum.org/download.html) |
| Bản dựng có thể tái lập | 🟡 [Linux; Windows (đã gỡ chữ ký)]({{< ref-fallback "library/reproducibility-and-security" >}}); không hỗ trợ macOS | ✅ [Bản dựng phát hành](https://electrum.org/download.html) |
| Xác minh độc lập | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/electrum/) |
{ .table .table-striped .align-middle }

</div>

[Xem tất cả so sánh ví]({{< ref-fallback "library/wallet-comparisons" >}})
