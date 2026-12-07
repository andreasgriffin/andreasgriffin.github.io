---
title: "So sánh Bitcoin-Safe và Ledger Wallet"
description: "So sánh Bitcoin-Safe và Ledger Wallet về thiết lập ví, bảo mật và các tính năng được hỗ trợ."
draft: false
logo_url: "https://shop.ledger.com/favicons/ledger-favicon-shop_200x200.png"
logo_name: "Ledger"
---

# {{< page-title >}}

<div class="table-responsive">

| Tính năng | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Ledger Wallet |
| --- | --- | --- |
| Thiết lập chữ ký đơn | ✅ [Trình hướng dẫn thiết lập]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Thiết lập thiết bị và tài khoản |
| Thiết lập và kiểm thử đa chữ ký | ✅ [Kiểm thử nhận và tự gửi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Cần ứng dụng bên thứ ba |
| Lưu trữ khóa | ✅ [Thiết bị ký phần cứng]({{< ref-fallback "library/hardware-signer-only" >}}) bắt buộc trên mainnet | ✅ Khóa trên Ledger |
| Hỗ trợ phần cứng | ✅ [Nhiều nhà sản xuất]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Thiết bị Ledger |
| PDF sao lưu đa chữ ký | ✅ [Bản mô tả có thể in]({{< ref-fallback "library/pdf-export" >}}) | — Cần ứng dụng bên thứ ba |
| Đồng bộ riêng tư | ✅ [Bộ lọc gọn]({{< ref-fallback "library/compact-block-filters" >}}); Không truy vấn Electrum | ❌ [Trình khám phá Ledger](https://support.ledger.com/article/360012207759-zd); [Không hỗ trợ nút riêng](https://support.ledger.com/article/360017551659-zd) |
| Đồng bộ riêng tư theo mặc định | ✅ [Bộ lọc gọn]({{< ref-fallback "library/compact-block-filters" >}}) | ❌ [Trình khám phá Ledger](https://support.ledger.com/article/360012207759-zd) |
| Tiện ích bổ sung | ✅ [Tiện ích bổ sung]({{< ref-fallback "plugins" >}}) | ❓ Chưa có tài liệu |
| Mã nguồn mở | ✅ [Mã nguồn mở](https://github.com/andreasgriffin/bitcoin-safe) | ❓ [Có mã nguồn](https://github.com/LedgerHQ/ledger-live); Chưa kiểm tra giấy phép |
| Bản phát hành có chữ ký | ✅ [Bản phát hành có chữ ký]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Chưa xác minh |
| Bản dựng có thể tái lập | 🟡 [Linux; Windows (đã gỡ chữ ký)]({{< ref-fallback "library/reproducibility-and-security" >}}); Không bao gồm macOS | ❓ Chưa xác minh |
| Xác minh độc lập | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❓ Chưa xác minh |
{ .table .table-striped .align-middle }

</div>

[Xem tất cả so sánh ví]({{< ref-fallback "library/wallet-comparisons" >}})
