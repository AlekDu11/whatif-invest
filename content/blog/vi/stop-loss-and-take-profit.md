---
title: "Cắt lỗ và chốt lời: cách đặt stop-loss và take-profit, từng bước"
description: Cắt lỗ tự động bán để giới hạn khoản lỗ, chốt lời tự động bán để giữ khoản lãi. Cách đặt cả hai trong 5 bước, ví dụ có số liệu và 3 sai lầm lớn nhất.
date: 2026-12-05T13:45:00Z
category: learn
track: trading
step: 9
assets: btc, spy
stat: "1 : 2"
stat_label: ví dụ tỷ lệ rủi ro/lợi nhuận — chịu rủi ro 20 USD để nhắm 40 USD; khi đó sai 2 trong 3 lệnh vẫn hòa vốn (trước phí)
---
**Cắt lỗ và chốt lời là gì?** **Cắt lỗ** (stop-loss) là lệnh tự động bán nếu giá giảm đến mức bạn chọn, để một lệnh xấu chỉ làm bạn mất đúng số đã tính trước. **Chốt lời** (take-profit) là lệnh tự động bán khi giá tăng đến mục tiêu của bạn, để khoản lãi được giữ lại mà không cần ngồi canh màn hình. Hãy đặt cả hai **ngay lúc mở lệnh**, không phải để sau.

> **Điểm chính**
> - Đặt cắt lỗ ở chỗ ý tưởng của bạn rõ ràng đã sai (ví dụ ngay dưới một vùng hỗ trợ), không phải ở một con số tròn tùy tiện hay một khoản "đau ví".
> - Cắt lỗ đảm bảo **bán được**, không đảm bảo **giá bán**: khi giá nhảy cóc (gap) hoặc sập mạnh, lệnh có thể khớp thấp hơn nhiều so với mức của bạn.
> - So khoảng cách đến điểm chốt lời với khoảng cách đến điểm cắt lỗ. Ở tỷ lệ 1 : 2, bạn chịu rủi ro 1 USD để nhắm 2 USD.

Trước hết, nói thật: phần lớn người trading đều thua lỗ. Cơ quan quản lý châu Âu ESMA thấy 74–89% tài khoản cá nhân giao dịch CFD (cược giá có đòn bẩy) bị lỗ. Cắt lỗ và chốt lời không làm bạn có lãi — chúng giữ khoản lỗ nhỏ và giúp quyết định có kế hoạch.

## Ý tưởng trong một phút

Khi bạn mua, có ba mức giá quan trọng:

- **Giá vào** — chỗ bạn mua.
- **Cắt lỗ** — dưới giá vào. "Nếu giá về đây, ý tưởng của tôi sai; bán."
- **Chốt lời** — trên giá vào. "Nếu giá lên đây, tôi hài lòng; bán."

Trang dành cho nhà đầu tư của cơ quan quản lý Mỹ giải thích rằng lệnh stop trở thành **lệnh thị trường** khi chạm giá stop — nó bán ở mức giá có sẵn tiếp theo. Còn lệnh **stop-limit** trở thành lệnh giới hạn: không bao giờ bán dưới mức giới hạn của bạn, nhưng khi giá rơi nhanh có thể không bán được chút nào. **Trailing stop** (cắt lỗ động) đi lên khi giá tăng (ví dụ luôn thấp hơn giá cao nhất 10%) và không bao giờ đi xuống.

**Tỷ lệ rủi ro/lợi nhuận** so sánh hai khoảng cách này. Cắt lỗ cách 2 USD và mục tiêu cách 4 USD = 1 : 2.

## Từng bước: đặt cắt lỗ và chốt lời

1. **Bước 1 — Quyết định trước khi mua.** Ghi ra giá vào, mức cắt lỗ và mục tiêu. Nếu bạn không nói được mình sai ở đâu, đừng mở lệnh.
2. **Bước 2 — Đặt cắt lỗ ở mức hợp lý:** hơi thấp hơn đáy gần nhất hoặc một [vùng hỗ trợ]({lang}/blog/support-and-resistance/) nơi giá từng bật lên. Chừa một khoảng nhỏ để dao động bình thường không chạm tới.
3. **Bước 3 — Tính khối lượng vị thế từ mức cắt lỗ.** Dùng [quy tắc 1%]({lang}/blog/position-size-and-the-1-percent-rule/): số tiền chấp nhận mất ÷ khoảng cách đến cắt lỗ = mua bao nhiêu.
4. **Bước 4 — Đặt mục tiêu.** Chọn mức xa ít nhất gấp đôi khoảng cắt lỗ (1 : 2), tốt nhất là gần một vùng kháng cự nơi người bán từng xuất hiện. Nếu kháng cự gần nhất còn gần hơn thế, có lẽ lệnh này không đáng làm.
5. **Bước 5 — Nhập cả hai lệnh trong ứng dụng.** Ở đa số sàn và công ty môi giới, mở form đặt lệnh và tìm "TP/SL", "Stop-loss / Take-profit" hoặc "bracket order"; điền giá kích hoạt, rồi xem danh sách lệnh đang mở để chắc chắn cả hai thật sự có ở đó. Ví dụ trên Hyperliquid, TP/SL kích hoạt theo **mark price** (giá tham chiếu hợp lý), và TP/SL dạng thị trường chấp nhận trượt giá đến 10%, theo tài liệu của sàn.

## Ví dụ có số liệu

Bạn có tài khoản trading 2.000 USD và chịu rủi ro 1% = **20 USD** mỗi lệnh. Một đồng coin đang giao dịch ở **50 USD**; giá đã hai lần bật lên quanh 47 USD.

| | Giá | Khoảng cách | Kết quả với 5 coin |
|---|---|---|---|
| Giá vào | 50 USD | — | dùng 250 USD |
| Cắt lỗ | 46 USD | thấp hơn 4 USD | **−20 USD** (1% tài khoản) |
| Chốt lời | 58 USD | cao hơn 8 USD | **+40 USD** (2% tài khoản) |

Rủi ro 4 USD, lợi nhuận 8 USD → **1 : 2**. Giờ đến phép tính làm nên giá trị: với 1 : 2, bạn mất 20 USD khi sai và được 40 USD khi đúng. Trong 3 lệnh, 2 lệnh thua (−40 USD) và 1 lệnh thắng (+40 USD) = hòa vốn trước phí. Bạn không cần đúng phần lớn thời gian — nhưng phí và trượt giá (khớp ở giá tệ hơn dự tính) đẩy điểm hòa vốn lên cao hơn.

Và lời cảnh báo bằng con số: nếu tin xấu ập đến qua đêm và coin mở cửa ở **42 USD**, một lệnh cắt lỗ thường ở 46 USD sẽ bán quanh 42 USD. Khi đó bạn lỗ 5 × 8 USD = 40 USD, gấp đôi kế hoạch. Vì vậy khi còn đang học, hãy giữ vị thế nhỏ và tránh đòn bẩy.

Để so sánh, Bitcoin lúc này: {{price:btc}}, {{fromath:btc}} so với đỉnh kỷ lục — những biến động cỡ đó chính là lý do phải đặt cắt lỗ trước, không phải sau.

> **⚠️ Cẩn thận**
> - **Dời cắt lỗ xuống thấp hơn** khi giá đến gần ("rồi nó sẽ bật lại"). Việc này biến khoản lỗ 1% có kế hoạch thành 5% hoặc hơn. Chỉ được dời cắt lỗ **lên** (về phía có lãi), không bao giờ xuống.
> - **Cắt lỗ quá sát.** Cắt lỗ cách 0,5% với một đồng coin dao động 5% mỗi ngày sẽ bị nhiễu bình thường quét trúng. Xem giá thường dao động bao nhiêu trước khi chọn.
> - **Dùng đòn bẩy mà không cắt lỗ.** Với tiền vay, sàn có thể đóng (thanh lý) vị thế của bạn trước khi bạn kịp phản ứng. Xem điều đó xảy ra với trader thật trên [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/).

## Ý nghĩa nếu bạn mua đều đặn

Nếu bạn mua một ít mỗi tháng và giữ nhiều năm — một [quỹ S&P 500]({lang}/spy/) rộng hay [Bitcoin]({lang}/btc/) — thường bạn **không** cần cắt lỗ: lệnh cắt lỗ sẽ đẩy bạn ra khỏi kế hoạch dài hạn ở mỗi nhịp giảm bình thường. Cắt lỗ và chốt lời là công cụ cho một "túi" tiền nhỏ, riêng biệt, dùng để giao dịch ngắn hạn. Hãy tách riêng hai túi.

Tiếp theo trên WhatIfStack: xem vị thế của các trader lớn bị đóng ra sao trên [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/), đọc [mục Trading]({lang}/trading/), theo dõi vị thế trong [danh mục]({lang}/me/) và tìm mọi bài học ở [trang Học]({lang}/learn/).

## Nguồn

- [Investor.gov (SEC): Investor bulletin — stop, stop-limit and trailing stop orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [ESMA: biện pháp can thiệp sản phẩm với CFD và quyền chọn nhị phân (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Hyperliquid Docs: lệnh chốt lời và cắt lỗ (TP/SL)](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/take-profit-and-stop-loss-orders-tp-sl)
- [FINRA: Frequent intraday trading — understanding the basics](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Không phải lời khuyên đầu tư.*
