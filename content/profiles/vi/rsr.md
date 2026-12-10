---
title: Reserve Rights (RSR) giải thích dễ hiểu: giới hạn 100 tỷ token, bảo hiểm tổn thất đầu tiên cho các rổ DTF, ra mắt năm 2019
description: Reserve Rights dễ hiểu: các rổ token DTF hoạt động ra sao, vì sao người staking RSR đóng vai trò bảo hiểm, mua lại và đốt, rủi ro chính và ý nghĩa với người mua định kỳ.
date: 2026-12-10
kind: analysis
---
**Reserve Rights (RSR)** là token của giao thức Reserve, nơi bất kỳ ai cũng có thể tạo các rổ tài sản mã hóa được token hóa — Reserve gọi chúng là DTF ("decentralized token folios"). Có rổ hoạt động như quỹ chỉ số on-chain, có rổ giống stablecoin được bảo chứng bằng nhiều tài sản cùng lúc. Người nắm RSR đem staking làm bảo hiểm cho các rổ này và nhận một phần phí; hiện tổng giá trị RSR là {{mcap:rsr}} ({{rank:rsr}} trong các đồng tiền mã hóa).

> **Điểm chính**
> - Reserve do Nevin Freeman và Matt Elder sáng lập; các nhà đầu tư ban đầu gồm Peter Thiel, Sam Altman và Coinbase Ventures.
> - Tổng cung cố định ở 100 tỷ RSR; phần chưa lưu hành nằm trong các ví công khai, giải phóng token theo lịch định sẵn.
> - Một phần phí từ Index DTF được dùng mua RSR trên thị trường, và số token đó bị đốt mỗi tháng.
> - Đỉnh kỷ lục là {{ath:rsr}} ({{athd:rsr}}); hôm nay giá cách đỉnh {{fromath:rsr}}.

## Cách hoạt động

DTF là một token duy nhất chứa bên trong một rổ token khác. Có hai loại. Yield DTF (trước gọi là RTokens) nắm giữ tài sản sinh lời và được thiết kế để giữ giá trị ổn định — stablecoin đô la eUSD là một ví dụ. Index DTF, ra mắt năm 2025 qua Reserve Index Protocol, bám theo một chủ đề hoặc danh sách đồng coin, gần giống ETF trên sàn chứng khoán. Ai cũng có thể tạo DTF bằng cách nạp các tài sản cơ sở và sau đó đổi lại lấy chúng, và mọi rổ đều có thể kiểm tra trên blockchain.

## Token dùng để làm gì

Với Yield DTF, người nắm RSR có thể staking vào một rổ cụ thể như "vốn chịu tổn thất đầu tiên": nếu một tài sản trong rổ gặp sự cố — chẳng hạn stablecoin mất neo — số RSR đang staking sẽ bị bán để bù lỗ và bảo vệ người nắm rổ. Đổi lại, người staking nhận một phần lợi suất của rổ, và việc rút token cần thời gian chờ. Với Index DTF, RSR được khóa để bỏ phiếu quản trị các rổ, và một phần phí phát hành, phí quản lý được dùng mua RSR rồi đốt. Vì vậy nhu cầu RSR tăng giảm theo lượng tiền mọi người gửi vào DTF.

## Các con số hiện tại

- Giá hôm nay: {{price:rsr}}
- Đỉnh kỷ lục: {{ath:rsr}} ({{athd:rsr}}), cách đỉnh {{fromath:rsr}}
- Vốn hóa thị trường: {{mcap:rsr}} ({{rank:rsr}} trong các đồng tiền mã hóa)
- Biến động giá trong 12 tháng: {{chg1y:rsr}}
- 10 USD mỗi ngày trong 5 năm: {{dca:rsr:5}} từ {{dcainv:5}} đã đầu tư ({{dcaroi:rsr:5}})

## Câu chuyện của Reserve Rights

Dự án bắt đầu năm 2018 với mục tiêu tạo ra một đồng tiền ổn định cho người dân ở các nước lạm phát cao. RSR ra mắt tháng 5/2019 qua đợt chào bán trên sàn Huobi Prime. Trong làn sóng DeFi 2020–2021, token tăng vọt và lập đỉnh vào tháng 4/2021, rồi giảm cùng cả thị trường năm 2022. Tháng 3/2023, stablecoin đầu tiên RSV được thay bằng eUSD; cũng trong tháng đó USDC mất neo trong thời gian ngắn sau sự sụp đổ của Silicon Valley Bank, và các cơ chế bảo vệ của giao thức đã giữ an toàn cho người nắm eUSD. Index DTF ra đời năm 2025. Tháng 12/2025, một đề xuất (RFC-1269) gợi ý đốt khoảng 30 tỷ RSR; đến giữa năm 2026 đề xuất này vẫn chưa được chốt.

## Các lựa chọn thay thế

Trong nhóm stablecoin bảo chứng bằng tiền mã hóa, đối thủ gần nhất là [Sky]({lang}/sky/) (trước là MakerDAO), [Ethena]({lang}/ena/) và [Liquity]({lang}/lqty/), còn USDT và USDC, được bảo chứng bằng tiền mặt và trái phiếu, thống trị thị trường. Ở mảng quỹ token hóa và tài sản thực, [Ondo]({lang}/ondo/) là tên tuổi lớn hơn. Còn ai chỉ muốn một chỉ số tiền mã hóa thì ở nhiều nước có thể mua ETF crypto qua công ty chứng khoán thông thường.

## Rủi ro chính

- **Biến động mạnh:** RSR đã mất phần lớn giá trị so với năm 2021; token nhỏ có thể giảm sâu hơn bitcoin rất nhiều.
- **Mức độ sử dụng:** giá trị token phụ thuộc vào lượng tiền trong DTF, vẫn còn nhỏ so với ETF và các stablecoin lớn.
- **Mở khóa:** giữa năm 2026 khoảng 40% nguồn cung nằm trong các ví giải phóng theo lịch; token mới ra thị trường có thể gây áp lực lên giá.
- **Thua lỗ khi staking:** nếu một tài sản trong rổ gặp sự cố, RSR đang staking sẽ bị bán để bù — người staking có thể mất một phần vốn.
- **Pháp lý:** quỹ token hóa và stablecoin thu hút sự chú ý của nhà quản lý; các quy định như MiCA của EU có thể giới hạn sản phẩm được phép.

## Ý nghĩa nếu bạn mua định kỳ

Biểu đồ RSR cho thấy một đợt tăng mạnh của DeFi rồi một quãng giảm dài, trong khi giao thức vẫn tiếp tục ra mắt sản phẩm mới. Mua đều một số tiền cố định giúp bình quân giá vào, nhưng không loại bỏ rủi ro DTF không bao giờ thu hút đủ tiền để đẩy nhu cầu token lên. Nhiều người chỉ giữ những token như RSR ở một phần nhỏ trong danh mục tiền mã hóa — phần mà họ chịu được nếu giá giảm mạnh. Kết quả trong quá khứ không bảo đảm lợi nhuận tương lai.

*Không phải lời khuyên đầu tư.*

## Nguồn

- [RSR (Reserve Rights) — tài liệu của Reserve](https://docs.reserve.org/core-components/rsr-reserve-rights)
- [What is Reserve Rights? (WeUseCoins)](https://www.weusecoins.com/what-is-reserve-rights/)
- [Giá Reserve Rights, vốn hóa và đỉnh kỷ lục (CoinGecko)](https://www.coingecko.com/en/coins/reserve-rights-token)
