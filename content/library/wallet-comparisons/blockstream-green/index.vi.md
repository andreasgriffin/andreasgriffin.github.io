---
title: "Bitcoin-Safe và Blockstream Green: so sánh"
description: "So sánh Bitcoin-Safe và Blockstream Green về thiết lập ví, bảo mật và các tính năng được hỗ trợ."
draft: false
logo_url: "https://blockstream.com/icon.png"
logo_name: "Blockstream"
---

# {{< page-title >}}

<div class="table-responsive">

| Tính năng | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} ứng dụng Blockstream |
| --- | --- | --- |
| Thiết lập chữ ký đơn | ✅ [Trình hướng dẫn thiết lập]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Thiết lập ví và Jade |
| Thiết lập đa chữ ký và kiểm thử | ✅ [Kiểm thử nhận và tự gửi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Thiết lập 2FA](https://help.blockstream.com/blockstream-app/manage-2fa-accounts/set-up-a-2fa-protected-or-2-of-3-account); kiểm thử chưa được xác minh |
| Lưu trữ khóa | ✅ [thiết bị ký phần cứng]({{< ref-fallback "library/hardware-signer-only" >}}) bắt buộc trên mainnet | 🟡 khóa Jade hoặc khóa phần mềm |
| Hỗ trợ phần cứng | ✅ [Nhiều nhà sản xuất]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Jade; tùy theo nền tảng |
| PDF sao lưu đa chữ ký | ✅ [descriptor có thể in]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Tùy thuộc vào loại tài khoản |
| Đồng bộ riêng tư | ✅ [bộ lọc gọn]({{< ref-fallback "library/compact-block-filters" >}}); không có truy vấn Electrum | 🟡 [máy chủ Electrum riêng](https://github.com/Blockstream/green_ios/blob/master/CHANGELOG.md) dành cho chữ ký đơn |
| Đồng bộ riêng tư theo mặc định | ✅ [bộ lọc gọn]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ Cần cấu hình |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ❓ Chưa có tài liệu |
| Mã nguồn mở | ✅ [Mã nguồn mở](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Mã nguồn mở](https://github.com/Blockstream/green_qt) |
| Bản phát hành có chữ ký | ✅ [Bản phát hành có chữ ký]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Chưa được xác minh |
| Bản dựng có thể tái lập | 🟡 [Linux; Windows (đã gỡ chữ ký)]({{< ref-fallback "library/reproducibility-and-security" >}}); không bao gồm macOS | ❌ Một số bản dựng Linux khác nhau |
| Xác minh độc lập | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/blockstreamgreen/) |
{ .table .table-striped .align-middle }

</div>

[Xem tất cả so sánh ví]({{< ref-fallback "library/wallet-comparisons" >}})
