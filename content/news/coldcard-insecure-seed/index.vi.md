---
title: "COLDCARD Hạt giống không an toàn"
date: "2026-08-02"
images: ["https://raw.githubusercontent.com/thebitcoinhole/database/refs/heads/master/item-types/hardware-wallets/img/coldcard-mk5-thumb.webp"]
draft: false
description: "Hướng dẫn tối thiểu để chuyển tiền khỏi hạt giống được tạo trên thiết bị Coinkite."
---

[Coinkite đã tiết lộ một điểm yếu trong quá trình tạo hạt giống trên firmware COLDCARD bị ảnh hưởng](https://blog.coinkite.com/coldcard-mk3-seed-generation-warning/). Xem thêm [Phân tích kỹ thuật của Block về dự phòng RNG có thể dự đoán được và reseed](https://engineering.block.xyz/blog/predictable-rng-fallback-and-32-bit-reseed-in-coldcard-firmware) 32-bit. Cập nhật chương trình cơ sở không sửa chữa được hạt giống hiện có.

**Nếu bạn đã tạo hạt giống bằng bất kỳ sản phẩm Coinkite nào, hãy di chuyển SỚM!**

## Danh sách kiểm tra di chuyển

1. Tạo hạt giống hoàn toàn mới trên thiết bị ký **non-COLDCARD** ([xem các thiết bị được hỗ trợ]({{< ref-fallback "library/supported-hardware-signers" >}})). Không sử dụng lại hạt giống cũ. Sau đó, sử dụng người ký đó với trình hướng dẫn thiết lập của Bitcoin-Safe để tạo [ví chữ ký một chữ ký]({{< ref-fallback "library/setup-singlesig-wallet" >}}) hoặc [ví đa chữ ký]({{< ref-fallback "library/setup-multisig-wallet" >}}).
   - Nếu không có sẵn trình ký phần cứng không phải COLDCARD, [MetroVault]({{< ref-fallback "library/supported-hardware-signers/metrovault" >}}) là một tùy chọn trên thiết bị Android chuyên dụng, được khôi phục cài đặt gốc, được giữ ngoại tuyến và chỉ được sử dụng để ký.
   - Hoàn thành quá trình kiểm tra nhận và gửi của trình hướng dẫn để đảm bảo ví mới được thiết lập chính xác: xác minh bản sao lưu và địa chỉ nhận của người ký mới, nhận một lượng thử nghiệm nhỏ và tự gửi thành công đến một địa chỉ được xác minh khác trong ví mới.
2. Ký giao dịch di chuyển:
   - **Nếu ví bị ảnh hưởng là ví một chữ ký:** phát sóng bình thường với mức phí cao nên xác nhận nhanh chóng.
   - **Nếu ví bị ảnh hưởng có nhiều chữ ký:** không phát nó bình thường vì làm như vậy sẽ tiết lộ các khóa công khai của nó trong bộ nhớ công khai. Sao chép giao dịch thô đã ký và gửi trực tiếp qua [MARA Slipstream](https://slipstream.mara.com/).
3. Giữ COLDCARD cũ cho đến khi có đủ số dư và được xác nhận trong ví mới, sau đó nâng cấp lên chương trình cơ sở mới nhất.

Nếu bạn đang giúp ai đó di cư, đừng bao giờ yêu cầu họ chia sẻ, chụp ảnh hoặc nhập từ gốc của họ. Hạt giống phải được giữ ở chế độ riêng tư và chỉ được nhập trên thiết bị ký.
