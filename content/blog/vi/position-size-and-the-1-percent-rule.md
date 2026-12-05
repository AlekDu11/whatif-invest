---
title: "Khối lượng vị thế và quy tắc 1%: mỗi lệnh nên chấp nhận rủi ro bao nhiêu"
description: Quy tắc 1%: nếu lệnh sai, bạn mất tối đa 1% tài khoản. Cách tính khối lượng vị thế trong 5 bước, ví dụ có số liệu và 3 sai lầm lớn nhất.
date: 2026-12-05T03:50:00Z
category: learn
track: trading
step: 8
assets: btc, spy
stat: −9.6%
stat_label: tài khoản sau 10 lệnh thua liên tiếp, mỗi lệnh rủi ro 1% — nếu 10% mỗi lệnh sẽ là −65%
---
**Mỗi lệnh nên chấp nhận rủi ro bao nhiêu?** Nhiều sách hướng dẫn trading dùng **quy tắc 1%**: nếu lệnh đi sai và cắt lỗ (stop-loss) bị kích hoạt, bạn mất không quá 1% toàn bộ tài khoản giao dịch. **Khối lượng vị thế** (mua bao nhiêu) được tính từ giới hạn đó — chứ không phải từ cảm giác chắc chắn của bạn.

> **Điểm chính**
> - **Rủi ro ≠ khối lượng vị thế.** Rủi ro là số tiền bạn mất nếu cắt lỗ bị kích hoạt; bản thân vị thế có thể lớn hơn nhiều so với 1% tài khoản.
> - **Công thức:** khối lượng vị thế = (tài khoản × 1%) ÷ (giá vào − giá cắt lỗ).
> - Rủi ro nhỏ mỗi lệnh giúp bạn sống sót qua chuỗi thua: 10 lần thua liên tiếp ở mức 1% tốn khoảng 9,6% tài khoản; ở mức 10% tốn khoảng 65%.

Trước hết, nói thật: phần lớn người trading đều thua lỗ. Cơ quan quản lý châu Âu ESMA phát hiện 74–89% tài khoản CFD cá nhân (CFD là cược giá có đòn bẩy) bị lỗ. Quy tắc 1% không làm bạn có lãi — nó chỉ ngăn một ý tưởng tồi xóa sạch tài khoản.

## Ý tưởng trong một phút

**Cắt lỗ** (lệnh tự động bán khi giá giảm đến mức bạn chọn) quyết định chỗ bạn thừa nhận mình sai. **Khoảng cách** giữa giá mua và mức cắt lỗ cho biết bạn mất bao nhiêu trên mỗi đồng coin hoặc cổ phiếu. Lấy số tiền bạn chấp nhận mất chia cho khoảng cách đó, bạn biết cần mua bao nhiêu.

Cắt lỗ xa → vị thế nhỏ hơn. Cắt lỗ gần → vị thế lớn hơn. Số tiền chịu rủi ro vẫn như nhau.

## Từng bước: tính khối lượng vị thế

1. **Bước 1 — Ghi lại quy mô tài khoản giao dịch.** Chỉ tiền dành riêng cho trading, không phải tiền tiết kiệm. Ví dụ: **2.000 USD**.
2. **Bước 2 — Chọn mức rủi ro mỗi lệnh.** 1% là phổ biến; người mới thường dùng 0,5%. 1% của 2.000 USD = **20 USD**. Đây là mức tối đa bạn chấp nhận mất trong lệnh này.
3. **Bước 3 — Đặt cắt lỗ trước khi mua.** Đặt ở chỗ ý tưởng của bạn rõ ràng đã sai, ví dụ ngay dưới một [vùng hỗ trợ]({lang}/blog/support-and-resistance/) trên biểu đồ — không phải ở một con số tròn tùy tiện.
4. **Bước 4 — Đo khoảng cách** từ giá vào đến mức cắt lỗ, trên mỗi coin hoặc cổ phiếu.
5. **Bước 5 — Chia:** tiền chịu rủi ro ÷ khoảng cách = số lượng cần mua. Sau đó đặt lệnh **và cắt lỗ cùng lúc**, và tính lại 1% mỗi khi tài khoản tăng hay giảm.

## Ví dụ có số liệu

Bạn có 2.000 USD và muốn mua một đồng coin giá **50 USD**. Cắt lỗ đặt ở **46 USD**, dưới vùng giá đã hai lần bật lên.

| | Số tiền |
|---|---|
| Rủi ro mỗi lệnh (1% của 2.000 USD) | 20 USD |
| Khoảng cách đến cắt lỗ (50 − 46 USD) | 4 USD mỗi coin |
| Khối lượng vị thế (20 ÷ 4 USD) | **5 coin** |
| Số tiền dùng (5 × 50 USD) | 250 USD (12,5% tài khoản) |

Nếu giá giảm về 46 USD, bạn mất 5 × 4 = 20 USD — đúng 1% (cộng một chút phí). Người bỏ **cả 2.000 USD** vào cùng lệnh với cùng mức cắt lỗ sẽ mất 160 USD, tức 8%, chỉ vì một ý tưởng.

Giờ đến chuỗi thua. Ngay cả trader giỏi cũng có thể thua 10 lần liên tiếp:

| Rủi ro mỗi lệnh | Sau 10 lần thua liên tiếp | Mức lãi cần để chỉ quay về như cũ |
|---|---|---|
| 1% | 0,99¹⁰ ≈ còn 90,4% (−9,6%) | khoảng +10,6% |
| 10% | 0,9¹⁰ ≈ còn 34,9% (−65%) | khoảng +187% |

Đó là toàn bộ ý nghĩa của quy tắc: lỗ càng sâu, càng khó gỡ lại.

**Đòn bẩy** (giao dịch bằng tiền vay) không thay đổi phép tính rủi ro: với đòn bẩy 10×, cùng vị thế 5 coin chỉ cần 25 USD tiền của bạn, nhưng nếu cắt lỗ kích hoạt bạn vẫn mất 20 USD. Nguy hiểm là khi dùng đòn bẩy quá cao, sàn có thể đóng (thanh lý) vị thế của bạn **trước** mức cắt lỗ. Xem điều đó xảy ra với trader thật trên [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/).

> **⚠️ Cẩn thận**
> - **Chọn khối lượng theo cảm tính.** «Tôi rất chắc, vào lớn» — đó chính là cách một lệnh xóa sạch nhiều tháng công sức. Khoảng cách cắt lỗ quyết định khối lượng, không phải sự tự tin.
> - **Dời cắt lỗ ra xa** khi giá tiến lại gần. 1% của bạn lặng lẽ thành 3% hay 5%. Quyết định cắt lỗ trước khi mua và để yên.
> - **Tin rằng lệnh dừng luôn khớp đúng giá bạn đặt.** Trang dành cho nhà đầu tư của cơ quan quản lý Mỹ cảnh báo: lệnh dừng sẽ chuyển thành lệnh thị trường. Khi giá rơi nhanh hoặc có khoảng trống giá (gap), bạn có thể bị bán thấp hơn mức dừng khá nhiều. Hãy chừa khoảng an toàn.

## Ý nghĩa nếu bạn mua đều đặn

Nếu bạn chỉ mua một ít mỗi tháng rồi giữ, ví dụ một [quỹ S&P 500]({lang}/spy/) rộng hoặc [Bitcoin]({lang}/btc/), bạn đang đầu tư chứ không trading: không có cắt lỗ, không có công thức khối lượng, và «quản lý rủi ro» của bạn là chỉ mua số tiền có thể để yên nhiều năm. Quy tắc 1% dành cho khoản tiền riêng bạn dùng giao dịch ngắn hạn. Hãy tách riêng hai khoản này.

Tiếp theo trên WhatIfStack: xem các trader lớn mở và mất vị thế ra sao trên [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/), đọc [mục Trading]({lang}/trading/), theo dõi vị thế trong [danh mục]({lang}/me/) và tìm mọi bài học ở [trang Học]({lang}/learn/).

## Nguồn

- [ESMA: biện pháp can thiệp sản phẩm với CFD và quyền chọn nhị phân (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Investor.gov (SEC): Investor bulletin — stop, stop-limit and trailing stop orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [FINRA: Frequent intraday trading — understanding the basics](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Không phải lời khuyên đầu tư.*
