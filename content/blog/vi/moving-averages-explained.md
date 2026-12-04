---
title: "Đường trung bình động (MA 50 và MA 200) giải thích dễ hiểu"
description: Đường trung bình động là giá trung bình N ngày gần nhất vẽ thành đường. Cách thêm MA 50/200 trong 4 bước, golden cross và death cross, ví dụ thật, 3 sai lầm.
date: 2026-12-04T03:50:00Z
category: learn
track: trading
step: 6
assets: btc, spy
stat: 14/4/2025
stat_label: "death cross" của S&P 500 — cuối tháng 6/2025 chỉ số lại lập kỷ lục
---
**Đường trung bình động là gì?** Đó là giá đóng cửa trung bình của N ngày gần nhất (ví dụ 50 hoặc 200), được tính lại mỗi ngày và vẽ thành một đường mượt trên biểu đồ. Nó che bớt những dao động nhỏ hằng ngày để bạn thấy hướng của xu hướng — nhưng vì được tạo từ giá quá khứ nên nó luôn phản ứng chậm.

> **Điểm chính**
> - **MA 50** = trung bình 50 giá đóng cửa ngày gần nhất (xu hướng ngắn). **MA 200** = trung bình 200 ngày (xu hướng dài).
> - Giá **trên** đường MA 200 đang đi lên thường được gọi là xu hướng tăng; giá **dưới** đường MA 200 đang đi xuống là xu hướng giảm.
> - **Golden cross** (MA 50 cắt lên trên MA 200) và **death cross** (cắt xuống dưới) là những tín hiệu nổi tiếng — nhưng đến muộn và thường sai. Chúng không phải lệnh mua hay bán.

## Cách hoạt động trong một phút

Lấy 5 giá đóng cửa gần nhất: 10, 11, 12, 11, 13. Cộng lại (57) rồi chia 5: trung bình 5 ngày là 11,4. Ngày mai, bỏ giá cũ nhất, thêm giá mới nhất và tính lại — đường trung bình "di chuyển". Vẽ mỗi ngày một điểm, bạn có một đường.

Đó là **đường trung bình động đơn giản (SMA)**. Còn có **đường trung bình động hàm mũ (EMA)**, coi trọng những ngày gần đây hơn nên đổi hướng nhanh hơn một chút. Fidelity mô tả cả hai và lưu ý rằng MA 50 bám sát biến động gần đây hơn, còn MA 200 làm mượt xu hướng dài hạn.

## Từng bước: thêm MA 50 và MA 200 vào biểu đồ

1. **Bước 1 — Mở biểu đồ,** ví dụ [Bitcoin]({lang}/btc/) hoặc quỹ S&P 500 [SPY]({lang}/spy/), và chọn khung thời gian **ngày** ("1D").
2. **Bước 2 — Nhấn "Indicators"** ở phía trên biểu đồ TradingView, gõ "Moving Average" và chọn "Moving Average" (đơn giản). Làm hai lần.
3. **Bước 3 — Đặt độ dài.** Nhấn biểu tượng bánh răng cạnh tên mỗi đường: đặt một đường là **50**, đường kia là **200**. Chọn màu khác nhau.
4. **Bước 4 — Đọc ba điều:**
   - Giá đang **trên hay dưới** MA 200?
   - MA 200 đang **hướng lên, đi ngang hay hướng xuống**?
   - Hai đường **nằm thế nào so với nhau**? MA 50 trên MA 200 thường nghĩa là xu hướng gần đây mạnh hơn xu hướng dài.
5. **Bước 5 — Coi các đường là vùng, không phải bức tường.** Giá thường dừng lại gần một đường trung bình lớn (nó có thể đóng vai trò như [hỗ trợ hoặc kháng cự]({lang}/blog/support-and-resistance/)), nhưng cũng hay xuyên thẳng qua.

## Ví dụ thật: S&P 500 năm 2025

Đầu tháng 4/2025 cổ phiếu Mỹ giảm mạnh sau khi thuế quan mới được công bố. Ngày **14/4/2025**, MA 50 của S&P 500 cắt xuống dưới MA 200 — một "death cross". Ai bán theo tín hiệu đó là bán khi phần lớn đợt giảm đã xảy ra: đến cuối tháng 6/2025 chỉ số đã trở lại mức kỷ lục, và MA 50 sắp cắt lên trở lại trên MA 200.

Lịch sử có cả hai mặt. Death cross cũng xuất hiện trước các thị trường giá xuống năm 2000 và 2007–2008, và death cross tháng 3/2022 mất khoảng 11 tháng mới chuyển lại thành golden cross. Một lần cắt cho bạn biết điều gì *đã* xảy ra với xu hướng, không phải điều gì *sẽ* xảy ra.

Giá Bitcoin hiện tại: {{price:btc}}. Thêm hai đường vào biểu đồ của nó và xem hôm nay chúng nằm ở đâu.

Các trader lớn nhất đang làm gì với BTC? Vị thế long và short của cá voi, trực tiếp: [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/).

{{whales:BTC}}

> **⚠️ Cẩn thận**
> - **Giao dịch theo mọi lần cắt.** Trong thị trường đi ngang, giá cắt qua đường trung bình hết lần này đến lần khác, mỗi lần một khoản lỗ nhỏ cộng phí. Đường trung bình hoạt động tốt nhất khi xu hướng rõ ràng; trong thị trường giằng co, chúng cho nhiều tín hiệu sai.
> - **Quên rằng chúng chậm.** Đường 200 ngày phản ứng với những gì xảy ra từ nhiều tháng trước. Khi nó đổi hướng, phần lớn biến động thường đã qua.
> - **Dùng đòn bẩy vì "xu hướng đang lên".** Tiền vay biến một nhịp điều chỉnh bình thường về đường trung bình thành thanh lý. Cơ quan quản lý châu Âu ESMA phát hiện 74–89% tài khoản CFD cá nhân bị lỗ — phần lớn dùng đòn bẩy.

## Ý nghĩa nếu bạn mua đều đặn

Nếu bạn đầu tư một khoản cố định mỗi tháng, bạn hoàn toàn không cần các điểm cắt. MA 200 vẫn có thể là một mốc kiểm tra bình tĩnh: giá cao hơn nhiều nghĩa là bạn đang mua sau một đợt tăng mạnh, giá thấp hơn nghĩa là bạn mua trong giai đoạn yếu — với người mua đều đặn dài hạn, điều đó chỉ có nghĩa là được nhiều đơn vị hơn với cùng số tiền. Cứ theo kế hoạch.

Tiếp theo trên WhatIfStack: khám phá [trang giao dịch]({lang}/trading/), xem vị thế trực tiếp trên [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/), thêm tài sản vào [danh sách theo dõi]({lang}/me/) và tìm mọi bài học ở [trang Học]({lang}/learn/).

## Nguồn

- [Fidelity: How to use moving averages](https://www.fidelity.com/viewpoints/active-investor/moving-averages)
- [Nasdaq / MarketBeat: S&P 500 and Nasdaq-100 flashed death crosses (April 2025)](https://www.nasdaq.com/articles/sp-500-and-nasdaq-100-flashed-death-crosses-should-you-worry)
- [ESMA: product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Không phải lời khuyên đầu tư.*
