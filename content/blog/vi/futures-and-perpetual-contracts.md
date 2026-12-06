---
title: "Hợp đồng tương lai và hợp đồng vĩnh cửu giải thích đơn giản"
description: Hợp đồng tương lai là hợp đồng về giá, không phải đồng coin. Hợp đồng vĩnh cửu không đáo hạn và có funding rate. Cách hoạt động, ví dụ và 3 sai lầm lớn.
date: 2026-12-06T13:55:00Z
category: learn
track: trading
step: 11
assets: btc, eth, hype
stat: 6.400 tỷ USD
stat_label: khối lượng hợp đồng vĩnh cửu tiền mã hóa trong tháng 5/2025, tăng từ 35 tỷ USD vào tháng 1/2018 (CoinDesk Data qua FIA)
---
**Hợp đồng tương lai và hợp đồng vĩnh cửu là gì?** **Hợp đồng tương lai** (futures) là thỏa thuận mua hoặc bán một thứ gì đó ở mức giá định sẵn vào một ngày định sẵn trong tương lai. Bạn giao dịch **hợp đồng**, không phải bản thân tài sản. **Hợp đồng vĩnh cửu** (perpetual, "perp") là kiểu hợp đồng tương lai của giới crypto **không có ngày kết thúc**: bạn giữ bao lâu tùy thích, và một khoản thanh toán nhỏ định kỳ gọi là **funding rate** (phí tài trợ) giữ giá của nó sát với giá thực (giá spot).

> **Điểm chính**
> - Với hợp đồng tương lai và perp, bạn không bao giờ sở hữu đồng coin hay thùng dầu — bạn chỉ lãi hoặc lỗ theo biến động giá.
> - Cả hai gần như luôn được giao dịch với [đòn bẩy]({lang}/blog/leverage-explained/), nên một biến động nhỏ có thể xóa sạch tiền của bạn (thanh lý).
> - Perp thu hoặc trả funding mỗi vài giờ; ở phía đông người, chi phí này cộng dồn rất nhanh.

## Hợp đồng tương lai trong một phút

Hợp đồng tương lai được tạo ra cho nông dân và nhà máy. Mùa xuân, một nông dân đồng ý bán lúa mì vào tháng 9 với giá hôm nay; một tiệm bánh đồng ý mua. Cả hai loại bỏ được sự bất định. Ngày nay các trader còn dùng hợp đồng tương lai để đặt cược vào giá dầu, vàng, chỉ số chứng khoán và Bitcoin.

- Hợp đồng tương lai có **ngày đáo hạn** (ví dụ cuối tháng hoặc cuối quý). Vào ngày đó hợp đồng được tất toán, thường bằng tiền mặt.
- Muốn giữ vị thế sau đáo hạn, bạn phải **"roll" (chuyển hợp đồng)**: đóng hợp đồng cũ và mở hợp đồng kế tiếp — mỗi lần đều mất phí.
- Bạn chỉ nộp **ký quỹ** (margin — khoản đặt cọc an toàn), không phải toàn bộ giá trị. Đòn bẩy đến từ đó.

## Hợp đồng vĩnh cửu trong một phút

Hợp đồng vĩnh cửu được sàn crypto BitMEX ra mắt lần đầu năm 2016. Cơ quan quản lý phái sinh Mỹ, CFTC, gọi đây là hình thức giao dịch phái sinh crypto chiếm ưu thế trên toàn thế giới.

- **Không đáo hạn.** Bạn giữ cho đến khi tự đóng — hoặc cho đến khi bị thanh lý.
- **Funding rate.** Mỗi vài giờ, trader ở một phía trả tiền cho trader ở phía kia. Nếu perp giao dịch **cao hơn** giá spot (quá nhiều người mua, "long"), bên long trả cho bên short. Nếu **thấp hơn**, bên short trả cho bên long. Cơ chế này kéo giá về gần giá spot.
- **Bao lâu một lần.** Các sàn offshore thường tính funding mỗi 8 giờ; Hyperliquid tính mỗi giờ. Funding được tính trên **toàn bộ vị thế**, không chỉ trên tiền ký quỹ của bạn.
- **24/7.** Perp giao dịch suốt ngày đêm, kể cả cuối tuần, khi thanh khoản có thể mỏng.

## Từng bước: đọc màn hình perp trước khi bấm bất cứ nút nào

1. **Bước 1 — Tìm tên hợp đồng.** Ví dụ "BTC-USDT Perpetual" hoặc "BTC-PERP". "Perpetual" nghĩa là không đáo hạn; có ngày (ví dụ "BTC 0327") nghĩa là hợp đồng tương lai có kỳ hạn.
2. **Bước 2 — So sánh hai mức giá.** "Mark price" (giá đánh dấu, dùng để tính thanh lý) và "Index" hoặc "Spot". Chênh lệch lớn nghĩa là thị trường đang nghiêng hẳn về một phía.
3. **Bước 3 — Đọc dòng funding.** Ví dụ "Funding 0,01% / 8h, next in 02:14". Dương = bên long trả. Nhân với quy mô vị thế để biết chi phí của bạn.
4. **Bước 4 — Đặt đòn bẩy và chế độ ký quỹ.** Hạ đòn bẩy xuống 1x–2x và chọn "isolated" (riêng lẻ), để chỉ tiền của lệnh này gặp rủi ro.
5. **Bước 5 — Kiểm tra giá thanh lý** hiển thị trong ô đặt lệnh và điểm thoát của bạn (xem [cắt lỗ và chốt lời]({lang}/blog/stop-loss-and-take-profit/)). Tính khối lượng lệnh theo [quy tắc 1%]({lang}/blog/position-size-and-the-1-percent-rule/).

## Ví dụ có số liệu

Bạn mở vị thế **long** BTC vĩnh cửu trị giá **5.000 USD** với **1.000 USD** ký quỹ (5x). Funding là **+0,01% mỗi 8 giờ** (số tròn cho dễ tính).

| | Số tiền |
|---|---|
| Funding mỗi lần trả: 5.000 USD × 0,01% | 0,50 USD |
| Mỗi ngày (3 lần trả) | 1,50 USD |
| Mỗi 30 ngày | khoảng 45 USD = **4,5% số ký quỹ 1.000 USD của bạn** |
| Phí giao dịch, 0,05% khi mở + 0,05% khi đóng | 5 USD |
| Bitcoin −10% | −500 USD = **−50% số ký quỹ** |
| Bitcoin khoảng −20% | mất hết ký quỹ — **bị thanh lý** |

Hãy để ý: kể cả khi giá đứng yên cả tháng, bạn vẫn mất khoảng 5% chỉ vì funding và phí. Khi thị trường quá hưng phấn, funding có thể cao gấp vài lần.

Bitcoin lúc này: {{price:btc}}, {{fromath:btc}} so với kỷ lục. Các trader lớn nhất đang làm gì trên perp? Vị thế long và short của cá voi trên BTC, trực tiếp: [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Cẩn thận**
> - **Quên funding.** Giữ perp nhiều tuần có thể tốn hơn cả phí giao dịch. Đó là tiền thuê bạn trả mỗi vài giờ.
> - **Đòn bẩy mặc định cao.** Nhiều ứng dụng mở màn hình hợp đồng tương lai ở 10x–20x. Hãy hạ xuống trước lệnh đầu tiên.
> - **"Perp cũng như mua coin thôi".** Không phải: bạn không sở hữu gì, có thể bị thanh lý chỉ vì một cú giật ngắn, và không thể rút coin về [ví của riêng bạn]({lang}/blog/how-to-withdraw-crypto-to-your-own-wallet/).

## Ý nghĩa nếu bạn mua đều đặn

Nếu mỗi tháng bạn mua một ít rồi giữ — ví dụ [Bitcoin]({lang}/btc/) trên thị trường spot — bạn không cần hợp đồng tương lai hay perp. Mua spot không có funding, không đáo hạn và không bị thanh lý. Các cơ quan quản lý nhiều lần cảnh báo rằng phần lớn trader nhỏ lẻ dùng sản phẩm có đòn bẩy đều thua lỗ; nếu muốn học, hãy dùng một khoản nhỏ riêng biệt và 1x.

Tiếp theo trên WhatIfStack: xem các trader lớn mở và đóng vị thế perp ra sao trên [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/), đọc [mục Trading]({lang}/trading/), so sánh các [sàn giao dịch]({lang}/exchanges/), theo dõi tiền của bạn trong [danh mục]({lang}/me/) và tìm mọi bài học ở [trang Học]({lang}/learn/).

## Nguồn

- [CFTC: hợp đồng vĩnh cửu tài sản crypto — tài liệu một trang (Office of Customer Education and Outreach)](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [FIA MarketVoice: giải thích hợp đồng tương lai vĩnh cửu (24/9/2025)](https://www.fia.org/marketvoice/articles/explainer-perpetual-futures-contracts)
- [Tài liệu Hyperliquid: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [ESMA: biện pháp can thiệp sản phẩm với CFD và quyền chọn nhị phân (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Không phải lời khuyên đầu tư.*
