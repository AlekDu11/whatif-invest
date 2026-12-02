---
title: "Sổ lệnh và chênh lệch giá (spread): cách đọc, từng bước"
description: Ý nghĩa danh sách xanh và đỏ trên màn hình giao dịch, spread và sổ lệnh mỏng làm bạn mất tiền ra sao, kèm ví dụ tính và 3 sai lầm.
date: 2026-12-02T15:25:00Z
category: learn
track: trading
step: 3
assets: btc, aapl
stat: 5%
stat_label: mất ngay khi mua rồi bán lại $100 nếu spread của một coin nhỏ là 0,095 / 0,100
---
**Sổ lệnh là gì?** Đó là danh sách trực tiếp tất cả những người đang chờ mua (bid, thường màu xanh) và chờ bán (ask, thường màu đỏ) ở từng mức giá. **Spread** là khoảng cách giữa giá bid tốt nhất và giá ask tốt nhất — một chi phí ẩn bạn trả mỗi lần mua hoặc bán theo giá thị trường.

> **Ý chính**
> - Ask tốt nhất là giá rẻ nhất bạn có thể mua ngay lúc này; bid tốt nhất là giá cao nhất bạn có thể bán ngay lúc này.
> - Spread là chi phí: với coin hoặc cổ phiếu lớn thì rất nhỏ, với coin nhỏ có thể từ 5% trở lên.
> - Một lệnh thị trường lớn "ăn" qua nhiều mức giá trong sổ lệnh, nên giá trung bình tệ hơn giá trên màn hình (trượt giá — slippage).

## Màn hình, nói đơn giản

Mở màn hình giao dịch của bất kỳ sàn hay công ty môi giới nào, bạn sẽ thấy hai cột số:

- **Ask (đỏ, phía trên):** giá và khối lượng của người bán. Mức thấp nhất là **ask tốt nhất**.
- **Bid (xanh, phía dưới):** giá và khối lượng của người mua. Mức cao nhất là **bid tốt nhất**.
- **Dòng ở giữa:** giá khớp gần nhất — thứ mà hầu hết ứng dụng gọi là "giá".
- **Độ sâu** (bao nhiêu lệnh đang chờ ở mỗi mức): thanh dài là nhiều lệnh, thanh ngắn là ít. Nhiều ứng dụng còn vẽ **biểu đồ độ sâu** — hai "ngọn đồi" mà khoảng trống ở giữa chính là spread.

Mọi **lệnh giới hạn** (xem bài trước về các loại lệnh) nằm chờ trong sổ này cho đến khi có người chấp nhận. **Lệnh thị trường** lấy các lệnh tốt nhất đang chờ sẵn.

## Ví dụ tính (số liệu minh họa)

Giả sử sổ lệnh của một coin trông như sau:

| Phía | Giá | Khối lượng |
|---|---|---|
| Ask | $100.050 | 0,5 |
| Ask | $100.010 | 0,2 |
| Ask (tốt nhất) | $100.000 | 0,1 |
| Bid (tốt nhất) | $99.990 | 0,3 |
| Bid | $99.950 | 0,6 |

- **Spread:** $100.000 − $99.990 = **$10**, khoảng 0,01%. Đó là một thị trường sâu và thanh khoản cao.
- **Bạn bấm Market buy 0,5.** Lệnh lấy 0,1 ở $100.000 ($10.000), 0,2 ở $100.010 ($20.002) và 0,2 còn lại ở $100.050 ($20.010). Tổng **$50.012**, trung bình **$100.024** — cao hơn $24 so với "giá" bạn thấy, chưa tính phí. Đó là **trượt giá**.
- **Còn với một coin nhỏ:** bid tốt nhất $0,095, ask tốt nhất $0,100. Mua $100 → 1.000 token. Bán lại ngay → $95. Bạn mất **5%** chỉ vì spread, dù giá chẳng hề nhúc nhích.

Với tài sản thật, hãy luôn xem sổ lệnh trực tiếp: Bitcoin đang giao dịch ở {{price:btc}}, và trên sàn lớn spread của nó thường chỉ là một phần rất nhỏ của 1%; một cổ phiếu lớn như [Apple]({lang}/aapl/) trong giờ giao dịch bình thường cũng tương tự. Coin nhỏ và công ty nhỏ có thể khác hẳn.

## Từng bước: đọc sổ lệnh trước khi giao dịch

1. **Bước 1 — Mở màn hình giao dịch** và tìm tab "Sổ lệnh" (Order book) (trên điện thoại thường nằm sau biểu tượng nhỏ "Book" hoặc biểu tượng danh sách).
2. **Bước 2 — Tìm bid tốt nhất và ask tốt nhất** — hai con số gần dòng giữa nhất.
3. **Bước 3 — Tính spread theo %:** (ask − bid) ÷ ask × 100. Dưới 0,1% là ổn với người mới; trên 1% là đắt; trên 3% — hãy cân nhắc kỹ.
4. **Bước 4 — Kiểm tra độ sâu** ở phía bạn sẽ khớp: nếu mua, cộng khối lượng phía ask cho đến khi đủ lệnh của bạn. Nếu lệnh cần nhiều mức giá, giá trung bình sẽ tệ hơn.
5. **Bước 5 — Dùng lệnh giới hạn** khi sổ lệnh mỏng: đặt giá bằng hoặc nhỉnh hơn ask tốt nhất một chút, để không bao giờ trả cao hơn dự tính.
6. **Bước 6 — Xem lại vào các khung giờ khác nhau.** Spread giãn rộng vào ban đêm, cuối tuần ở một số thị trường, ngoài giờ giao dịch chứng khoán và khi có tin lớn.

> **⚠️ Cẩn thận**
> - **Lệnh thị trường với coin nhỏ.** Sổ lệnh mỏng cộng spread rộng có thể khiến bạn mất 5–20% chỉ với một cú bấm. Hãy dùng lệnh giới hạn.
> - **Tin vào "bức tường".** Một lệnh khổng lồ trong sổ có thể bị hủy trong một giây (có người đặt tường giả, gọi là spoofing, là hành vi bất hợp pháp ở thị trường có quản lý). Sổ lệnh cho thấy ý định, không phải lời hứa.
> - **Quên tính spread.** Phí + spread + trượt giá bị trả ở mỗi lần mua và mỗi lần bán. Giao dịch càng nhiều càng nhân chúng lên — một lý do khiến các cơ quan quản lý như ESMA nhận thấy phần lớn tài khoản nhỏ lẻ giao dịch CFD có đòn bẩy bị lỗ.

## Ý nghĩa nếu bạn mua đều đặn

Nếu bạn mua một ít mỗi tháng rồi giữ, spread của tài sản lớn chỉ là chi phí nhỏ một lần — nhỏ hơn rất nhiều so với người ra vào mỗi ngày. Chọn tài sản thanh khoản, tránh lệnh thị trường ở thị trường mỏng, và spread hầu như không đáng kể. Ví dụ, $10 mỗi ngày vào Bitcoin trong 3 năm giờ có giá trị {{dca:btc:3}} với số vốn bỏ ra {{dcainv:3}} — kết quả quá khứ, không phải dự báo.

Tiếp theo trên WhatIfStack: xem các nhà giao dịch lớn nhất đặt vị thế ra sao trên [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/), khám phá [trang giao dịch]({lang}/trading/), so sánh [các sàn]({lang}/exchanges/) theo phí và khối lượng, và tìm mọi bài học ở [trang Học]({lang}/learn/).

## Nguồn

- [Investor.gov (SEC): Chênh lệch giá mua – bán](https://www.investor.gov/introduction-investing/investing-basics/glossary/bid-ask-spread)
- [Binance Support: Hiểu về sổ lệnh và độ sâu thị trường](https://www.binance.com/en/support/faq/detail/da311403b10347f09ff783a2525c8aa6)
- [Coinbase Learn: Sổ lệnh là gì?](https://www.coinbase.com/learn/advanced-trading/what-is-an-order-book)
- [ESMA: Thỏa thuận cấm quyền chọn nhị phân và hạn chế CFD (2018)](https://www.esma.europa.eu/node/84933)

*Không phải lời khuyên đầu tư.*
