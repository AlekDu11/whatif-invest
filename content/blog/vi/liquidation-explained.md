---
title: "Thanh lý: xảy ra thế nào và cách tính giá thanh lý của bạn"
description: Thanh lý là khi sàn đóng lệnh đòn bẩy của bạn vì ký quỹ gần cạn. Công thức, ví dụ có số liệu và 3 sai lầm đắt giá nhất.
date: 2026-12-07T14:20:00Z
category: learn
track: trading
step: 13
assets: btc, eth, hype
stat: 19 tỷ USD
stat_label: vị thế crypto dùng đòn bẩy bị đóng cưỡng bức trong ngày 10–11/10/2025, từ hơn 1,6 triệu tài khoản — vụ thanh lý lớn nhất từng ghi nhận (dữ liệu CoinGlass qua CoinGecko)
---
**Thanh lý là gì?** Khi bạn giao dịch với [đòn bẩy]({lang}/blog/leverage-explained/), sàn cho bạn vay phần lớn vị thế. Nếu giá đi ngược bạn và tiền của chính bạn (**ký quỹ**, margin) giảm xuống mức tối thiểu nhỏ, sàn sẽ đóng vị thế của bạn một cách cưỡng bức. Việc đóng cưỡng bức đó là **thanh lý** — và số tiền bạn bỏ vào lệnh đó thường mất sạch.

> **Điểm chính**
> - Giá thanh lý được xác định ngay lúc bạn mở lệnh — hãy kiểm tra trước khi bấm "Buy" hoặc "Sell".
> - Đòn bẩy càng cao, giá thanh lý càng gần: ở 10x, giá giảm khoảng 9% là có thể xóa sạch một lệnh long.
> - [Cắt lỗ (stop-loss)]({lang}/blog/stop-loss-and-take-profit/) đóng lệnh sớm hơn theo ý bạn; thanh lý đóng lệnh vào lúc tệ nhất.

## Thanh lý hoạt động thế nào

Hai thuật ngữ cần biết:

- **Ký quỹ ban đầu** (initial margin) — số tiền bạn bỏ ra để mở lệnh. Ở 10x, $1,000 mở được vị thế $10,000.
- **Ký quỹ duy trì** (maintenance margin) — mức tối thiểu nhỏ mà sàn yêu cầu bạn giữ khi lệnh còn mở. Trên Hyperliquid, mức này bằng một nửa ký quỹ ban đầu ở đòn bẩy tối đa của coin: 1,25% với coin có đòn bẩy tối đa 40x. Trên Binance, đó là một tỷ lệ tăng dần theo quy mô vị thế.

Khi khoản lỗ ăn mòn ký quỹ xuống mức duy trì, sàn sẽ ra tay. Sàn dùng **giá đánh dấu** (mark price — giá hợp lý tính từ nhiều sàn), không phải giá khớp gần nhất, nên một giao dịch bất thường không nên làm bạn bị thanh lý. Binance thu phí thanh lý trên số tiền bị thanh lý; Hyperliquid cho biết không thu phí này.

## Công thức (ký quỹ isolated)

Với vị thế **isolated** (chỉ ký quỹ của lệnh này bị rủi ro), giá thanh lý xấp xỉ:

- **Long:** Giá vào lệnh × (1 − 1/đòn bẩy) ÷ (1 − tỷ lệ ký quỹ duy trì)
- **Short:** Giá vào lệnh × (1 + 1/đòn bẩy) ÷ (1 + tỷ lệ ký quỹ duy trì)

Phí và [các khoản funding]({lang}/blog/funding-rate-explained/) dần dần kéo nó lại gần giá hiện tại. Với ký quỹ **cross**, sàn dùng toàn bộ số dư tài khoản làm dự phòng — giá thanh lý xa hơn, nhưng bạn có thể mất toàn bộ tiền trong tài khoản, không chỉ ký quỹ của một lệnh.

## Từng bước: tìm và bảo vệ giá thanh lý của bạn

1. **Bước 1 — Chọn ký quỹ isolated** trong cửa sổ đặt lệnh (nút gạt "Cross / Isolated" gần chỗ chỉnh đòn bẩy). Là người mới, bạn muốn rủi ro của mỗi lệnh có giới hạn.
2. **Bước 2 — Đặt đòn bẩy thấp.** Bắt đầu với 2–3x, đừng kéo thanh trượt lên mức tối đa.
3. **Bước 3 — Đọc "Est. liquidation price"** (giá thanh lý ước tính) trong cửa sổ đặt lệnh trước khi xác nhận. Sàn lớn nào cũng hiển thị.
4. **Bước 4 — So với biên độ dao động bình thường.** Nếu coin thường biến động 5% mỗi ngày mà giá thanh lý của bạn chỉ cách 4%, lệnh có thể "chết" trong một ngày rất bình thường.
5. **Bước 5 — Đặt cắt lỗ cách xa trước nó.** Lệnh cắt lỗ phải kích hoạt từ lâu trước khi bị thanh lý. Tính quy mô lệnh theo [quy tắc 1%]({lang}/blog/position-size-and-the-1-percent-rule/).
6. **Bước 6 — Theo dõi tỷ lệ ký quỹ (margin ratio)** sau khi mở lệnh. Binance khuyên giữ dưới 80%; tới 100% là bắt đầu thanh lý. Nạp thêm ký quỹ đẩy giá thanh lý ra xa; nhồi thêm vào lệnh đang lỗ thường kéo nó lại gần.

## Ví dụ có số liệu

Số tròn để tính. Bạn mở **long** BTC ở **$100,000**, isolated, ký quỹ duy trì **1.25%**:

| Đòn bẩy | Ký quỹ của bạn cho vị thế $10,000 | Giá thanh lý | Mức giảm khiến bạn bị thanh lý |
|---|---|---|---|
| 2x | $5,000 | $50,633 | −49.4% |
| 5x | $2,000 | $81,013 | −19.0% |
| 10x | $1,000 | $91,139 | −8.9% |
| 20x | $500 | $96,203 | −3.8% |
| 40x | $250 | $98,734 | −1.3% |

Giờ là lịch sử thật: ngày **10/10/2025**, Bitcoin rơi từ đỉnh $122,574 xuống $104,782 vào hôm sau — khoảng 14,5%. Trong hai ngày đó, hơn **19 tỷ USD** vị thế đòn bẩy bị thanh lý trên toàn thị trường, từ hơn 1,6 triệu tài khoản (dữ liệu CoinGlass do CoinGecko đưa tin). Ai long từ 10x trở lên gần đỉnh đều bị quét sạch, dù bản thân Bitcoin vẫn trên $100,000.

Bitcoin lúc này: {{price:btc}}. Giá thanh lý của các trader lớn nằm ở đâu? Vị thế long và short của cá voi trên BTC, trực tiếp: [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Cẩn thận**
> - **Dùng ký quỹ cross mà không hiểu nó.** Một lệnh tệ có thể rút cạn toàn bộ số dư tài khoản, không chỉ ký quỹ của lệnh đó.
> - **"Nạp thêm ký quỹ để cứu lệnh."** Bơm tiền vào lệnh lỗ hết lần này đến lần khác biến lỗ nhỏ thành lỗ lớn. Hãy quyết định điểm thoát trước khi vào lệnh.
> - **Đòn bẩy cao khi thị trường chạy nhanh.** Thanh lý dây chuyền (bán cưỡng bức kéo theo thêm bán cưỡng bức) làm giá chạy trong vài phút — nhanh hơn bạn kịp phản ứng.

Phần lớn nhà giao dịch nhỏ lẻ thua lỗ với sản phẩm đòn bẩy: khi cơ quan quản lý châu Âu ESMA hạn chế CFD năm 2018, họ thấy 74–89% tài khoản CFD cá nhân bị lỗ. Thanh lý là cách mà rất nhiều khoản lỗ đó xảy ra.

## Ý nghĩa nếu bạn mua đều đặn

Nếu bạn mua coin hay ETF từng chút một mà không dùng đòn bẩy, **không có giá thanh lý nào cả**. Giảm 30% thì đau, nhưng không ai có thể bán cưỡng bức tài sản của bạn — bạn có thể chờ hồi phục hoặc tiếp tục mua. Đó là khác biệt thực tế lớn nhất giữa đầu tư và giao dịch đòn bẩy.

Tiếp theo trên WhatIfStack: xem cá voi nào sắp bị thanh lý trên [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/), đọc [mục Trading]({lang}/trading/), xem [Bitcoin]({lang}/btc/) và [Ethereum]({lang}/eth/), so sánh các [sàn giao dịch]({lang}/exchanges/) và tìm mọi bài học ở [trang Học]({lang}/learn/).

## Nguồn

- [Tài liệu Hyperliquid: Thanh lý](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [Binance: Quy trình thanh lý hợp đồng tương lai](https://www.binance.com/en-AE/support/faq/360033525271)
- [CoinGecko: Giải thích cú sập crypto ngày 10/10](https://www.coingecko.com/learn/october-10-crypto-crash-explained)
- [ESMA: Biện pháp can thiệp sản phẩm với CFD và quyền chọn nhị phân (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Không phải lời khuyên đầu tư.*
