---
title: "So sánh Bitcoin-Safe và Unchained"
description: "So sánh Bitcoin-Safe và Unchained về thiết lập đa chữ ký, quyền riêng tư, khôi phục và chi phí."
draft: false
logo_url: "https://cdn.prod.website-files.com/69b3f486fbd39248d38ef7da/69c66725f355758e6711aacf_unchained-logo.svg"
logo_name: "Unchained"
logo_background: "dark"
---

# {{< page-title >}}

<div class="table-responsive">

| Tính năng | {{< wallet-comparison-logo "bitcoin-safe" >}} Bitcoin-Safe | {{< wallet-comparison-logo >}} Unchained |
| --- | --- | --- |
| Thiết lập chữ ký đơn | [Trình hướng dẫn thiết lập]({{< ref-fallback "library/setup-singlesig-wallet" >}}) | Quy trình bắt đầu tập trung vào đa chữ ký |
| Thiết lập và kiểm thử đa chữ ký | [Kiểm thử nhận và tự gửi]({{< ref-fallback "library/setup-multisig-wallet" >}}) | [Hướng dẫn thiết lập](https://diy.unchained.com/build-a-vault); các bài kiểm thử chưa được xác minh |
| Hỗ trợ cá nhân | Tài liệu hướng dẫn; tự sắp xếp trợ giúp | Có hỗ trợ concierge |
| Nhà cung cấp nắm giữ một khóa | Không; bạn chọn những người giữ khóa | Có; một khóa vault |
| Chi tiêu không cần nhà cung cấp | Có; những người ký được chọn đáp ứng ngưỡng | Có; khách hàng giữ hai khóa |
| Đồng bộ riêng tư | [Bộ lọc compact]({{< ref-fallback "library/compact-block-filters" >}}); không truy vấn Electrum | Nhà cung cấp nhận khóa công khai |
| Đồng bộ riêng tư theo mặc định | [Bộ lọc compact]({{< ref-fallback "library/compact-block-filters" >}}) | Phương thức đồng bộ chưa được xác minh |
| Quyền riêng tư | Không cần tài khoản lưu ký | Tài khoản, giấy tờ tùy thân và khóa công khai |
| Chi phí | Phần mềm miễn phí; phần cứng tính phí riêng | Vault trả phí; concierge tính phí riêng |
| Thừa kế | [Bản tổng quan có thể in]({{< ref-fallback "library/inheritance-export" >}}); không có dịch vụ quản lý | [Giao thức thừa kế](https://help.unchained.com/unchained-inheritance-materials) |
| Thông tin khôi phục | [PDF descriptor]({{< ref-fallback "library/pdf-export" >}}) và [tổng quan thừa kế]({{< ref-fallback "library/inheritance-export" >}}) | Tệp cấu hình và [Caravan](https://help.unchained.com/what-is-caravan) |
| Mã nguồn mở | [Mã nguồn mở](https://github.com/andreasgriffin/bitcoin-safe) | Nền tảng lưu trữ; [Caravan](https://help.unchained.com/what-is-caravan) là mã nguồn mở |
| Bản phát hành có chữ ký | [Bản phát hành có chữ ký]({{< ref-fallback "library/reproducibility-and-security" >}}) | — Dịch vụ lưu trữ |
| Bản dựng có thể tái lập | [Linux; Windows (đã xóa chữ ký)]({{< ref-fallback "library/reproducibility-and-security" >}}); không bao gồm macOS | — Dịch vụ lưu trữ |
| Xác minh độc lập | [WalletScrutiny](https://walletscrutiny.com/desktop/bitcoin.safe/) | — Dịch vụ lưu trữ |
{ .table .table-striped .align-middle }

</div>

[Xem tất cả so sánh ví]({{< ref-fallback "library/wallet-comparisons" >}})
