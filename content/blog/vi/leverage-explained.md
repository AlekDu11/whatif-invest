---
title: "Đòn bẩy trong trading: là gì và vì sao phần lớn người dùng bị lỗ"
description: Đòn bẩy là giao dịch bằng tiền vay — 10x biến biến động 5% thành 50% số tiền của bạn. Cách hoạt động, ví dụ, số liệu lỗ từ cơ quan quản lý và 3 sai lầm.
date: 2026-12-06T13:45:00Z
category: learn
track: trading
step: 10
assets: btc, eth, spy
stat: 74–89%
stat_label: tài khoản CFD nhỏ lẻ bị lỗ trong dữ liệu ESMA xem xét trước khi giới hạn đòn bẩy năm 2018
---
**Đòn bẩy là gì?** Đòn bẩy (leverage) là giao dịch bằng **tiền vay** cộng thêm vào tiền của chính bạn. Với đòn bẩy 10x, 100 USD của bạn điều khiển một vị thế 1.000 USD. Khi đó mỗi biến động giá tác động lên **tiền của bạn** mạnh gấp 10 lần — cả lãi lẫn lỗ. Nếu khoản lỗ ăn hết tiền ký quỹ, sàn tự động đóng lệnh (**thanh lý**) và số tiền đó mất hẳn.

> **Điểm chính**
> - Đòn bẩy nhân kết quả, không nhân kỹ năng của bạn: ở 10x, giá đi ngược 5% làm bạn mất 50% số tiền, đi ngược khoảng 10% có thể xóa sạch.
> - Các cơ quan quản lý nhận thấy phần lớn nhà giao dịch bình thường dùng sản phẩm có đòn bẩy đều thua lỗ; vì vậy châu Âu giới hạn đòn bẩy cho nhà đầu tư nhỏ lẻ ở mức 2:1 với CFD tiền mã hóa.
> - Phí và funding tính trên **toàn bộ** vị thế, không phải trên tiền của bạn — nên chúng cũng tăng theo đòn bẩy.

## Ý tưởng trong một phút

Tiền của chính bạn trong một lệnh có đòn bẩy gọi là **ký quỹ** (margin — khoản đặt cọc bảo đảm cho khoản vay). Sàn hoặc công ty môi giới cho vay phần còn lại. "10x" hay "10:1" nghĩa là vị thế lớn gấp 10 lần tiền ký quỹ.

- Vị thế **+10%** ở 10x → ký quỹ của bạn **+100%**.
- Vị thế **−10%** ở 10x → ký quỹ của bạn **−100%** — bị thanh lý, thường còn sớm hơn một chút, vì sàn giữ lại một khoản đệm an toàn nhỏ.

Đòn bẩy xuất hiện dưới nhiều tên: **giao dịch ký quỹ** (vay công ty môi giới để mua thêm cổ phiếu), **hợp đồng tương lai và hợp đồng vĩnh cửu** (perpetual) trên sàn tiền mã hóa, và **CFD** (hợp đồng chênh lệch — đặt cược vào giá, do công ty môi giới bán). Ở Mỹ, công ty môi giới thường chỉ được cho vay tối đa 50% giá trị mua cổ phiếu (tức khoảng 2x), và có thể bán cổ phiếu của bạn mà không cần hỏi nếu tài khoản giảm quá thấp, theo trang dành cho nhà đầu tư của SEC. Sàn tiền mã hóa thường cho 50x, 100x hoặc hơn.

Năm 2018, cơ quan quản lý châu Âu ESMA giới hạn đòn bẩy CFD cho khách hàng nhỏ lẻ: **30:1** với các cặp tiền tệ chính, **20:1** với vàng và các chỉ số chính, **5:1** với cổ phiếu riêng lẻ và **2:1** với tiền mã hóa, kèm theo việc tự động đóng lệnh khi ký quỹ giảm còn một nửa mức yêu cầu và bảo vệ để không lỗ quá số tiền đã nạp.

## Từng bước: trước khi bạn dùng đòn bẩy

1. **Bước 1 — Tìm chỗ cài đặt đòn bẩy.** Trên màn hình hợp đồng tương lai, đó thường là nút như "10x" hoặc "Cross 20x" cạnh ô đặt lệnh. Hạ xuống **1x–2x** trước tiên; nhiều ứng dụng để mặc định ở mức cao.
2. **Bước 2 — Chọn ký quỹ "isolated" (riêng lẻ).** Isolated nghĩa là chỉ số tiền trong lệnh này có thể mất; "cross" (chéo) có thể dùng toàn bộ số dư tài khoản để giữ một lệnh đang lỗ.
3. **Bước 3 — Đọc giá thanh lý.** Ô đặt lệnh hiển thị "Liq. price" trước khi bạn xác nhận. Hãy hỏi: nó cách giá hôm nay bao xa? Nếu biến động bình thường trong ngày có thể chạm tới, lệnh đó quá lớn.
4. **Bước 4 — Tính khối lượng từ mức cắt lỗ, không phải từ đòn bẩy.** Quyết định điểm thoát (xem [cắt lỗ và chốt lời]({lang}/blog/stop-loss-and-take-profit/)) và giữ khoản lỗ tại mức đó khoảng 1% tài khoản ([quy tắc 1%]({lang}/blog/position-size-and-the-1-percent-rule/)).
5. **Bước 5 — Kiểm tra chi phí.** Xem phí giao dịch và funding rate (khoản thanh toán định kỳ giữa bên long và bên short trên hợp đồng vĩnh cửu). Chúng được tính trên toàn bộ vị thế.

## Ví dụ có số liệu

Bạn có **1.000 USD** và Bitcoin đang ở mức 100.000 USD (số tròn cho dễ tính).

| | Không đòn bẩy | Đòn bẩy 10x |
|---|---|---|
| Quy mô vị thế | 1.000 USD | 10.000 USD |
| Bitcoin **+5%** | +50 USD (+5%) | +500 USD (+50%) |
| Bitcoin **−5%** | −50 USD (−5%) | −500 USD (−50%) |
| Bitcoin **−10%** | −100 USD (−10%) | khoảng −1.000 USD — **bị thanh lý** |
| Phí 0,05% khi mở + 0,05% khi đóng | 1 USD | 10 USD |

Không có đòn bẩy, giảm 10% chỉ là một ngày tồi tệ và bạn có thể chờ. Với 10x, cùng mức giảm đó kết thúc lệnh — kể cả khi sáng hôm sau giá hồi phục hoàn toàn.

Biến động thật lớn đến đâu? Bitcoin lúc này: {{price:btc}}, {{fromath:btc}} so với đỉnh kỷ lục. Những ngày dao động 5–10% đã xảy ra rất nhiều lần trong lịch sử của nó.

Các trader lớn nhất đang làm gì với đòn bẩy ngay lúc này? Vị thế long và short của cá voi trên BTC, cập nhật trực tiếp: [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Cẩn thận**
> - **Quảng cáo "100x".** Đòn bẩy tối đa cao chỉ là con số tiếp thị. Ở 100x, giá đi ngược 1% có thể thanh lý vị thế.
> - **Nạp thêm tiền để cứu lệnh đang lỗ.** Bổ sung ký quỹ để tránh thanh lý thường chỉ làm khoản lỗ cuối cùng lớn hơn.
> - **Sao chép "tín hiệu" và các "cao thủ" đòn bẩy.** Ảnh chụp lệnh +500% che giấu những tài khoản đã bị thanh lý. Không ai có thể hứa lợi nhuận cho bạn.

## Ý nghĩa nếu bạn mua đều đặn

Nếu mỗi tháng bạn mua một ít rồi giữ — ví dụ [Bitcoin]({lang}/btc/) hoặc [quỹ S&P 500]({lang}/spy/) — bạn hoàn toàn không cần đòn bẩy. Không có đòn bẩy thì bạn không thể bị thanh lý: thị trường sập thì đau, nhưng bạn vẫn sở hữu những gì đã mua và có thể chờ. Đòn bẩy biến một kế hoạch dài hạn thành cuộc đua với thời gian. Nếu muốn học trading, hãy bắt đầu với một khoản nhỏ riêng biệt và 1x.

Tiếp theo trên WhatIfStack: xem vị thế có đòn bẩy của các trader lớn được mở và đóng ra sao trên [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/), đọc [mục Trading]({lang}/trading/), so sánh các [sàn giao dịch]({lang}/exchanges/), theo dõi tiền của bạn trong [danh mục]({lang}/me/) và tìm mọi bài học ở [trang Học]({lang}/learn/).

## Nguồn

- [ESMA: ESMA đồng ý cấm quyền chọn nhị phân và hạn chế CFD để bảo vệ nhà đầu tư nhỏ lẻ (3/2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [ESMA: ESMA thông qua biện pháp can thiệp sản phẩm cuối cùng với CFD và quyền chọn nhị phân (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)
- [Investor.gov (SEC): bản tin nhà đầu tư — hiểu về tài khoản ký quỹ](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-understanding-margin-accounts)
- [FINRA: tài khoản ký quỹ — chủ đề chính](https://www.finra.org/rules-guidance/key-topics/margin-accounts)

*Không phải lời khuyên đầu tư.*
