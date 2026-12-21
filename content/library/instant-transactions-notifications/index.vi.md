---
aliases:
  - "/vi/knowledge/instant-transactions-notifications/"
title: "Thông báo giao dịch tức thời"
description: "Cách Bitcoin-Safe nhận thông báo giao dịch tức thì"
draft: false
bucket: features
images: ["logo.png" ]
keywords: [
  "secure Bitcoin wallet for families",
  "bitcoin",
  "bitcoin saving",
  "hardware signer",
  "Bitcoin Custodians",
  "Financial Advisors",
  "bitcoin wallet",
  "trezor",
  "usa bitcoin",
  "BTC",
  "HODL",
  "BitcoinSecurity",
  "Instant transaction notifications"
]

# embedding videos can be done with
# {{< youtube-embed link="https://www.youtube.com/watch?v=dbSmQmt0uDI" >}}
# or the list will be rendered below the content
# videos:
#   - "https://www.youtube.com/watch?v=GykmXP6Z1zM"
weight: 0
---



![Logo an toàn bitcoin](logo.png)
{ .img-fluid .mb-5 .float-end style="max-width: 300px;" }


### {{< page-title >}}




**Bitcoin-Safe** (bắt đầu từ phiên bản **1.5.0**) hỗ trợ thông báo tức thì về các giao dịch Bitcoin đến có liên quan đến ví của bạn. Đây là cách nó hoạt động dưới mui xe:




##### 1. 📡 Lắng nghe Mạng P2P Bitcoin

Bitcoin-Safe kết nối trực tiếp với một hoặc nhiều nút **Bitcoin Core**, tham gia vào mạng ** ngang hàng (P2P)** toàn cầu. Các nút này liên tục trao đổi các giao dịch mới được phát sóng nhằm đưa vào **mempool**.

Bitcoin-Safe lắng nghe một cách thụ động những tin nhắn được phát sóng này và kiểm tra xem:

* có giao dịch nào liên quan đến **địa chỉ** hoặc **UTXOs** từ ví của bạn.

✅ **Bảo vệ quyền riêng tư**
Phương pháp này là hoàn toàn riêng tư. Nó không tiết lộ bất cứ điều gì về ví của bạn với thế giới bên ngoài.
Bitcoin-Safe hoạt động giống như một nút Bitcoin Core thông thường: nó chỉ lắng nghe lưu lượng truy cập P2P công khai — không bao giờ thông báo hoặc yêu cầu bất kỳ điều gì cụ thể đối với ví của bạn.



##### 2. 🧠 Tìm thấy kết quả phù hợp — Điều gì xảy ra tiếp theo?

Nếu tìm thấy giao dịch trùng khớp, Bitcoin-Safe sẽ phản ứng khác nhau tùy thuộc vào chương trình phụ trợ bạn đang sử dụng:

###### Tùy chọn A: ⚡ Phần cuối Electrum hoặc Esplora

* Bitcoin-Safe sẽ **kích hoạt đồng bộ hóa nền** để lấy toàn bộ trạng thái giao dịch và ví từ máy chủ.

###### Tùy chọn B: 🔍 Bộ lọc khối nhỏ gọn (Chế độ Neutrino)

* Ví sẽ ** trực tiếp thêm giao dịch chưa được xác nhận** vào dữ liệu ví cục bộ của bạn - không cần tra cứu thêm.



#### ⚙️ Hành vi chọn tham gia/không tham gia

Để tôn trọng tùy chọn của người dùng và cài đặt quyền riêng tư:

* 🔒 **Đối với người dùng hiện tại** nâng cấp lên phiên bản 1.5.0 trở lên, tính năng này là **opt-in theo mặc định** — bạn có thể bật tính năng này theo cách thủ công trong cài đặt mạng.
* 🚀 Đối với người dùng mới, tính năng này được bật theo mặc định. Người dùng có thể từ chối. Nó bảo vệ quyền riêng tư và giúp theo dõi hoạt động của ví trong thời gian thực.

Bạn vẫn có toàn quyền kiểm soát và có thể chuyển đổi tính năng này bất cứ lúc nào.



![Ảnh chụp màn hình cài đặt thông báo](config.png)
{ .img-fluid .mb-5 }


#### ⚠️ Chỉ những giao dịch được xác nhận mới có thể tin cậy được

Bitcoin-Safe không thể xác thực rằng giao dịch phát sóng là hợp lệ. Kẻ tấn công, đặc biệt là kẻ kiểm soát cả máy chủ Electrum của bạn và nút Bitcoin mà bạn kết nối, có thể:

* Tạo một giao dịch giả mạo liên quan đến địa chỉ của bạn
* Phát nó để kích hoạt thông báo ví
* Đảm bảo nó không bao giờ xác nhận, bởi vì **không hợp lệ** hoặc **xung đột với các quy tắc đồng thuận**





#### ✅ Tóm tắt

Từ phiên bản **1.5.0**, Bitcoin-Safe hỗ trợ thông báo giao dịch tức thì bằng cách:

* Nghe thụ động mạng Bitcoin P2P (như Bitcoin Core)
* Khớp các giao dịch liên quan đến **địa chỉ** hoặc **UTXOs** của ví của bạn
* Tìm nạp chi tiết đầy đủ qua Electrum/Esplora hoặc thêm trực tiếp qua Bộ lọc khối nhỏ gọn
* Không bao giờ tiết lộ bất kỳ dữ liệu ví nào cho thế giới bên ngoài
