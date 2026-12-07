---
title: "Funding rate: vì sao bạn phải trả hoặc được nhận tiền khi giữ hợp đồng vĩnh cửu"
description: Funding rate là khoản thanh toán nhỏ giữa phe long và short sau mỗi vài giờ. Cách hoạt động, xem ở đâu, ví dụ có số liệu và 3 sai lầm tốn kém nhất.
date: 2026-12-07T02:25:00Z
category: learn
track: trading
step: 12
assets: btc, eth, hype
stat: 10,95%
stat_label: mỗi năm — mức funding mặc định 0,01% mỗi 8 giờ của Binance cộng dồn lại nếu trả ở mọi kỳ trong 365 ngày (quy định funding của Binance)
---
**Funding rate là gì?** Đó là khoản thanh toán nhỏ mà những người giao dịch [hợp đồng vĩnh cửu]({lang}/blog/futures-and-perpetual-contracts/) trả cho nhau sau mỗi vài giờ. Khi nó **dương**, người cược giá tăng (**long**) trả cho người cược giá giảm (**short**); khi nó **âm**, short trả cho long. Sàn dùng cơ chế này để giữ giá perp sát với giá thực (giá spot).

> **Điểm chính**
> - Funding tính trên **toàn bộ vị thế**, không phải trên số tiền bạn nạp — với [đòn bẩy]({lang}/blog/leverage-explained/), nó có thể ăn mòn ký quỹ rất nhanh.
> - Bạn chỉ trả hoặc nhận nếu đang giữ vị thế đúng thời điểm tính funding.
> - Funding rate rất cao nghĩa là một phe đang quá đông — đó là lời cảnh báo, không phải tín hiệu giao dịch.

## Vì sao có funding

Hợp đồng tương lai thông thường có ngày kết thúc, nên giá của nó phải gặp giá thực vào ngày đó. Hợp đồng vĩnh cửu không bao giờ kết thúc, nên cần một "nam châm" khác. Nam châm đó chính là funding:

- Quá nhiều người mua → perp giao dịch **cao hơn** spot → funding chuyển dương → long trả cho short → giữ long đắt hơn, và giá bị kéo xuống.
- Quá nhiều người bán → perp giao dịch **thấp hơn** spot → funding chuyển âm → short trả cho long.

## Các con số hoạt động thế nào

Trên Binance futures, mặc định funding được trả mỗi **8 giờ** (00:00, 08:00 và 16:00 UTC). Mức phí gồm hai phần: **phần lãi suất** cố định 0,03% mỗi ngày (0,01% mỗi 8 giờ) và **phần chênh lệch (premium)** — giá perp cách giá chỉ số bao xa. Khi thị trường yên ả, mức phí thường đúng 0,01%. Binance có thể rút ngắn chu kỳ còn 1 giờ khi mức phí chạm trần. Trên Hyperliquid, funding được trả **mỗi giờ**.

Công thức bạn thực sự cần rất đơn giản:

**Tiền funding = quy mô vị thế × funding rate**

Sàn không thu phí từ funding — tiền đi từ nhóm trader này sang nhóm trader kia.

## Từng bước: kiểm tra funding trước khi mở lệnh

1. **Bước 1 — Tìm dòng funding** trên màn hình perp, gần giá: ví dụ "Funding / Countdown 0.0100% 03:12:45". Đồng hồ đếm ngược cho biết thời gian đến kỳ trả tiếp theo.
2. **Bước 2 — Đọc dấu.** Dương = long trả. Âm = short trả. Nếu bạn định mở long và funding mang dấu +, bạn là người trả.
3. **Bước 3 — Kiểm tra chu kỳ.** 8 giờ, 4 giờ hay 1 giờ? Nhiều ứng dụng ghi ở mục "Contract details". 0,01% mỗi giờ gấp tám lần 0,01% mỗi 8 giờ.
4. **Bước 4 — Tính cho kế hoạch của bạn.** Quy mô vị thế × mức phí × số kỳ trả trong thời gian bạn giữ. So kết quả với số ký quỹ của bạn, không phải với vị thế.
5. **Bước 5 — Xem lịch sử.** Hầu hết các sàn có biểu đồ lịch sử funding. Nếu funding vọt lên cao hơn hẳn bình thường, thị trường đang quá đông ở một phe, và khả năng có cú biến động mạnh ngược lại phe đó (kèm thanh lý) cao hơn.

## Ví dụ có số liệu

Bạn mở **long** BTC perp trị giá **10.000 USD** với ký quỹ **1.000 USD** (10x). Dùng số tròn cho dễ tính.

| Funding rate (mỗi 8 giờ) | Mỗi kỳ | Mỗi ngày (3 kỳ) | 30 ngày | Tỷ lệ trên 1.000 USD ký quỹ |
|---|---|---|---|---|
| +0,01% (thị trường yên ả) | 1 USD | 3 USD | 90 USD | **9%** |
| +0,05% (thị trường hưng phấn) | 5 USD | 15 USD | 450 USD | **45%** |
| −0,01% (short trả) | +1 USD cho bạn | +3 USD | +90 USD | +9% |

Ngay cả khi thị trường yên ả, một lệnh long 10x giữ một tháng tốn khoảng 9% số tiền nạp chỉ riêng cho funding — chưa tính phí giao dịch và trước khi giá kịp nhúc nhích. Trong một năm, 0,01% mỗi 8 giờ cộng lại thành 10,95% của toàn bộ vị thế.

Bitcoin lúc này: {{price:btc}}. Các trader lớn nhất đang làm gì với perp? Vị thế long và short của cá voi trên BTC, trực tiếp: [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Cẩn thận**
> - **Quên mất hệ số nhân.** 0,01% nghe rất nhỏ, nhưng bị tính trên toàn bộ vị thế. Với đòn bẩy 10x, đó là 0,1% số tiền của bạn mỗi kỳ.
> - **"Cày" funding âm một cách mù quáng.** Nhận funding khi đang short chẳng nghĩa lý gì nếu giá vọt 10% ngược chiều bạn. Rủi ro giá lớn hơn nhiều so với khoản funding.
> - **Coi funding cao là tín hiệu giao dịch.** Nó cho thấy sự đông đúc, không phải hướng đi. Thị trường đông có thể đông lâu hơn sức chịu đựng của ký quỹ. Hãy tính quy mô mỗi lệnh theo [quy tắc 1%]({lang}/blog/position-size-and-the-1-percent-rule/) và đặt [cắt lỗ]({lang}/blog/stop-loss-and-take-profit/).

Phần lớn trader nhỏ lẻ thua lỗ với sản phẩm có đòn bẩy — cơ quan quản lý châu Âu ESMA ghi nhận 74–89% tài khoản CFD nhỏ lẻ thua lỗ khi họ hạn chế các sản phẩm này năm 2018. Funding là thêm một khoản chi phí nữa trên đó.

## Ý nghĩa nếu bạn mua đều đặn

Nếu bạn mua coin trên thị trường spot mỗi tháng một ít, bạn không bao giờ phải trả funding: không có hợp đồng, không đáo hạn và không bị thanh lý. Funding chỉ là chi phí cho người giao dịch hợp đồng vĩnh cửu. Nếu muốn hiểu tâm lý thị trường, funding vẫn đáng để xem — chỉ như một thông tin tham khảo.

Tiếp theo trên WhatIfStack: xem cá voi đang chủ yếu long hay short trên [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/), đọc [mục Trading]({lang}/trading/), so sánh các [sàn giao dịch]({lang}/exchanges/), xem [Bitcoin]({lang}/btc/) và tìm mọi bài học ở [trang Học]({lang}/learn/).

## Nguồn

- [Binance: Giới thiệu funding rate trên Binance Futures](https://www.binance.com/en/support/faq/360033525031)
- [Tài liệu Hyperliquid: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [CFTC: Hợp đồng vĩnh cửu tài sản mã hóa — tóm tắt một trang](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [ESMA: Biện pháp can thiệp sản phẩm với CFD và quyền chọn nhị phân (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Không phải lời khuyên đầu tư.*
