---
title: "So sánh Bitcoin-Safe và Nunchuk"
description: "So sánh Bitcoin-Safe và Nunchuk về thiết lập ví, bảo mật và các tính năng được hỗ trợ."
draft: false
logo_url: "https://nunchuk.io/favicon-196.png"
logo_name: "Nunchuk"
---

# {{< page-title >}}

<div class="table-responsive">

| Tính năng | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Nunchuk |
| --- | --- | --- |
| Thiết lập chữ ký đơn | ✅ [Trình hướng dẫn thiết lập]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Thiết lập ví |
| Thiết lập đa chữ ký và kiểm thử | ✅ [Kiểm thử nhận và tự gửi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Thiết lập đa chữ ký](https://resources.nunchuk.io/getting-started/multidevicemultisig/); kiểm thử chưa được xác minh |
| Lưu trữ khóa | ✅ [Thiết bị ký phần cứng]({{< ref-fallback "library/hardware-signer-only" >}}) bắt buộc trên mainnet | 🟡 Khóa phần cứng hoặc phần mềm |
| Hỗ trợ phần cứng | ✅ [Nhiều nhà sản xuất]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ [Nhiều phương thức](https://nunchuk.io/learn/multi-vendor-multisig-guide); tùy thuộc thiết bị |
| PDF sao lưu đa chữ ký | ✅ [Bản mô tả (descriptor) có thể in]({{< ref-fallback "library/pdf-export" >}}) | 🟡 [Xuất cấu hình](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Miniscript | ❌ Không có chính sách gốc | 🟡 [Thừa kế on-chain](https://nunchuk.io/en/faq) |
| Cộng tác giữa các đồng ký | ✅ [Đồng bộ và Trò chuyện]({{< ref-fallback "plugins/sync-chat" >}}) | ✅ [Trò chuyện trong ứng dụng](https://resources.nunchuk.io/getting-started/multidevicemultisig/) |
| Đồng bộ riêng tư | ✅ [Bộ lọc compact]({{< ref-fallback "library/compact-block-filters" >}}); không truy vấn Electrum | 🟡 [Node riêng qua Electrum](https://nunchuk.io/learn/multi-vendor-multisig-guide) |
| Mặc định đồng bộ riêng tư | ✅ [Bộ lọc compact]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Chưa xác minh |
| Đa chữ ký có hỗ trợ | ❌ Không có dịch vụ hỗ trợ; [bản tổng quan có thể in]({{< ref-fallback "library/inheritance-export" >}}) | ✅ [Gói hỗ trợ trả phí](https://nunchuk.io/en/faq); tùy chọn tự quản lý miễn phí |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ❓ Chưa được tài liệu hóa |
| Mã nguồn mở | ✅ [Mã nguồn mở](https://github.com/andreasgriffin/bitcoin-safe) | ✅ [Mã nguồn mở](https://github.com/nunchuk-io/nunchuk-desktop) |
| Bản phát hành có chữ ký | ✅ [Bản phát hành có chữ ký]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Checksum có chữ ký](https://github.com/nunchuk-io/nunchuk-desktop/issues/86) |
| Bản dựng có thể tái lập | 🟡 [Linux; Windows (đã gỡ chữ ký)]({{< ref-fallback "library/reproducibility-and-security" >}}); chưa hỗ trợ macOS | 🟡 [Hướng dẫn Linux](https://github.com/nunchuk-io/nunchuk-desktop) |
| Xác minh độc lập | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | 🟡 [WalletScrutiny](https://walletscrutiny.com/desktop/nunchuk/): kết quả không đồng nhất |
{ .table .table-striped .align-middle }

</div>

[Xem tất cả so sánh ví]({{< ref-fallback "library/wallet-comparisons" >}})
