---
title: NEO giải thích dễ hiểu: blockchain hợp đồng thông minh từ 2014, 100 triệu NEO và token GAS
description: NEO dễ hiểu: mạng dBFT hoạt động ra sao, vì sao có hai token (NEO và GAS), Neo N3 và Neo X, lịch sử, đối thủ, rủi ro chính và lời khuyên cho người mua định kỳ.
date: 2026-12-02
kind: analysis
---
**NEO** là một trong những blockchain hợp đồng thông minh lâu đời nhất, được Da Hongfei và Erik Zhang thành lập tại Trung Quốc năm 2014 và từng được gọi là "Ethereum của Trung Quốc". Mạng lưới chạy bằng hai token: NEO, mang lại quyền biểu quyết và phần thưởng, và GAS, dùng để trả phí giao dịch. Vốn hóa hiện là {{mcap:neo}} ({{rank:neo}} trong các đồng tiền mã hóa).

> **Điểm chính**
> - Đúng 100 triệu NEO được tạo ra ngay từ đầu; NEO không thể chia nhỏ thành phần lẻ và sẽ không bao giờ phát hành thêm.
> - Nắm giữ NEO sẽ nhận được GAS, token dùng để trả phí mạng.
> - Đỉnh kỷ lục là {{ath:neo}} ({{athd:neo}}); giá hiện tại cách đỉnh {{fromath:neo}}.
> - Cuối năm 2025, hai nhà đồng sáng lập công khai mâu thuẫn về quyền kiểm soát ngân quỹ của quỹ.

## Cách hoạt động

NEO không dùng đào coin. Các khối do một nhóm nhỏ nút đồng thuận tạo ra theo phương pháp gọi là delegated Byzantine Fault Tolerance (dBFT): các nút thống nhất về từng khối qua vài vòng biểu quyết, và khi một khối đã được xác nhận thì nó là cuối cùng — không thể đảo ngược. Ở phiên bản hiện tại, Neo N3 (chạy từ tháng 8/2021), người nắm giữ NEO bầu ra một hội đồng 21 thành viên, trong đó bảy thành viên vận hành các nút đồng thuận. Lập trình viên có thể viết hợp đồng thông minh bằng các ngôn ngữ phổ biến như C#, Python, Java và Go, chứ không chỉ bằng một ngôn ngữ crypto riêng. Tháng 7/2024, nhóm phát triển bổ sung Neo X, một chuỗi riêng tương thích với phần mềm của Ethereum (EVM), để các ứng dụng viết cho Ethereum có thể chạy trên đó.

## Token dùng để làm gì

NEO là "cổ phần" của mạng lưới: dùng để bầu hội đồng và các nút đồng thuận, và người nắm giữ cũng như người bỏ phiếu nhận GAS mới phát hành. GAS là "nhiên liệu": mọi lệnh chuyển tiền và mọi lần gọi hợp đồng thông minh đều trả bằng GAS, và GAS cũng dùng để trả phí trên Neo X. Một nửa trong 100 triệu NEO đã được bán qua các đợt mở bán token năm 2015–2016; phần còn lại do Neo Foundation giữ cho phát triển và hệ sinh thái, và phần lớn trong số đó vẫn chưa được đưa vào lưu thông.

## Các con số hiện tại

- Giá hôm nay: {{price:neo}}
- Đỉnh kỷ lục: {{ath:neo}} ({{athd:neo}}), cách đỉnh {{fromath:neo}}
- Vốn hóa thị trường: {{mcap:neo}} ({{rank:neo}} trong các đồng tiền mã hóa)
- Biến động giá trong 12 tháng: {{chg1y:neo}}
- 10 USD mỗi ngày trong 5 năm: {{dca:neo:5}} từ {{dcainv:5}} đã đầu tư ({{dcaroi:neo:5}})

## Câu chuyện của NEO

Dự án khởi đầu năm 2014 với tên Antshares và huy động khoảng 4,65 triệu USD trong đợt mở bán token năm 2016; tháng 10/2016 token này giao dịch dưới 0,10 USD. Tháng 6/2017 dự án đổi tên thành NEO, và trong cơn sốt crypto giá đã leo lên gần 200 USD vào tháng 1/2018. Tháng 3/2018, người nắm giữ nhận được token mới Ontology (1 ONT cho mỗi 5 NEO). Trong năm 2018, giá giảm hơn 90%. Neo N3, phiên bản mới của mạng lưới với blockchain khởi động lại từ đầu, ra mắt tháng 8/2021, và mainnet Neo X tiếp nối vào tháng 7/2024 cùng chương trình tài trợ 20 triệu USD. Cuối tháng 12/2025, Erik Zhang và Da Hongfei cáo buộc lẫn nhau trên X về việc thiếu minh bạch đối với tiền của quỹ.

## Các lựa chọn thay thế

[Ethereum]({lang}/eth/) là nền tảng hợp đồng thông minh lớn nhất với khoảng cách rất xa và là đối thủ chính trong cuộc đua giành lập trình viên và người dùng. [Ontology]({lang}/ont/), vốn ra đời từ hệ sinh thái Neo, và [Conflux]({lang}/cfx/), một blockchain khác đến từ Trung Quốc, cạnh tranh giành các dự án tương tự. Nhiều mạng lưới mới hơn có giao dịch nhanh hơn, rẻ hơn và hệ sinh thái ứng dụng lớn hơn nhiều.

## Rủi ro chính

- **Xung đột quản trị:** tranh chấp công khai giữa các nhà sáng lập về ngân quỹ đặt ra câu hỏi ai mới thực sự kiểm soát dự án.
- **Tập trung:** quỹ và một số ít người nắm giữ lớn kiểm soát phần lớn nguồn cung và số phiếu bầu nút đồng thuận.
- **Ít trình xác thực:** số nút đồng thuận ít giúp mạng nhanh hơn nhưng tập trung hơn so với bitcoin hay Ethereum.
- **Cạnh tranh:** NEO đã mất chỗ trong nhóm dẫn đầu vào tay các nền tảng mới hơn và cần người dùng thật để trở lại.
- **Biến động mạnh:** giá từng giảm hơn 90% so với đỉnh kỷ lục.

## Ý nghĩa nếu bạn mua định kỳ

NEO là một dự án lâu năm đang phải chứng minh rằng nó có thể thu hút người dùng trở lại, nên rủi ro cao hơn các đồng tiền mã hóa lớn nhất. Mua một số tiền cố định đều đặn giúp làm đều giá vào lệnh, nhưng không bảo vệ bạn nếu mạng lưới tiếp tục mất vị thế. Nhiều người chỉ giữ những đồng như vậy ở một phần nhỏ khoản tiết kiệm mà họ chấp nhận được nếu nó giảm mạnh. Kết quả trong quá khứ không đảm bảo lợi nhuận trong tương lai.

*Không phải lời khuyên đầu tư.*

## Nguồn

- [Neo — official website and documentation](https://neo.org/)
- [Neo X mainnet launch (Neo blog, 25 July 2024)](https://neo.org/blog/details/4311)
- [Neo co-founders escalate public feud over treasury control and transparency (Crypto Briefing, 31 December 2025)](https://cryptobriefing.com/neo-founders-transparency-clash)
- [NEO price, market cap and all-time high (CoinGecko)](https://www.coingecko.com/en/coins/neo)
