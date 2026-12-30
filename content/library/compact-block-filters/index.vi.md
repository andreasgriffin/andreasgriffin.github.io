---
aliases:
  - "/vi/knowledge/compact-block-filters/"
title: "Bộ lọc khối nhỏ gọn"
description: "Bộ lọc khối nhỏ gọn cho phép đồng bộ hóa Bitcoin-Safe một cách riêng tư mà không để lộ ví của bạn với máy chủ Electrum."
draft: false
bucket: features
tags: ["Featured"]
images: ["logo.jpg" ]
keywords:
  - "Bitcoin-Safe"
  - "compact block filters"
  - "CBF"
  - "electrum"
  - "privacy"
  - "Bitcoin wallet"
  - "Bitcoin Core"
  - "BDK"
weight: 100
---

# {{< page-title >}} {.h2}

**Bộ lọc khối nhỏ gọn (CBF)** cho phép [Bitcoin-Safe]({{< ref-fallback "/" >}}) quét chuỗi khối mà không cần hỏi máy chủ Electrum địa chỉ nào thuộc về bạn.

![Bitcoin-Safe tải xuống các bộ lọc khối nhỏ gọn từ một số đồng nghiệp Bitcoin Core ngẫu nhiên.](logo.jpg)
{ .img-fluid .float-end .ms-4 .mb-3 style="max-width: 260px;" }

Thay vì truy vấn máy chủ trung tâm, Bitcoin-Safe tải xuống một bộ lọc nhỏ cho từng khối từ các đồng nghiệp Bitcoin Core ngẫu nhiên. Ví của bạn sẽ kiểm tra cục bộ các bộ lọc đó và chỉ tải xuống toàn bộ khối khi cần.

### CBF vs Electrum

<div class="table-responsive mb-4">
  <table class="table table-striped align-middle">
    <thead>
      <tr>
        <th scope="col">Tính năng</th>
        <th scope="col">Bộ lọc khối nhỏ gọn</th>
        <th scope="col">Máy chủ Electrum</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Sự riêng tư</th>
        <td><span class="text-success fw-semibold">Tốt</span> - Dữ liệu ví vẫn cục bộ</td>
        <td><span class="text-danger fw-semibold">Xấu</span> - Máy chủ có thể tìm hiểu địa chỉ và lịch sử của bạn</td>
      </tr>
      <tr>
        <th scope="row">Nguồn dữ liệu</th>
        <td><span class="text-success fw-semibold">Tốt</span> - Các đồng nghiệp Bitcoin Core ngẫu nhiên</td>
        <td><span class="text-warning fw-semibold">Trung lập</span> - Một máy chủ được chọn</td>
      </tr>
      <tr>
        <th scope="row">Đồng bộ hóa lần đầu</th>
        <td><span class="text-warning fw-semibold">Trung lập</span> - Thường chậm hơn</td>
        <td><span class="text-success fw-semibold">Tốt</span> - Thường nhanh hơn</td>
      </tr>
      <tr>
        <th scope="row">Đang đồng bộ hóa</th>
        <td><span class="text-success fw-semibold">Tốt</span> - Rất nhanh sau lần đồng bộ đầu tiên</td>
        <td><span class="text-success fw-semibold">Tốt</span> - Thường nhanh</td>
      </tr>
      <tr>
        <th scope="row">Tốt nhất cho</th>
        <td><span class="text-success fw-semibold">Tốt</span> - Người dùng tập trung vào quyền riêng tư</td>
        <td><span class="text-success fw-semibold">Tốt</span> - Thiết lập và phục hồi nhanh nhất</td>
      </tr>
    </tbody>
  </table>
</div>

###Tại sao nên sử dụng CBF

- Quyền riêng tư tốt hơn: ví của bạn không bao giờ hỏi máy chủ về địa chỉ của bạn.
- Không có người lập chỉ mục đáng tin cậy: Bitcoin-Safe nói chuyện trực tiếp với mạng Bitcoin.
- Đồng bộ hóa nhẹ: bộ lọc nhỏ nên bạn không cần chuỗi khối đầy đủ.

### Điều gì sẽ xảy ra

- Khôi phục ví mới hoặc ví: thường mất **5 đến 30 phút** cho lần đồng bộ hóa đầu tiên.
- Ví đã được đồng bộ hóa: thường bắt kịp **rất nhanh**, thường trong **dưới 30 giây**.
- Chuyển từ Electrum sang CBF: thường cũng **dưới 30 giây**.

Bạn có thể chọn số lượng đồng nghiệp mà Bitcoin-Safe kết nối. Nhiều đồng nghiệp hơn sẽ cải thiện khả năng dự phòng nhưng thường tăng mức sử dụng băng thông và thời gian đồng bộ hóa. Mặc định là **2** ngang hàng.

### Giao dịch chưa được xác nhận

CBF chỉ bao gồm ** các khối được xác nhận**. Để nhận thông báo về các khoản thanh toán sắp đến chưa được xác nhận, hãy để [Đã bật thông báo giao dịch tức thì]({{< ref-fallback "library/instant-transactions-notifications/" >}}), đây là mặc định.

### Ghi chú kỹ thuật

Bộ lọc khối nhỏ gọn được xác định trong [BIP158](https://bips.dev/158/). Bitcoin-Safe sử dụng mô-đun lọc khối nhỏ gọn [Kyoto mã nguồn mở cho BDK](https://github.com/2140-dev/kyoto).

Bạn cũng có thể sử dụng nút Bitcoin Core của riêng mình làm nút ngang hàng ban đầu trong cài đặt _Giám sát mạng Bitcoin_.

![Cài đặt nút ban đầu]({{< page-resource-url "inital-node.png" >}})
{ .img-fluid .mb-5   style="max-width: 414px;" }
