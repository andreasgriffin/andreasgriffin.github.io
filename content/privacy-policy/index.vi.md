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

### Siêu dữ liệu về ví và tài khoản tài chính

Bitcoin-Safe lưu trữ trạng thái ví và siêu dữ liệu liên quan trong cơ sở dữ liệu ví cục bộ trên thiết bị của bạn. Tùy thuộc vào ví và tính năng bạn sử dụng, điều này có thể bao gồm:

- Tên ví, tài khoản và cấu trúc tài khoản.
- Bộ mô tả đầu ra, khóa chung mở rộng (xpub), dấu vân tay chính, đường dẫn phái sinh và cấu hình người ký.
- Nhận và thay đổi địa chỉ, ID và lịch sử giao dịch, đầu ra giao dịch chưa được chi tiêu (UTXO), số dư và trạng thái blockchain liên quan.
- Nhãn địa chỉ và giao dịch, danh mục tiền xu, ghi chú hoặc bản ghi nhớ và siêu dữ liệu ví khác.
- Siêu dữ liệu tài khoản công khai được nhập từ các ứng dụng ví được hỗ trợ hoặc tệp sao lưu ví.

Thông tin này có thể tiết lộ quyền sở hữu ví, số dư, hoạt động tài chính hoặc mối quan hệ giữa các địa chỉ. Đó có thể là thông tin tài chính nhạy cảm ngay cả khi nó bao gồm khóa công khai hoặc dữ liệu chuỗi khối công khai thay vì khóa riêng tư hoặc cụm từ khôi phục.

### Cơ sở dữ liệu và mã hóa ví cục bộ

Cơ sở dữ liệu ví vẫn còn trên thiết bị của bạn. **Bitcoin-Safe không bao giờ tải chính cơ sở dữ liệu ví lên một trang web.** Cơ sở dữ liệu không được gửi đến trang web của Bitcoin-Safe hoặc được tải lên dưới dạng tệp cơ sở dữ liệu lên một trang web khác.

Nếu bạn đặt mật khẩu ví, dữ liệu ví được lưu trữ trên thiết bị của bạn sẽ được mã hóa bằng mật khẩu đó. Nếu bạn không đặt mật khẩu ví, tính năng mã hóa dựa trên mật khẩu này sẽ không được bật. Giữ an toàn cho thiết bị của bạn và mọi tệp ví hoặc bản sao lưu đã xuất.

Việc cơ sở dữ liệu không được tải lên không có nghĩa là không có thông tin cá nhân nào liên quan đến ví được truyền đi. Một số kết nối mạng và tính năng tùy chọn gửi các yêu cầu cụ thể hoặc tin nhắn được mã hóa như mô tả bên dưới. Những lần truyền này tách biệt với việc tải lên cơ sở dữ liệu ví cục bộ.

### Dịch vụ mạng và các tính năng tùy chọn

- **Thông tin về phí và đồng nghiệp của Bitcoin:** Bitcoin-Safe sử dụng các đồng nghiệp của Bitcoin để truy xuất và quét dữ liệu chuỗi khối bằng Bộ lọc khối nhỏ gọn mà không cần truy vấn máy chủ Electrum để tìm địa chỉ ví theo mặc định. Nó cũng yêu cầu thông tin về phí từ [mempool.space](https://mempool.space/). Các dịch vụ này có thể quan sát siêu dữ liệu kết nối như địa chỉ IP của bạn và các yêu cầu mạng mà chúng nhận được.
- **Máy chủ tùy chỉnh:** Nếu bạn định cấu hình máy chủ Electrum, Esplora hoặc RPC, Bitcoin-Safe sẽ gửi cho máy chủ đó các yêu cầu cần thiết cho các chức năng ví mà bạn sử dụng. Tùy thuộc vào máy chủ và giao thức, nhà điều hành có thể xem thông tin liên quan đến ví như địa chỉ, tập lệnh, ID giao dịch hoặc hoạt động được liên kết với kết nối của bạn.
- **Đồng bộ hóa & Trò chuyện:** Nếu bạn bật Đồng bộ hóa & Trò chuyện, Bitcoin-Safe sẽ gửi các tin nhắn cộng tác và đồng bộ hóa được mã hóa riêng biệt đến các máy chủ chuyển tiếp đã định cấu hình để các thiết bị được phê duyệt của bạn có thể trao đổi thông tin. Đây không phải là bản tải lên của cơ sở dữ liệu ví. Người vận hành chuyển tiếp vẫn có thể quan sát siêu dữ liệu kết nối, chẳng hạn như địa chỉ IP, thời gian kết nối và mẫu lưu lượng truy cập. Bạn có thể định cấu hình rơle của riêng mình trong cài đặt của tính năng.
- **Plugin của bên thứ ba:** Plugin có thể được cấp quyền truy cập vào thông tin ví, bao gồm nhãn, địa chỉ và giao dịch. Một plugin có thể xử lý hoặc truyền thông tin mà nó có thể truy cập tùy theo chức năng và thông lệ của nhà xuất bản. Chỉ cài đặt plugin từ nhà xuất bản mà bạn tin tưởng và xem lại thông tin bảo mật của họ.
- **Nhập và xuất:** Các tệp bạn chọn nhập sẽ được Bitcoin-Safe xử lý cho lần nhập được yêu cầu. Các tệp ví và bản sao lưu đã xuất là các bản sao riêng biệt và có thể chứa siêu dữ liệu tài khoản hoặc ví nhạy cảm; bảo vệ chúng một cách cẩn thận.

Dự án Bitcoin-Safe không kiểm soát các hoạt động bảo mật của nhà điều hành nút bên ngoài, nhà cung cấp máy chủ, nhà điều hành chuyển tiếp hoặc nhà xuất bản plugin bên thứ ba. Chính sách và cài đặt riêng của họ được áp dụng khi bạn sử dụng dịch vụ của họ.

## Trang web

Trang web này không thu thập dữ liệu và không đặt cookie.
