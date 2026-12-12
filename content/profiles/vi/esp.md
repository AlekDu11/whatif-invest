---
title: Espresso (ESP) giải thích dễ hiểu: lớp hoàn tất cho rollup, proof of stake và token từ tháng 2/2026
description: Espresso bằng ngôn ngữ đơn giản: cách xác nhận khối cho rollup Ethereum, ESP dùng để làm gì, ra mắt 2026, đối thủ, mở khóa token, rủi ro và lưu ý.
date: 2026-12-12
kind: analysis
---
**Espresso** là mạng lưới giúp các "rollup" của Ethereum — những blockchain nhỏ chạy trên Ethereum — xác nhận giao dịch chỉ trong vài giây và tin tưởng khối của nhau. Mạng được xây dựng bởi Espresso Systems, đội ngũ do CEO Ben Fisch dẫn dắt, và token ESP ra mắt vào tháng 2/2026. Vốn hóa ESP hiện là {{mcap:esp}} ({{rank:esp}} trong các đồng tiền mã hóa). Nhiều người theo dõi nó như một cược rằng rất nhiều rollup riêng lẻ sẽ cần một nơi chung, trung lập để thống nhất điều gì đã xảy ra.

> **Điểm chính**
> - Espresso xác nhận khối rollup trung bình trong khoảng sáu giây, thay vì chờ thời gian hoàn tất của Ethereum từ 12 phút trở lên.
> - Đỉnh kỷ lục là {{ath:esp}} ({{athd:esp}}); giá hiện cách đỉnh {{fromath:esp}}.
> - Khoảng 3,59 tỷ ESP tồn tại lúc ra mắt, và phần thưởng staking bổ sung token mới theo thời gian, nên không có giới hạn nguồn cung cố định.
> - Token của đội ngũ và nhà đầu tư (khoảng 42% nguồn cung ban đầu) bị khóa một năm kể từ tháng 2/2026, sau đó mở dần trong bốn năm.

## Cách hoạt động

Hầu hết rollup dùng một "sequencer" duy nhất do một công ty vận hành để sắp xếp giao dịch. Espresso thêm một lớp độc lập phía trên: rollup gửi các lô giao dịch, và validator của Espresso thống nhất thứ tự bằng giao thức đồng thuận HotShot. Khi đã thống nhất, khối được hoàn tất trong vài giây và các chain khác có thể dựa vào đó qua "Espresso Confirmations". Một lớp dữ liệu riêng tên Tiramisu giữ cho dữ liệu giao dịch luôn sẵn có mà không cần mỗi validator tải về toàn bộ. Mạng sản xuất đầu tiên chạy từ tháng 10/2024; các chain xây bằng Arbitrum Orbit và Polygon CDK, như ApeChain, đã tích hợp nó.

## Token dùng để làm gì

ESP bảo vệ mạng lưới: validator khóa ESP để tham gia, và 100 validator có lượng stake lớn nhất vận hành đồng thuận. Người nắm giữ không chạy validator có thể ủy quyền token và chia phần thưởng. ESP cũng được dự kiến dùng để trả phí giao thức cho việc sắp xếp và lưu trữ dữ liệu, và để bỏ phiếu cho các quyết định qua Espresso Foundation. Vì vậy nhu cầu dài hạn phụ thuộc vào số rollup trả tiền để dùng Espresso.

## Các con số hiện tại

- Giá hôm nay: {{price:esp}}
- Đỉnh kỷ lục: {{ath:esp}} ({{athd:esp}}), cách đỉnh {{fromath:esp}}
- Vốn hóa thị trường: {{mcap:esp}} ({{rank:esp}} trong các đồng tiền mã hóa)
- Biến động giá trong 12 tháng: {{chg1y:esp}}
- 10 USD mỗi ngày từ tháng 2/2026: {{dca:esp:1}} ({{dcaroi:esp:1}})

## Câu chuyện của ESP

Espresso Systems ra đời từ nghiên cứu của một nhóm đến từ Đại học Stanford. Công ty gọi vốn Series A 32 triệu USD vào tháng 3/2022 do Greylock và Electric Capital dẫn dắt, và Series B 28 triệu USD vào tháng 3/2024 do a16z crypto dẫn dắt. Mạng chính khởi động vào tháng 10/2024 với một nhóm nhà vận hành giới hạn. Ngày 12/2/2026 đội ngũ ra mắt ESP và airdrop 10% nguồn cung, mở khóa hoàn toàn, cho người dùng sớm; token được giao dịch trên Binance ngay từ đầu. Giá lập đỉnh kỷ lục cuối tháng đó rồi giảm hơn một nửa. Tháng 3/2026 Espresso chuyển sang proof of stake không cần cấp phép, nên ai có đủ ESP cũng có thể tham gia vận hành.

## Các lựa chọn thay thế

Espresso phục vụ rollup chứ không cạnh tranh với chúng, nên đối thủ gần nhất là các dự án shared sequencing và dữ liệu khác như Astria và Radius, cùng các mạng dữ liệu như [Celestia]({lang}/tia/) và [EigenCloud]({lang}/eigen/). Các hệ sinh thái rollup như [Optimism]({lang}/op/) và [POL]({lang}/pol/) tự xây cách kết nối chain của riêng mình. Và chính [Ethereum]({lang}/eth/) đang phát triển cơ chế hoàn tất nhanh hơn, điều có thể khiến một lớp bổ sung trở nên ít cần thiết.

## Rủi ro chính

- **Token non trẻ:** ESP mới giao dịch từ tháng 2/2026, biến động mạnh và có ít lịch sử để đánh giá.
- **Mở khóa token:** token của đội ngũ và nhà đầu tư bắt đầu mở khóa từ tháng 2/2027, và phần thưởng staking liên tục bổ sung nguồn cung.
- **Mức độ chấp nhận:** nếu ít rollup trả tiền cho dịch vụ của Espresso, phí vẫn nhỏ và nhu cầu ESP chủ yếu đến từ đầu cơ.
- **Hướng đi của Ethereum:** cộng đồng từng tranh luận việc rời xa lộ trình lấy rollup làm trung tâm; Ethereum hoàn tất nhanh hơn có thể làm yếu vai trò của Espresso.
- **Tập trung và pháp lý:** một nhóm nhỏ validator lớn và nhà đầu tư sớm nắm phần lớn lượng stake, và quy định về token khác nhau giữa các quốc gia và có thể thay đổi.

## Ý nghĩa nếu bạn mua định kỳ

ESP là token hạ tầng non trẻ, giá trị phụ thuộc vào một ngách kỹ thuật vẫn đang định hình. Mua một khoản cố định đều đặn giúp dàn trải giá vào theo thời gian, hữu ích khi giá biến động mạnh quanh các đợt mở khóa, nhưng không bảo vệ bạn nếu các rollup không bao giờ dùng dịch vụ này. Nhiều người chỉ giữ token như vậy ở một phần nhỏ trong khoản tiết kiệm. Kết quả trong quá khứ không đảm bảo lợi nhuận tương lai.

*Không phải lời khuyên đầu tư.*

## Nguồn

- [Mạng Espresso ra mắt token ESP với airdrop 10% (CoinDesk, tháng 2/2026)](https://www.coindesk.com/business/2026/02/12/espresso-network-launches-esp-token-with-10-airdrop-amid-ethereum-layer-2-debate)
- [Giải thích Espresso Systems: ESP, HotShot và gọi vốn (FinanceFeeds)](https://financefeeds.com/espresso-systems-explained/)
- [Giá, vốn hóa và đỉnh kỷ lục của Espresso (CoinGecko)](https://www.coingecko.com/en/coins/espresso)
