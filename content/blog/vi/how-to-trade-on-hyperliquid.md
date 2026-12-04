---
title: "Cách giao dịch trên Hyperliquid: 7 bước cho lệnh đầu tiên, phí 0,045%"
description: Cách giao dịch trên Hyperliquid: ai được dùng, kết nối ví, nạp USDC, lệnh đầu tiên với đòn bẩy thấp, thanh lý, phí, rút tiền và quy định ở Việt Nam.
date: 2026-12-04 11:00
category: guides
tags: hyperliquid, trading
assets: hype, btc
stat: 0,045%
stat_label: Phí taker hợp đồng vĩnh cửu Hyperliquid, cấp cơ bản (kiểm tra 2.12.2026)
---
Để giao dịch trên Hyperliquid, bạn kết nối một ví tiền mã hóa (hoặc đăng nhập bằng e-mail), nạp ít nhất 5 USDC rồi mở vị thế long hoặc short trên hợp đồng tương lai vĩnh cửu — không cần điền hồ sơ, không xác minh danh tính. Nhanh và rẻ, nhưng sản phẩm chính là giao dịch đòn bẩy, nên bài học trung thực đầu tiên là làm sao để không bị thanh lý.

> **Điểm chính**
> - Phí cơ bản của Hyperliquid cho hợp đồng vĩnh cửu là 0,045% với lệnh thị trường và 0,015% với lệnh giới hạn nằm chờ trong sổ lệnh (trang phí, kiểm tra ngày 2/12/2026).
> - Nạp tối thiểu 5 USDC; theo tài liệu chính thức, nạp qua ví dưới mức này sẽ mất vĩnh viễn.
> - Điều khoản của Hyperliquid cấm người dùng ở Hoa Kỳ, Ontario (Canada) và các vùng bị trừng phạt.

## Hyperliquid là gì

Hyperliquid là sàn giao dịch phi tập trung (DEX) chạy trên blockchain riêng. Sản phẩm nổi tiếng nhất là **hợp đồng tương lai vĩnh cửu** ("perps"): hợp đồng bám theo giá BTC, ETH, HYPE và nhiều coin khác, không có ngày đáo hạn. Bạn có thể đặt cược giá lên (long) hoặc xuống (short) và dùng đòn bẩy — khoản vay giúp nhân cả lãi lẫn lỗ. Ngoài ra có thị trường giao ngay để mua và giữ token.

Vì là DEX, không ai giữ tài khoản hộ bạn. Ví chính là thông tin đăng nhập, và mọi giao dịch được ghi on-chain. Đó là lý do vị thế của cá voi được công khai — bạn có thể xem trực tiếp trên [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/) của chúng tôi.

{{whales:BTC}}

## Ai được dùng, và ở Việt Nam thì sao

Điều khoản sử dụng của Hyperliquid (bản ngày 15/6/2026) coi cư dân **Hoa Kỳ**, tỉnh **Ontario** của Canada và các vùng bị trừng phạt hoặc kiểm soát xuất khẩu (ví dụ Cuba, Iran, Triều Tiên, Syria và Crimea, Donetsk, Luhansk bị chiếm đóng) là «người bị hạn chế». Việt Nam không có trong danh sách này. Tuy nhiên, Nghị quyết 05/2025/NQ-CP của Chính phủ (tháng 9/2025) đã mở thị trường tài sản mã hóa thí điểm, trong đó việc mua bán phải đi qua các nhà cung cấp dịch vụ được cấp phép tại Việt Nam. Hyperliquid không phải là một trong số đó và không có cơ chế bảo vệ nhà đầu tư. Vì vậy bài viết này chỉ mang tính kiến thức, không có liên kết đối tác, và chúng tôi không hướng dẫn cách lách hạn chế. Hãy kiểm tra tình trạng pháp lý của chính bạn trước khi quyết định.

## Từng bước: lệnh đầu tiên của bạn

1. **Chọn cách đăng nhập.** Ví EVM (tài liệu gợi ý Rabby; MetaMask, Coinbase Wallet và WalletConnect cũng được) hoặc địa chỉ e-mail. Nếu dùng ví, hãy chép cụm từ khôi phục ra giấy và không bao giờ chia sẻ: ai có nó là có tiền của bạn.
2. **Chuẩn bị USDC.** Đăng nhập bằng ví cần USDC trên mạng **Arbitrum** cùng một ít ETH trên Arbitrum để trả gas. Tài khoản e-mail còn nạp được USDC từ Ethereum, Base hoặc Polygon.
3. **Mở ứng dụng và bấm Connect.** Người dùng e-mail nhập mã 6 chữ số nhận được. Người dùng ví xác nhận kết nối, rồi bấm **Enable Trading** và ký — chữ ký này không tốn gas.
4. **Nạp tiền.** Nhập số tiền và xác nhận trong ví. Theo tài liệu, tiền đến trong chưa đầy một phút. Gửi ít nhất 5 USDC và chỉ USDC trên mạng được hỗ trợ — thứ khác có thể không bao giờ tới.
5. **Đặt đòn bẩy và chế độ ký quỹ trước.** Trước khi vào lệnh, bấm nút đòn bẩy và chọn **1x–3x**. Chọn ký quỹ **Isolated** (riêng lẻ), để một lệnh lỗ chỉ mất phần ký quỹ của chính nó chứ không ảnh hưởng cả tài khoản (mặc định là cross).
6. **Vào lệnh nhỏ.** Chọn coin, chọn Long hoặc Short, nhập khối lượng. Ký quỹ cần = quy mô vị thế chia đòn bẩy — vị thế $300 với 3x giữ $100. Lệnh giới hạn (giá của bạn, chờ trong sổ lệnh) rẻ hơn lệnh thị trường.
7. **Đặt cắt lỗ và biết lối ra.** Đặt stop-loss ngay, và để ý giá thanh lý hiển thị cạnh vị thế. Muốn rút, hãy đóng vị thế rồi dùng **Withdraw**; theo tài liệu, USDC về ví Arbitrum sau khoảng 3–4 phút, và ứng dụng hiện khoản phí nhỏ trước khi bạn xác nhận.

## Thanh lý diễn ra thế nào

Mỗi vị thế có một giá thanh lý. Khi vốn của bạn rơi xuống dưới ký quỹ duy trì — bằng một nửa ký quỹ ban đầu ở mức đòn bẩy tối đa của coin đó — Hyperliquid bắt đầu đóng vị thế theo giá thị trường. Nếu chưa đủ, cơ chế thanh lý dự phòng (backstop) chuyển vị thế cho kho thanh lý của giao thức, và theo tài liệu thì phần ký quỹ còn lại không được hoàn trả. Thanh lý dựa trên **giá đánh dấu (mark price)**, kết hợp giá từ các sàn lớn với sổ lệnh của Hyperliquid, nên vẫn có thể bị thanh lý dù giá khớp gần nhất trên màn hình trông ổn.

Nói bằng con số: với đòn bẩy 10x, giá đi ngược khoảng 10% là mất hết ký quỹ; với 2x cần khoảng 50%. Đòn bẩy thấp cho bạn chỗ để sai.

## Chi phí bao nhiêu

| Phí (cấp cơ bản, kiểm tra 2/12/2026) | Vĩnh cửu | Giao ngay |
|---|---|---|
| Taker (lệnh thị trường) | 0,045% | 0,070% |
| Maker (lệnh giới hạn trong sổ) | 0,015% | 0,040% |

Một vị thế $1.000 mở và đóng bằng lệnh thị trường tốn khoảng $0,90 phí giao dịch. Ngoài ra còn **phí funding** giữa bên long và short khi vị thế đang mở, có thể làm bạn mất hoặc được tiền tùy thị trường. Stake HYPE được giảm phí từ 5% (trên 10 HYPE) đến 40%, và trang phí cho biết giảm phí giới thiệu áp dụng cho 25 triệu USD khối lượng đầu tiên của người dùng. Token của chính Hyperliquid hiện có giá {{price:hype}}.

## Cần cẩn thận

- **Phần lớn người giao dịch đòn bẩy thua lỗ.** Khi cơ quan quản lý EU (ESMA) hạn chế các sản phẩm đòn bẩy tương tự cho nhà đầu tư nhỏ lẻ năm 2018, số liệu của các cơ quan giám sát quốc gia cho thấy 74–89% tài khoản cá nhân thua lỗ. Cũng vì vậy, đòn bẩy CFD tiền mã hóa bị giới hạn ở 2x.
- **Không có bảo hiểm tiền gửi, không có bộ phận hỗ trợ nào đảo ngược sai sót.** Sai mạng hay vào trang lừa đảo là có thể mất tiền. Hãy tự gõ địa chỉ hoặc dùng dấu trang đã lưu.
- **Trang giả mạo «airdrop Hyperliquid», «claim»** rất phổ biến. Ứng dụng thật không bao giờ hỏi cụm từ khôi phục.
- **Bắt chước cá voi không phải là chiến lược.** Họ có thể có vị thế khác ở nơi khác, và mức thanh lý họ chịu được chưa chắc bạn chịu được.

## Ý nghĩa nếu bạn mua đều đặn

Đòn bẩy và mua định kỳ (DCA) đi theo hai hướng ngược nhau. Mua một khoản cố định mỗi tháng hiệu quả vì bạn không cần canh thời điểm; lệnh đòn bẩy thất bại nếu bạn sai chỉ vài giờ. Để so sánh: người bỏ $10 mỗi ngày vào Bitcoin trong 5 năm đã đầu tư {{dcainv:5}} và hiện có {{dca:btc:5}} ({{dcaroi:btc:5}}), hoàn toàn không có giá thanh lý — dù Bitcoin từng giảm hơn 70% từ đỉnh trong quá khứ. Nếu thử Hyperliquid, chỉ dùng một phần nhỏ bạn chấp nhận mất trắng, và thử kế hoạch của mình trong [máy tính Bitcoin]({lang}/btc/#calc).

## Câu hỏi thường gặp

**Giao dịch trên Hyperliquid có cần KYC không?** Không. Bạn kết nối ví hoặc đăng nhập bằng e-mail; không có xác minh danh tính. Điều đó cũng có nghĩa không ai khôi phục được ví bị mất cho bạn.

**Nạp tối thiểu bao nhiêu?** 5 USDC. Qua ví, khoản nạp nhỏ hơn sẽ mất; tài khoản e-mail được hoàn lại khoản nạp từ 1 đến 5 USDC.

**Người mới nên dùng đòn bẩy bao nhiêu?** Bạn chọn được số nguyên bất kỳ đến mức tối đa của từng coin. Hãy bắt đầu với 1x–3x và ký quỹ isolated; 1x trên hợp đồng vĩnh cửu gần giống giữ coin, trừ phí funding.

**Hyperliquid có hợp pháp ở Việt Nam không?** Điều khoản của nó cấm Hoa Kỳ, Ontario và các vùng bị trừng phạt. Ở Việt Nam, thị trường thí điểm theo Nghị quyết 05/2025/NQ-CP vận hành qua các nhà cung cấp được cấp phép trong nước, và Hyperliquid không thuộc số đó. Hãy kiểm tra quy định áp dụng cho bạn.

## Nguồn

- [Hyperliquid Docs: cách bắt đầu giao dịch](https://hyperliquid.gitbook.io/hyperliquid-docs/onboarding/how-to-start-trading) (kiểm tra 2.12.2026)
- [Hyperliquid Docs: phí](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees) (kiểm tra 2.12.2026)
- [Hyperliquid Docs: thanh lý](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations) và [ký quỹ](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining)
- [Hyperliquid Docs: USDC đã nạp](https://hyperliquid.gitbook.io/hyperliquid-docs/support/faq/deposit-or-transfer-issues-missing-lost/deposited-usdc.md)
- [Datawallet: quốc gia được hỗ trợ và bị hạn chế trên Hyperliquid](https://www.datawallet.com/crypto/hyperliquid-supported-and-restricted-countries) (tóm tắt điều khoản 15/6/2026)
- [ESMA: hạn chế CFD với nhà đầu tư nhỏ lẻ, 27/3/2018](https://www.esma.europa.eu/node/84933)
- Nghị quyết 05/2025/NQ-CP của Chính phủ về thí điểm thị trường tài sản mã hóa tại Việt Nam (tra cứu trên Cổng thông tin điện tử Chính phủ)

Hãy lưu WhatIfStack vào dấu trang để theo dõi cá voi trực tiếp, và tham gia [kênh Telegram của chúng tôi](https://t.me/WhatIfStack).

*Không phải lời khuyên đầu tư. Giao dịch đòn bẩy có thể làm mất toàn bộ tiền nạp rất nhanh; kết quả quá khứ không đảm bảo tương lai. Hướng dẫn tiếng Việt này không chứa liên kết đối tác.*
