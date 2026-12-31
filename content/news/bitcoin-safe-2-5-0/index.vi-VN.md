---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0: bản phát hành Proof-of-Keys"
date: "2026-12-30"
draft: false
description: "Bảng điều khiển ví rõ ràng hơn, thanh toán dễ dàng hơn, những cách mới để bảo vệ khóa của bạn và tầm nhìn về quyền tự lưu ký Bitcoin trong năm 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Thông báo phát hành</p>
    <h2 class="display-6 mb-3">Cái nhìn rõ ràng hơn về Bitcoin của bạn. Tầm nhìn lớn hơn về quyền tự lưu ký.</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0 giúp các thao tác ví hằng ngày trở nên tự nhiên hơn. Phiên bản này cũng đưa chúng tôi đến gần hơn với mục tiêu giúp cá nhân, gia đình và doanh nghiệp tự tin quản lý tài sản lưu trữ lạnh.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Tải Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Khám phá bản phát hành</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Giao diện mới cho ví của bạn</h2><p class="mb-0">Bảng điều khiển được thiết kế lại và quy trình gửi đơn giản hơn giúp làm nổi bật những thông tin bạn cần.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Công cụ phát triển cùng bạn</h2><p class="mb-0">Các plugin tự lưu ký miễn phí và công cụ kinh doanh trả phí hỗ trợ nhiều cách sử dụng Bitcoin khác nhau.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Hướng tới năm 2027</h2><p class="mb-0">Một nền tảng lâu dài cho lưu trữ lạnh, được phát triển công khai và duy trì nhờ cộng đồng.</p></div></div></a></div>
</div>

## Một chiếc ví mang lại cảm giác thân thuộc {#dashboard}

Lưu trữ lạnh được thiết kế cho dài hạn, nhưng mỗi khi mở ví, bạn vẫn nên cảm thấy thân thuộc. Bảng điều khiển được thiết kế lại tập hợp số dư, lịch sử và địa chỉ nhận vào một giao diện rõ ràng hơn. Các danh mục giúp bạn hiểu rõ ý nghĩa của những con số đó: mục tiêu tiết kiệm của gia đình và khoản dự trữ của doanh nghiệp đều có thể có vị trí riêng.

![Bảng điều khiển ví Bitcoin-Safe được thiết kế lại, hiển thị biểu đồ số dư, danh mục, địa chỉ nhận và lịch sử giao dịch](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Việc gửi Bitcoin cũng trở nên đơn giản hơn. Chọn danh mục chi tiêu ngay trên màn hình Gửi và giữ bảng đầu vào ở trạng thái thu gọn khi bạn muốn có quy trình thanh toán gọn gàng. Khi cần chọn từng đồng coin riêng lẻ, hãy mở rộng bảng để chọn UTXO chi tiết. Danh sách ví, tra cứu địa chỉ và các điều khiển danh mục cũng hoạt động nhanh hơn.

## Những cải tiến nhỏ tạo nên khác biệt

Quét mượt mà hơn hay bản sao lưu rõ ràng hơn có thể không phải là thay đổi ngoạn mục, nhưng chính những điều này giúp việc tự lưu ký trở nên thoải mái hơn trong thực tế.

- **Quét QR tốt hơn:** tỷ lệ nhận diện trong thử nghiệm tăng từ 25% lên 46%, trong khi mức sử dụng CPU giảm 44%.
- **Thêm lựa chọn phần cứng:** hiện đã hỗ trợ [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) và [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}). Bạn cũng có thể kiểm tra firmware của thiết bị ký và các bản cập nhật hiện có từ menu thiết bị ký.
- **[Phiếu sao lưu PDF]({{< ref-fallback "library/pdf-export" >}}) được thiết kế lại:** phiếu mới trình bày những thông tin bạn có thể cần khi khôi phục ví. Phiếu này bổ trợ cho [bản xuất thông tin thừa kế]({{< ref-fallback "library/inheritance-export" >}}), giúp người thừa kế hiểu các ví của bạn, và [bản sao kê số dư]({{< ref-fallback "library/balance-statement" >}}), cung cấp bản tổng quan số dư dưới dạng PDF.
- **Cài đặt trên macOS dễ dàng hơn:** [Homebrew]({{< ref-fallback "download" >}}#macos) cung cấp cách cài Bitcoin-Safe liền mạch chỉ bằng một lệnh, bên cạnh các tùy chọn tải xuống hiện có.

## Bộ công cụ phù hợp với cách bạn sử dụng Bitcoin {#plugins}

Trong [phiên bản 2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}), chúng tôi đã giới thiệu nền tảng cho plugin. Nền tảng đó đang trở thành một bộ công cụ: hãy giữ lại những tính năng hữu ích với bạn và để Bitcoin-Safe thích ứng khi nhu cầu thay đổi.

Đối với nhu cầu tự lưu ký hằng ngày, các plugin miễn phí bao gồm [Key Health]({{< ref-fallback "plugins/key-health" >}}), giúp bạn theo dõi hoạt động của thiết bị ký và kiểm tra xem thiết bị có thể ký hay không; và [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), giúp các thiết bị đáng tin cậy chia sẻ nhãn, tin nhắn và giao dịch để cùng ký. [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) cung cấp một cách khác để khám phá lịch sử các đồng coin của bạn.

Doanh nghiệp và những người có quy trình phức tạp hơn cũng có thể chọn plugin trả phí. [Schedule]({{< ref-fallback "plugins/schedule" >}}) giúp sắp xếp các khoản thanh toán một lần hoặc định kỳ; khi đến hạn, chính bạn sẽ xem xét, ký và phát giao dịch. [Notifications]({{< ref-fallback "plugins/notifications" >}}) có thể gửi các cảnh báo ví và ứng dụng được chọn đến những kênh như email, lịch, Nostr hoặc webhook. Kết hợp lại, các công cụ này giúp đưa Bitcoin vào quy trình làm việc thường nhật mà vẫn để bạn nắm quyền kiểm soát.

## Trò chuyện với người thật khi bạn cần

Tự lưu ký có thể đặt ra những câu hỏi cần nhiều hơn một tab trình duyệt khác. Chúng tôi đã giới thiệu dịch vụ [tư vấn]({{< ref-fallback "consulting" >}}) để cung cấp hướng dẫn riêng theo hình thức một-kèm-một về Bitcoin, bảo mật ví và Bitcoin-Safe, dù bạn mới bắt đầu hay đang cân nhắc một cấu hình multisig nâng cao hơn.

## Chặng đường phía trước: năm 2027 và xa hơn nữa {#vision}

Tầm nhìn của chúng tôi là đưa Bitcoin-Safe trở thành nơi tập trung để quản lý lưu trữ lạnh: một công cụ mà cá nhân có thể hiểu, gia đình có thể cùng sử dụng và doanh nghiệp có thể tích hợp vào quy trình riêng. Công cụ này nên giúp mọi người biết mình đang có gì, phối hợp khi cần hành động và chăm sóc các khóa cùng bản sao lưu giúp quyền tự lưu ký trở nên khả thi.

Trong năm 2027, chúng tôi muốn tiếp tục tiến gần hơn đến tầm nhìn đó bằng cách làm cho các thao tác hằng ngày rõ ràng hơn, củng cố công cụ chăm sóc khóa dài hạn và cộng tác, đồng thời phát triển quy trình thực tế cho các tổ chức. Chúng tôi cũng muốn Bitcoin-Safe tiếp cận nhiều người hơn bằng ngôn ngữ của họ. Đây là những định hướng cho hành trình, không phải lời hứa về tính năng hay thời điểm cụ thể; trải nghiệm và phản hồi của bạn sẽ giúp định hình những bước tiếp theo.

## Phát triển công khai, cùng nhau hỗ trợ

Phần mềm mã nguồn mở và miễn phí cần nhiều hơn những ý định tốt đẹp để tồn tại lâu dài. Phần mềm cần thời gian cho phát triển, đánh giá, bảo trì, dịch thuật và công việc kiên nhẫn hỗ trợ mọi người. Plugin trả phí và dịch vụ tư vấn là một phần trong nỗ lực giúp công việc đó bền vững, đồng thời vẫn giữ Bitcoin-Safe và các công cụ tự lưu ký cốt lõi dễ tiếp cận.

Có nhiều cách để tham gia đóng góp: giúp ai đó bắt đầu, [cho chúng tôi biết điều gì có thể tốt hơn](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [báo lỗi](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [cải thiện bản dịch](https://hosted.weblate.org/engage/bitcoin-safe/), hoặc [ủng hộ dự án]({{< ref-fallback "donate" >}}). Mỗi đóng góp đều giúp chương tiếp theo trở thành hiện thực.

Xin cảm ơn tất cả những người đã thử nghiệm, dịch thuật, đóng góp, quyên góp và chia sẻ Bitcoin-Safe. Cùng nhau, chúng ta hãy giúp việc tự lưu ký trở nên dễ tiếp cận hơn một chút.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Bạn đã sẵn sàng khám phá Bitcoin-Safe 2.5.0 chưa?</h2>
  <p class="mb-3">Hãy trải nghiệm bảng điều khiển mới và khám phá những công cụ phù hợp với hành trình lưu trữ lạnh của riêng bạn.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Tải Bitcoin-Safe</a>
</div>
