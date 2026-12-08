---
title: "Cá voi crypto là ai, và cách theo dõi họ trên Hyperliquid: từng bước"
description: Cá voi là người nắm giữ hoặc trader đủ lớn để làm giá dịch chuyển. Họ là ai, vì sao thấy được lệnh của họ trên Hyperliquid, 4 bước đọc và 3 cái bẫy.
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: $4M
stat_label: số tiền vault HLP của chính Hyperliquid mất ngày 12/3/2025 khi phải tiếp nhận vị thế long ETH khoảng $300 triệu của một cá voi (The Block)
---
**Cá voi là ai?** Trong crypto, «cá voi» là ví hoặc trader lớn đến mức việc họ mua hay bán có thể làm giá dịch chuyển. Trên hầu hết các sàn, bạn không thấy được lệnh cược của họ. Nhưng trên Hyperliquid — sàn chạy trên blockchain công khai của riêng mình — mọi vị thế đang mở đều hiển thị, nên ai cũng có thể xem các trader lớn nhất đang nắm gì. Đó là bối cảnh thú vị, không phải tín hiệu để sao chép, vì cá voi cũng thua lỗ, có khi rất nặng.

> **Điểm chính**
> - «Cá voi» không có một định nghĩa chính thức: các nhà phân tích như Glassnode gọi người nắm khoảng 1.000 BTC trở lên là cá voi; trên màn hình giao dịch, nó chỉ những trader có vị thế hàng triệu đô la.
> - Trên Hyperliquid bạn thấy được coin, chiều (long hay short), quy mô, đòn bẩy và giá thanh lý của từng trader lớn — miễn phí, gần như theo thời gian thực.
> - Lớn không có nghĩa là đúng: tháng 5/2025, một cá voi nổi tiếng trên Hyperliquid lỗ hơn $100 triệu chỉ với một vị thế long Bitcoin dùng đòn bẩy (The Block).

## Cá voi là những ai

Không phải cá voi nào cũng chỉ là người gặp may. Các ví lớn thường thuộc về:

- **Người nắm giữ sớm** — những người mua bitcoin hoặc coin khác từ nhiều năm trước, với giá rất rẻ.
- **Công ty và quỹ** — Glassnode lưu ý rằng nhóm «cá voi» của họ còn gồm các quỹ và doanh nghiệp nắm giữ như Strategy (trước đây là MicroStrategy).
- **Sàn giao dịch và market maker** (công ty được trả tiền để luôn đưa ra giá mua và giá bán) — họ giữ lượng lớn cho khách hàng và để giao dịch.
- **Trader lớn** — cá nhân hoặc công ty đặt cược lớn bằng đòn bẩy trên hợp đồng tương lai; đây là những người bạn thấy trên Hyperliquid.

Vì sao họ quan trọng: một lệnh bán lớn có thể kéo giá xuống cho tất cả mọi người, và một vị thế đòn bẩy lớn bị [thanh lý]({lang}/blog/liquidation-explained/) (bị đóng bắt buộc khi hết ký quỹ) có thể kích hoạt một chuỗi bán hoặc mua bắt buộc.

## Cách theo dõi họ: 4 bước

**Bước 1 — Mở công cụ theo dõi.** Vào [Theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/) của chúng tôi. Không cần đăng ký: dữ liệu lấy từ API công khai miễn phí của Hyperliquid và cập nhật vài phút một lần.

**Bước 2 — Đọc cán cân long/short.** Ở trên cùng bạn thấy bao nhiêu phần tiền của các cá voi được theo dõi cược giá tăng ([long]({lang}/blog/long-and-short-explained/)) so với cược giá giảm (short) cho từng coin. Luôn xem số vị thế cạnh số đô la: «$400 triệu long · 3» là ba trader, không phải cả đám đông.

**Bước 3 — Đọc một vị thế lớn.** Trong «Vị thế mở lớn nhất», xem bốn cột: quy mô (gồm cả tiền vay), [đòn bẩy]({lang}/blog/leverage-explained/), giá thanh lý và «Cách thanh lý» (giá phải đi ngược bao xa trước khi vị thế bị đóng bắt buộc). Một vị thế 40x cách thanh lý 2% đang đứng ngay mép vực.

**Bước 4 — Đọc «Động thái cá voi», rồi dừng lại.** Mục này hiển thị vị thế lớn mới mở, lệnh đóng lớn và các vụ thanh lý ước tính. Ghi nhận, rồi quay lại biểu đồ giá của coin — ví dụ [Bitcoin]({lang}/btc/) — nơi cùng ô cá voi đó nằm cạnh biểu đồ. Đừng mở lệnh chỉ vì một cá voi đã làm vậy.

Đây là ô trực tiếp cho Bitcoin:

{{whales:BTC}}

Các trader lớn nhất đang làm gì? Vị thế long và short của cá voi trên BTC, trực tiếp: [Theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/). Để hiểu chi tiết từng cột, hãy đọc [hướng dẫn công cụ theo dõi cá voi]({lang}/blog/hyperliquid-whale-tracker-explained/).

## Ví dụ có số liệu: hai cá voi đã thua

**Ngày 12/3/2025.** Một trader nạp khoảng $15 triệu và xây vị thế long Ether lớn dần tới khoảng 160.000 ETH — chừng $307 triệu. Khi giá đi ngược, vị thế quá lớn để thị trường hấp thụ, nên vault cộng đồng của Hyperliquid (HLP) phải tiếp nhận và lỗ khoảng $4 triệu, trong khi trader rút ra khoảng $1,8 triệu tiền lãi (The Block). Sau đó Hyperliquid giảm đòn bẩy tối đa xuống 40x cho BTC và 25x cho ETH.

**Ngày 30/5/2025.** Trader James Wynn đã xây vị thế long Bitcoin khoảng $1,25 tỷ với đòn bẩy 40x. Giá giảm kích hoạt các lần thanh lý một phần, và cuối cùng ông lỗ hơn $100 triệu (The Block).

Bài học cho người mới: cá voi dùng tiền, đòn bẩy và mức rủi ro mà bạn không thể thấy hết. Đi theo họ nghĩa là gánh rủi ro của họ mà không có thông tin hay kế hoạch thoát lệnh của họ.

> **⚠️ Cẩn thận**
> - **Sao chép lệnh của cá voi.** Một vị thế short của cá voi trên Hyperliquid có thể là để phòng hộ (bảo vệ) cho số coin họ giữ ở nơi khác. Bạn chỉ thấy một phía sổ sách của họ, chậm vài phút.
> - **Kênh và bot «tín hiệu cá voi».** Các nhóm trả phí hứa «đi theo dòng tiền thông minh» với lợi nhuận chắc chắn là kiểu lừa đảo phổ biến. Dữ liệu cá voi thật là miễn phí và công khai.
> - **Dùng đòn bẩy lớn vì cá voi cũng dùng.** Phần lớn trader nhỏ lẻ dùng đòn bẩy bị mất tiền: trong dữ liệu ESMA xem xét năm 2018, 74–89% tài khoản CFD cá nhân thua lỗ. Hãy bắt đầu không dùng đòn bẩy, hoặc đừng dùng nó.

## Ý nghĩa nếu bạn mua đều đặn

Nếu mỗi tháng bạn mua một ít, cá voi là thứ để quan sát, không phải để đi theo. Lệnh cược của họ đổi theo từng giờ; mua đều hiệu quả chính vì nó bỏ qua từng giờ ấy. Ai bỏ $10 mỗi ngày vào Bitcoin trong 5 năm đã đầu tư {{dcainv:5}} và hôm nay có {{dca:btc:5}} ({{dcaroi:btc:5}}) — hoàn toàn không dùng đòn bẩy, dù bitcoin từng giảm hơn 70% từ đỉnh và có thể lặp lại.

Tiếp theo trên WhatIfStack: mở [trang Giao dịch]({lang}/trading/) để xem cá voi, cá mập và cá heo cạnh nhau, theo dõi [Theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/), xem [Ethereum]({lang}/eth/) và [HYPE]({lang}/hype/) và xem mọi bài học ở [trang Học]({lang}/learn/).

## Nguồn

- [Glassnode: The ultimate guide to Bitcoin whales (tháng 9/2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block: HYPE drops amid $4 million HLP vault loss after whale liquidation (12/3/2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block: James Wynn hit with over $100 million loss (30/5/2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Hyperliquid Docs: info endpoint (perpetuals)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (tháng 3/2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Không phải lời khuyên đầu tư.*
