---
title: "So sánh Bitcoin-Safe và Wasabi Wallet"
description: "So sánh Bitcoin-Safe và Wasabi Wallet về thiết lập ví, bảo mật và các tính năng được hỗ trợ."
draft: false
logo_url: "https://wasabiwallet.io/images/logo.svg"
logo_name: "Wasabi Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Tính năng | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Wasabi |
| --- | --- | --- |
| Thiết lập chữ ký đơn | ✅ [Trình hướng dẫn thiết lập]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Thiết lập ví và phần cứng |
| Thiết lập và kiểm thử đa chữ ký | ✅ [Kiểm tra nhận và tự gửi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | ❌ Không hỗ trợ đa chữ ký tích hợp |
| Lưu trữ khóa | ✅ [Thiết bị ký phần cứng]({{< ref-fallback "library/hardware-signer-only" >}}) bắt buộc trên mainnet | 🟡 Phần cứng hoặc khóa nóng cho CoinJoin |
| Hỗ trợ phần cứng | ✅ [Nhiều nhà sản xuất]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 [HWI](https://docs.wasabiwallet.io/FAQ/FAQ-UseWasabi.html); chỉ USB |
| PDF sao lưu đa chữ ký | ✅ [Bản mô tả có thể in]({{< ref-fallback "library/pdf-export" >}}) | — Không hỗ trợ đa chữ ký tích hợp |
| Đồng bộ riêng tư | ✅ [Bộ lọc gọn]({{< ref-fallback "library/compact-block-filters" >}}); không truy vấn Electrum | ✅ [Bộ lọc gọn](https://docs.wasabiwallet.io/FAQ/FAQ-Introduction.html) |
| Mặc định đồng bộ riêng tư | ✅ [Bộ lọc gọn]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ Bộ lọc gọn |
| CoinJoin | ❌ Không bao gồm | ✅ [CoinJoin](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| CoinJoin bằng khóa phần cứng | — Không có CoinJoin | ❌ [Yêu cầu khóa nóng](https://docs.wasabiwallet.io/using-wasabi/CoinJoin.html) |
| Tiện ích mở rộng | ✅ [Tiện ích mở rộng]({{< ref-fallback "plugins" >}}) | ❓ Chưa có tài liệu |
| Mã nguồn mở | ✅ [Mã nguồn mở](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Mã nguồn mở |
| Bản phát hành có chữ ký | ✅ [Bản phát hành có chữ ký]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Chưa được xác minh |
| Bản dựng có thể tái lập | 🟡 [Linux; Windows (đã gỡ chữ ký); không bao gồm macOS]({{< ref-fallback "library/reproducibility-and-security" >}}) | 🟡 [Hướng dẫn xây dựng](https://docs.wasabiwallet.io/using-wasabi/DeterministicBuild.html) |
| Xác minh độc lập | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/wasabi/): kết quả trái chiều |
{ .table .table-striped .align-middle }

</div>

[Xem tất cả so sánh ví]({{< ref-fallback "library/wallet-comparisons" >}})
