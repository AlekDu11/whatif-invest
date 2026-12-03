---
title: "Cách đọc biểu đồ nến: một cây nến trước, rồi cả biểu đồ"
description: Một cây nến cho 4 mức giá: mở cửa, cao nhất, thấp nhất, đóng cửa. Cách đọc thân nến và bóng nến, chọn khung thời gian và 3 lỗi của người mới.
date: 2026-12-03T15:25:00Z
category: learn
track: trading
step: 4
assets: btc, spy
stat: 4
stat_label: mức giá trong mỗi cây nến — mở cửa, cao nhất, thấp nhất và đóng cửa
---
**Đọc biểu đồ nến thế nào?** Mỗi "cây nến" cho thấy giá đã làm gì trong một khoảng thời gian — ví dụ một ngày: bắt đầu ở đâu (giá mở cửa), điểm cao nhất và thấp nhất, và kết thúc ở đâu (giá đóng cửa). Nến xanh nghĩa là đóng cửa cao hơn mở cửa, nến đỏ là thấp hơn. Xếp nhiều nến cạnh nhau, bạn thấy câu chuyện của thị trường chỉ trong một cái nhìn.

> **Điểm chính**
> - Một nến = 4 mức giá: mở cửa, cao nhất, thấp nhất, đóng cửa. **Thân nến** dày từ mở cửa đến đóng cửa, **bóng nến** (râu) mảnh kéo tới mức cao nhất và thấp nhất.
> - **Khung thời gian** quyết định một nến nghĩa là gì: ở "1D" là một ngày, ở "1h" là một giờ. Cùng một thị trường có thể trông yên ả ở khung này và dữ dội ở khung khác.
> - Nến mô tả quá khứ, không dự đoán tương lai. Các mô hình có tên kêu không bảo đảm điều gì — phần lớn trader nhỏ lẻ giao dịch trên khung ngắn đều thua lỗ.

## Nến từ đâu mà có

Biểu đồ nến ra đời ở Nhật Bản thế kỷ 18: thương nhân buôn gạo Munehisa Homma nghiên cứu cách tâm lý người buôn làm giá gạo lên xuống. Nhà phân tích người Mỹ Steve Nison đưa phương pháp này sang phương Tây qua cuốn sách năm 1991 *Japanese Candlestick Charting Techniques*. Ngày nay hầu hết sàn giao dịch, công ty chứng khoán và trang biểu đồ — kể cả [biểu đồ TradingView trên WhatIfStack]({lang}/btc/) — đều hiển thị nến mặc định.

## Một cây nến, từng phần

- **Thân nến (phần dày):** từ giá mở cửa đến giá đóng cửa.
- **Thân xanh (hoặc trắng/rỗng):** đóng cửa **cao hơn** mở cửa — giá tăng trong khoảng đó.
- **Thân đỏ (hoặc đen/đặc):** đóng cửa **thấp hơn** mở cửa — giá giảm.
- **Bóng trên (râu nến):** đường mảnh lên tới giá **cao nhất**.
- **Bóng dưới:** đường mảnh xuống tới giá **thấp nhất**.

Màu sắc là cài đặt, không phải luật. Ở Trung Quốc và Hàn Quốc, nhiều ứng dụng hiển thị tăng bằng màu đỏ và giảm bằng xanh lá hoặc xanh dương. Luôn xem chú thích.

## Ví dụ (số minh họa)

Hãy tưởng tượng một nến ngày của bitcoin:

- Mở cửa: 90.000 USD — giá đầu ngày.
- Cao nhất: 93.000 USD — đỉnh của bóng trên.
- Thấp nhất: 88.500 USD — đáy của bóng dưới.
- Đóng cửa: 92.000 USD — giá cuối ngày.

Giá đóng cửa (92.000 USD) cao hơn mở cửa (90.000 USD), nên nến **xanh**. Thân nến dài 2.000 USD (+2,2%). Trong ngày giá từng xuống thấp hơn giá mở cửa 1.500 USD, sau đó chạm 93.000 USD nhưng không giữ được ở đỉnh: đóng cửa thấp hơn 1.000 USD. Toàn bộ biên độ từ thấp nhất đến cao nhất là 4.500 USD — khoảng 5% trong một ngày. Biên độ đó là thước đo nhanh thị trường biến động (volatile) mạnh đến mức nào.

Giá bitcoin thực tế lúc này: {{price:btc}}.

## Từng bước: đọc biểu đồ thật trong 2 phút

1. **Bước 1 — Mở trang một tài sản,** ví dụ [Bitcoin]({lang}/btc/) hoặc quỹ S&P 500 [SPY]({lang}/spy/), rồi cuộn tới biểu đồ.
2. **Bước 2 — Chuyển sang nến** nếu bạn thấy đường kẻ: trên biểu đồ TradingView, bấm nút loại biểu đồ (biểu tượng cây nến nhỏ) và chọn "Nến".
3. **Bước 3 — Chọn khung thời gian.** Bắt đầu với "1D" (một nến = một ngày). "1W" (tuần) cho bức tranh lớn; "1h" hay "15m" cho thấy nhiễu thay đổi từng phút.
4. **Bước 4 — Rê chuột lên một cây nến.** Phía trên hiện O, H, L, C (mở cửa, cao nhất, thấp nhất, đóng cửa). Đối chiếu với hình dạng: thân = từ O đến C, bóng = H và L.
5. **Bước 5 — Đọc cả chuỗi, không phải một nến.** Mấy tuần gần đây nến xanh hay đỏ nhiều hơn? Thân nến dài ra (biến động mạnh) hay ngắn lại (thị trường dịu đi)? Bóng dài nghĩa là giá đi xa rồi quay lại — người mua hoặc người bán đã đẩy nó về.
6. **Bước 6 — Nhìn các cột khối lượng** dưới biểu đồ: nến lớn với khối lượng lớn nghĩa là nhiều người giao dịch; với khối lượng rất nhỏ thì ít ý nghĩa hơn.

> **⚠️ Cẩn thận**
> - **Coi mô hình là tín hiệu.** "Búa", "doji" hay "nhấn chìm" mô tả hình dạng, không phải lời hứa. Một nghiên cứu năm 2006 trên *Journal of Banking & Finance* đã kiểm tra mô hình nến trên các cổ phiếu lớn của Mỹ (1992–2002) và không thấy chúng tạo thêm giá trị cho nhà đầu tư.
> - **Giao dịch trên biểu đồ 1 phút.** Khung ngắn chủ yếu là nhiễu, và mỗi lệnh đều tốn phí và chênh lệch giá (xem bài [sổ lệnh và spread]({lang}/blog/order-book-and-spread/)). Cơ quan quản lý châu Âu ESMA phát hiện 74–89% tài khoản nhỏ lẻ thua lỗ khi giao dịch CFD.
> - **Quên khung thời gian.** Một "cây nến đỏ khổng lồ" trên khung 5 phút có thể chỉ là nhịp điều chỉnh nhỏ trên khung ngày. Trước khi phản ứng, hãy kiểm tra bạn đang xem khung nào.

## Ý nghĩa nếu bạn mua đều đặn

Nếu bạn mua một ít mỗi tháng, không cần đọc từng cây nến. Biểu đồ tuần hoặc tháng là đủ để thấy giá đang ở đâu so với năm qua — và một cây nến đỏ chỉ có nghĩa lần mua định kỳ tới của bạn được nhiều hơn một chút với cùng số tiền. Nến là kỹ năng đọc, không phải lý do để giao dịch nhiều hơn.

Tiếp theo trên WhatIfStack: xem các trader crypto lớn nhất đang làm gì ở [mục giao dịch]({lang}/trading/) và [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/) trực tiếp, thêm tài sản vào [danh sách theo dõi]({lang}/me/), và tìm mọi bài học ở [Học]({lang}/learn/).

## Nguồn

- [CME Group Education: các loại biểu đồ — nến, đường, thanh](https://www.cmegroup.com/education/courses/technical-analysis/chart-types-candlestick-line-bar.html)
- [Britannica Money: biểu đồ và mô hình nến](https://britannica.com/money/candlestick-pattern-charts)
- [Marshall, Young & Rose (2006): Candlestick technical trading strategies — can they create value for investors? Journal of Banking & Finance 30(8)](https://ideas.repec.org/a/eee/jbfina/v30y2006i8p2303-2323.html)
- [ESMA: biện pháp can thiệp với CFD và quyền chọn nhị phân (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Không phải lời khuyên đầu tư.*
