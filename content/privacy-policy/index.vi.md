---
title: "Chính sách bảo mật"
description: "Chính sách bảo mật – Ứng dụng Bitcoin-Safe, Trang web"
draft: false
tags: ["legal"]
menu:
  footer:
    weight: 90
aliases:
  - "/vi/code-signing-policy/"
  - "/vi/bitcoin-safe-privacy-policy/"
---

# Chính sách bảo mật

## Ứng dụng Bitcoin-Safe

Chương trình này sử dụng theo mặc định
- [Bộ lọc khối nhỏ gọn]({{< ref-fallback "library/compact-block-filters" >}}) để tìm nạp và quét dữ liệu blockchain thông qua các đồng nghiệp Bitcoin mà không cần truy vấn máy chủ Electrum để tìm địa chỉ ví
- lấy thông tin phí mempool từ [mempool.space](https://mempool.space/)

Bạn có thể định cấu hình máy chủ Electrum, Esplora hoặc RPC của riêng mình trong "Cài đặt mạng". Ví hiện tại có thể giữ lại cài đặt mạng trước đó.

Khi bật tính năng Đồng bộ hóa&Trò chuyện [chuyển tiếp mặc định](https://github.com/andreasgriffin/bitcoin-nostr-chat/blob/main/bitcoin_nostr_chat/default_relays.py) được sử dụng để truyền dữ liệu được mã hóa đến các thiết bị đáng tin cậy đã được phê duyệt của bạn. Bạn có thể chỉ định (các) chuyển tiếp của riêng mình trong cài đặt Đồng bộ hóa & Trò chuyện.

Các dịch vụ mạng và đồng nghiệp bitcoin có thể thấy siêu dữ liệu kết nối như địa chỉ IP của bạn. Các khối được yêu cầu và máy chủ hoặc rơle bạn chọn cũng có thể ảnh hưởng đến quyền riêng tư.

## Trang web

Trang web này không thu thập dữ liệu và không đặt cookie.
