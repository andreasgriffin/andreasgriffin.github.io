---
title: "Bitcoin-Safe và Specter Desktop"
description: "So sánh Bitcoin-Safe và Specter Desktop về thiết lập ví, bảo mật và các tính năng được hỗ trợ."
draft: false
logo_url: "https://specter.solutions/assets/Specter_logo_1756046218246-Cuyd3_u2.png"
logo_name: "Specter Desktop"
---

# {{< page-title >}}

<div class="table-responsive">

| Tính năng | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Specter Desktop |
| --- | --- | --- |
| Thiết lập chữ ký đơn | ✅ [Trình hướng dẫn thiết lập]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | ✅ Thiết lập thiết bị và ví |
| Thiết lập và kiểm thử đa chữ ký | ✅ [Kiểm thử nhận và tự gửi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | 🟡 Thiết lập ví và bản sao lưu; chưa xác minh các bài kiểm thử |
| Phần cứng và đa chữ ký | ✅ [Phần cứng và đa chữ ký]({{< ref-fallback "library/supported-hardware-signers" >}}) | ✅ Phần cứng và đa chữ ký |
| PDF sao lưu đa chữ ký | ✅ [Descriptor có thể in]({{< ref-fallback "library/pdf-export" >}}) | ✅ Bản sao lưu có thể in |
| Chia sẻ với người đồng ký | ✅ [Đồng bộ và Trò chuyện]({{< ref-fallback "plugins/sync-chat" >}}) | ❓ Chưa có tài liệu về trò chuyện |
| Plugin | ✅ [Plugin]({{< ref-fallback "plugins" >}}) | ✅ [Tiện ích mở rộng](https://specter-desktop-docs.netlify.app/extensions/intro/) |
| Đồng bộ riêng tư | ✅ [Bộ lọc gọn]({{< ref-fallback "library/compact-block-filters" >}}); không truy vấn Electrum | 🟡 Nút riêng hoặc máy chủ Electrum |
| Mặc định đồng bộ riêng tư | ✅ [Bộ lọc gọn]({{< ref-fallback "library/compact-block-filters" >}}) | ❓ Tùy thuộc vào backend; Spectrum dùng máy chủ công khai |
| Hỗ trợ nút riêng | 🟡 [Peer hoặc máy chủ riêng]({{< ref-fallback "library/compact-block-filters" >}}) | ✅ [Bitcoin Core hoặc Electrum](https://github.com/cryptoadvance/specter-desktop) |
| Xác thực bằng nút đầy đủ | 🟡 Nút riêng xác thực; bộ lọc thì không | ✅ Thông qua nút Bitcoin Core riêng |
| Mã nguồn mở | ✅ [Mã nguồn mở](https://github.com/andreasgriffin/bitcoin-safe) | ✅ Mã nguồn mở |
| Bản phát hành có chữ ký | ✅ [Bản phát hành có chữ ký]({{< ref-fallback "library/reproducibility-and-security" >}}) | ❓ Chưa xác minh |
| Bản dựng có thể tái lập | 🟡 [Linux; Windows (đã bỏ chữ ký)]({{< ref-fallback "library/reproducibility-and-security" >}}); không bao gồm macOS | ❌ Một số bản dựng Linux khác nhau |
| Xác minh độc lập | ✅ [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | ❌ [WalletScrutiny](https://walletscrutiny.com/desktop/specter/) |
{ .table .table-striped .align-middle }

</div>

[Xem tất cả so sánh ví]({{< ref-fallback "library/wallet-comparisons" >}})

