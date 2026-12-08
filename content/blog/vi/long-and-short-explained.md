---
title: "Long và short: đặt cược giá giảm hoạt động thế nào và rủi ro thêm"
description: Long là lãi khi giá tăng; short là lãi khi giá giảm — nhưng khoản lỗ không có giới hạn. Cách short hoạt động, ví dụ có số liệu và 3 cái bẫy.
date: 2026-12-08T14:20:00Z
category: learn
track: trading
step: 14
assets: btc, eth, gme
stat: 53%
stat_label: mức lỗ của quỹ phòng hộ Melvin Capital trong tháng 1/2021, do vị thế short GameStop giữa đợt short squeeze của nhà đầu tư nhỏ lẻ (Bloomberg)
---
**«Long» và «short» là gì?** **Long** là cách thông thường: bạn mua và có lãi nếu giá tăng. **Short** thì ngược lại: bạn vay và bán trước, hy vọng sau này mua lại rẻ hơn — có lãi nếu giá giảm. Nghe có vẻ cân xứng nhưng không phải: long lỗ tối đa bằng số tiền bạn bỏ vào, còn short có thể lỗ nhiều hơn thế, vì giá có thể cứ tăng mãi.

> **Điểm chính**
> - Long = lãi nếu giá tăng, lỗ tối đa = tiền của bạn. Short = lãi nếu giá giảm, khoản lỗ không có trần.
> - Short tốn thêm phí mỗi ngày giữ lệnh: lãi vay hoặc phí mượn với cổ phiếu, [funding]({lang}/blog/funding-rate-explained/) với hợp đồng vĩnh cửu crypto.
> - «Short squeeze» — người mua ồ ạt vào trong khi bên short buộc phải mua lại — có thể đẩy giá lên rất nhanh, như GameStop hồi tháng 1/2021.

## Short hoạt động thế nào, từng bước

**Với cổ phiếu** (qua tài khoản ký quỹ của công ty môi giới):

1. **Bước 1 — Vay.** Công ty môi giới cho bạn mượn cổ phiếu họ có hoặc mượn từ khách hàng khác.
2. **Bước 2 — Bán.** Bạn bán số cổ phiếu mượn theo giá hôm nay. Tiền nằm lại trong tài khoản làm tài sản đảm bảo.
3. **Bước 3 — Chờ và trả phí.** Khi lệnh short còn mở, bạn trả lãi khoản vay, và nếu công ty chia cổ tức, bạn phải trả khoản đó cho bên cho mượn (SEC).
4. **Bước 4 — Mua lại.** Sau đó bạn mua đúng số cổ phiếu đó và trả lại. Giá thấp hơn lúc bán → lãi. Cao hơn → lỗ.

**Với crypto** thường bạn không tự đi vay. Bạn mở short trên [hợp đồng vĩnh cửu]({lang}/blog/futures-and-perpetual-contracts/): trên màn hình giao dịch chọn hợp đồng (ví dụ BTC-USDT perpetual), đặt [đòn bẩy]({lang}/blog/leverage-explained/), nhập khối lượng và bấm **Sell / Short** thay vì **Buy / Long**. Kiểm tra hai điều trước khi bấm: **giá thanh lý** hiện trong cửa sổ đặt lệnh (xem [thanh lý]({lang}/blog/liquidation-explained/)) và funding rate hiện tại.

## Ví dụ có số liệu

Số tròn, chỉ để tính toán.

**Short cổ phiếu.** Bạn short 10 cổ phiếu giá **$60** ($600).
- Giá giảm còn $40 → bạn mua lại hết $400 → lãi **$200** (trước lãi vay và phí). Đây chính là ví dụ của SEC.
- Giá tăng lên $120 → mua lại hết $1.200 → lỗ **$600** — bằng cả vị thế. Ở $180 lỗ $1.200, gấp đôi số tiền bạn bán được. Không có trần.

**Short crypto với đòn bẩy 5x.** Bạn đặt $1.000 ký quỹ cho lệnh short BTC trị giá $5.000.
- BTC giảm 10% → khoảng **+$500** (+50% tiền ký quỹ).
- BTC tăng 10% → khoảng **−$500** (−50%).
- BTC tăng khoảng 18–20% → ký quỹ gần hết và sàn **thanh lý** lệnh short. Những cú tăng lớn như vậy có thể xảy ra với crypto trong một ngày.

So sánh: một lệnh long thường không đòn bẩy $1.000 lỗ tối đa $1.000, và chỉ khi giá về 0.

## Short squeeze: khi lệnh short dồn ứ

Khi nhiều trader cùng short, bất kỳ đợt tăng nào cũng buộc một số người mua lại để cắt lỗ. Lệnh mua đó đẩy giá cao hơn, buộc thêm nhiều người short phải mua — một vòng lặp. Tháng 1/2021, cổ phiếu GameStop bị các quỹ phòng hộ short rất nhiều đã tăng từ dưới $20 đầu tháng lên đỉnh trong phiên khoảng $483 ngày 28/1 khi nhà đầu tư nhỏ lẻ đổ vào. Melvin Capital, một trong những quỹ short nổi tiếng nhất, lỗ khoảng 53% trong tháng đó.

Crypto cũng có mô hình tương tự: khi phần lớn trader dùng đòn bẩy đang short, một cú tăng nhanh có thể gây ra làn sóng thanh lý short. Bạn có thể xem các trader lớn nhất đang nghiêng về long hay short ngay lúc này:

{{whales:BTC}}

Các trader lớn nhất đang làm gì? Vị thế long và short của cá voi trên BTC, trực tiếp: [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/).

> **⚠️ Cẩn thận**
> - **Short vì thấy «quá cao».** Mức giá trông điên rồ có thể còn điên hơn. Đúng nhưng quá sớm vẫn có nghĩa là bị thanh lý.
> - **Quên chi phí giữ lệnh.** Lãi vay, phí mượn hay funding phải trả mỗi ngày; lệnh short mà giá đi ngang hàng tháng trời sẽ lỗ dần.
> - **Short không có stop-loss.** Vì lỗ không có trần, short không có [stop-loss]({lang}/blog/stop-loss-and-take-profit/) là cách nhanh nhất để mất tài khoản. Phần lớn trader nhỏ lẻ dùng đòn bẩy bị lỗ: trong dữ liệu ESMA xem xét năm 2018, 74–89% tài khoản CFD nhỏ lẻ mất tiền.

## Ý nghĩa nếu bạn mua đều đặn

Nếu bạn mua một ít mỗi tháng và giữ, bạn đơn giản là đang long — không vay, không funding, không giá thanh lý. Short là công cụ của trader, không phải bước người mới cần. Khi giá giảm, người mua đều đặn chỉ nhận được nhiều đơn vị hơn với cùng số tiền. Giá hiện tại: Bitcoin {{price:btc}}.

Tiếp theo trên WhatIfStack: xem vị thế long và short của các trader lớn nhất trên [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/), đọc [trang Giao dịch]({lang}/trading/), xem [Bitcoin]({lang}/btc/) và [Ethereum]({lang}/eth/) và mọi bài học ở [trang Học]({lang}/learn/).

## Nguồn

- [SEC / Investor.gov: Investor Bulletin — An Introduction to Short Sales](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales)
- [Investor.gov glossary: Short squeeze](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-squeeze)
- [Bloomberg: Melvin lost 53% in January, hurt by GameStop, other bets (31 January 2021)](https://www.bloomberg.com/news/articles/2021-01-31/melvin-lost-53-in-january-hurt-by-gamestop-other-bets-dj)
- [Wikipedia: GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Không phải lời khuyên đầu tư.*
