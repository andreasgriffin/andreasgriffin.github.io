---
title: "Bitcoin-Safe vs Liana"
description: "So sánh Bitcoin-Safe và Liana về thiết lập ví, bảo mật và các tính năng được hỗ trợ."
draft: false
logo_url: "https://lianawallet.com/assets/images/logo/favicon.png"
logo_name: "Liana"
---

# {{< page-title >}}

<div class="table-responsive">

| Tính năng | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Liana |
| --- | --- | --- |
| Thiết lập chữ ký đơn | ✅ [Trình hướng dẫn thiết lập]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Thiết lập ví |
| Thiết lập đa chữ ký và kiểm thử | ✅ [Kiểm thử nhận và tự gửi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Thiết lập chính sách; kiểm thử chưa được xác minh |
| Lưu trữ khóa | ✅ [Thiết bị ký phần cứng]({{< ref-fallback "library/hardware-signer-only" >}}) bắt buộc trên mainnet | 🟡 Khóa phần cứng hoặc phần mềm |
| Hỗ trợ phần cứng | ✅ [Nhiều nhà sản xuất]({{< ref-fallback "library/supported-hardware-signers" >}}) | 🟡 Thiết bị tương thích với Miniscript |
| PDF sao lưu đa chữ ký | ✅ [Descriptor có thể in]({{< ref-fallback "library/pdf-export" >}}) | 🟡 Tệp descriptor được mã hóa |
| Miniscript | ❌ Không có chính sách tích hợp | ✅ [Chính sách chi tiêu](https://lianawallet.com/) |
| Khôi phục có khóa thời gian | ❌ Chỉ có tổng quan về thừa kế | ✅ Các phương thức khôi phục |
| Đồng bộ riêng tư | ✅ [Bộ lọc gọn]({{< ref-fallback "library/compact-block-filters" >}}); không truy vấn Electrum | 🟡 Node riêng; các backend khác là tùy chọn |
| Mặc định đồng bộ riêng tư | ✅ [Bộ lọc gọn]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Chưa được xác minh |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ❓ Chưa được ghi nhận |
| Mã nguồn mở | ✅ [Mã nguồn mở](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Mã nguồn mở](https://github.com/wizardsardine/liana) |
| Bản phát hành có chữ ký | ✅ [Bản phát hành có chữ ký]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Checksum có chữ ký](https://wizardsardine.com/blog/guix-nix-reproducible-builds/) |
| Bản dựng có thể tái lập | 🟡 [Linux; Windows (đã gỡ chữ ký)]({{< ref-fallback "library/reproducibility-and-security" >}}); Không bao gồm macOS | 🟡 [Bản dựng Linux](https://wizardsardine.com/blog/guix-nix-reproducible-builds/); Windows và macOS không có chữ ký |
| Xác minh độc lập | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/liana/) |
{ .table .table-striped .align-middle }

</div>

[Xem tất cả so sánh ví]({{< ref-fallback "library/wallet-comparisons" >}})
