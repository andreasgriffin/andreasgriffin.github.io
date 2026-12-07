---
title: "So sánh Bitcoin-Safe và Sparrow Wallet"
description: "So sánh Bitcoin-Safe và Sparrow Wallet về thiết lập ví, bảo mật và các tính năng được hỗ trợ."
draft: false
logo_url: "https://sparrowwallet.com/assets/images/sparrow.png"
logo_name: "Sparrow Wallet"
---

# {{< page-title >}}

<div class="table-responsive">

| Tính năng | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Sparrow |
| --- | --- | --- |
| Thiết lập chữ ký đơn | ✅ [Trình hướng dẫn thiết lập]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ [Thiết lập ví](https://sparrowwallet.com/docs/quick-start.html) |
| Thiết lập và kiểm thử multisig | ✅ [Kiểm thử nhận và tự gửi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 [Thiết lập ví](https://sparrowwallet.com/features/); chưa xác minh các bài kiểm thử |
| Phần cứng và multisig | ✅ [Phần cứng và multisig]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Phần cứng và multisig |
| Lưu trữ khóa | ✅ [Thiết bị ký phần cứng]({{< ref-fallback "library/hardware-signer-only" >}}) bắt buộc dùng thiết bị ký phần cứng trên mainnet | 🟡 Khóa phần cứng hoặc phần mềm |
| PDF sao lưu multisig | ✅ [Descriptor có thể in]({{< ref-fallback "library/pdf-export" >}}) | ✅ Descriptor có thể in |
| Chia sẻ với đồng ký | ✅ [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}) | 🟡 Chia sẻ riêng các tệp PSBT |
| Tìm kiếm ví đang mở | ✅ [Tìm kiếm ví đang mở]({{< ref-fallback "library/search" >}}) | ✅ [Tìm kiếm ví đang mở](https://www.nobsbitcoin.com/sparrow-wallet-v1-8-0/) |
| Phân tích giao dịch | ✅ Kiểm soát coin, [Luồng tiền]({{< ref-fallback "library/money-flow-diagram" >}}) và [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) | ✅ Kiểm soát coin và Trình chỉnh sửa giao dịch |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ❌ Chỉ có các tính năng tích hợp sẵn |
| Đồng bộ riêng tư | ✅ [Bộ lọc gọn]({{< ref-fallback "library/compact-block-filters" >}}); Không có truy vấn Electrum | 🟡 Bitcoin Core hoặc Electrum của riêng bạn |
| Đồng bộ riêng tư theo mặc định | ✅ [Bộ lọc gọn]({{< ref-fallback "library/compact-block-filters" >}}) | 🟡 [Máy chủ công khai](https://sparrowwallet.com/docs/quick-start.html); Node riêng là tùy chọn |
| Hỗ trợ node riêng | 🟡 [Peer hoặc máy chủ riêng]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core hoặc Electrum](https://sparrowwallet.com/docs/connect-node.html) |
| Xác thực bằng full node | 🟡 Node riêng xác thực; bộ lọc thì không | ✅ Thông qua node Bitcoin Core riêng |
| Mã nguồn mở | ✅ [Mã nguồn mở](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Mã nguồn mở |
| Bản phát hành có chữ ký | ✅ [Bản phát hành có chữ ký]({{< ref-fallback "library/reproducibility-and-security" >}}) | ✅ [Tệp kê khai có chữ ký](https://sparrowwallet.com/download/) |
| Bản dựng có thể tái lập | 🟡 [Linux; Windows (đã gỡ chữ ký)]({{< ref-fallback "library/reproducibility-and-security" >}}); Không bao gồm macOS | 🟡 [Tệp nhị phân](https://github.com/sparrowwallet/sparrow/blob/master/docs/reproducible.md); trước khi đóng gói |
| Xác minh độc lập | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/sparrow/) |
{ .table .table-striped .align-middle }

</div>

[ Xem tất cả so sánh ví]({{< ref-fallback "library/wallet-comparisons" >}})
