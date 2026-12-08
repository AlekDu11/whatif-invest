---
title: ZKsync (ZK) giải thích dễ hiểu: layer 2 của Ethereum dùng bằng chứng không tiết lộ, giới hạn 21 tỷ ZK, token từ 2024
description: ZKsync dễ hiểu: layer 2 của Ethereum dùng zero-knowledge proof ra sao, token ZK để làm gì, airdrop 2024, đối thủ, rủi ro chính và lưu ý cho người mua định kỳ.
date: 2026-12-08
kind: analysis
---
**ZKsync** là mạng "layer 2" chạy trên [Ethereum]({lang}/eth/): mạng này gom hàng nghìn giao dịch, dùng mật mã học để chứng minh chúng hợp lệ rồi gửi bằng chứng đó lên Ethereum. Nhờ vậy, dùng ứng dụng rẻ hơn nhiều mà Ethereum vẫn bảo đảm kết quả. ZKsync do Matter Labs phát triển, và token **ZK** ra mắt tháng 6/2024 hiện có tổng giá trị {{mcap:zk}} ({{rank:zk}} trong các đồng tiền mã hóa).

> **Điểm chính**
> - ZKsync là một zero-knowledge rollup: thay vì kiểm tra lại từng giao dịch, Ethereum chỉ cần kiểm tra một bằng chứng toán học ngắn gọn.
> - Nguồn cung ZK giới hạn ở 21 tỷ token; khoảng 17,5% được phát cho người dùng qua đợt airdrop tháng 6/2024.
> - Đỉnh kỷ lục là {{ath:zk}} ({{athd:zk}}), đạt được trong những ngày giao dịch đầu tiên; giá hiện tại cách đỉnh {{fromath:zk}}.
> - ZK ban đầu là token quản trị; năm 2026 ZKsync thử nghiệm phần thưởng staking ("ZKnomics") để token có thêm công dụng.

## Cách hoạt động

Trên ZKsync, người dùng gửi giao dịch tới sequencer, nơi sắp xếp chúng thành từng lô. Sau đó một "prover" tạo ra bằng chứng không tiết lộ (zero-knowledge proof) — một đoạn toán học gọn nhẹ cho thấy mọi giao dịch trong lô đều tuân thủ quy tắc — và gửi nó lên Ethereum cùng dữ liệu cần thiết để dựng lại trạng thái mạng. Khi Ethereum xác minh xong bằng chứng, lô giao dịch được coi là hoàn tất, không phải chờ cả tuần như với optimistic rollup. ZKsync Era, mạng chính, chạy smart contract tương thích Ethereum, còn ZK Stack cho phép các công ty khác ra mắt chuỗi riêng kết nối với nhau, kể cả chuỗi riêng tư cho ngân hàng (Prividium). Phí được trả bằng ETH, không phải bằng ZK.

## Token dùng để làm gì

ZK chủ yếu là token quản trị: người nắm giữ bỏ phiếu, hoặc ủy quyền phiếu bầu, về các bản nâng cấp và cách chi tiêu quỹ hệ sinh thái thông qua token assembly của ZKsync. Tháng 2/2026, một chương trình thử nghiệm staking kéo dài sáu tháng bắt đầu trả thưởng ZK ở mức vừa phải cho người nắm giữ ủy quyền cho những người bỏ phiếu tích cực, nằm trong kế hoạch gắn token chặt hơn với hoạt động của mạng. Vì người dùng trả phí bằng ETH, nhu cầu với ZK không tự động tăng khi mạng đông đúc.

## Các con số hiện tại

- Giá hôm nay: {{price:zk}}
- Đỉnh kỷ lục: {{ath:zk}} ({{athd:zk}}), cách đỉnh {{fromath:zk}}
- Vốn hóa thị trường: {{mcap:zk}} ({{rank:zk}} trong các đồng tiền mã hóa)
- Biến động giá trong 12 tháng: {{chg1y:zk}}
- 10 USD mỗi ngày trong 1 năm: {{dca:zk:1}} từ {{dcainv:1}} đã đầu tư ({{dcaroi:zk:1}})

## Câu chuyện của ZKsync

Matter Labs, do Alex Gluchowski dẫn dắt, ra mắt phiên bản đầu tiên — nay gọi là ZKsync Lite — vào năm 2020 cho các khoản thanh toán đơn giản. ZKsync Era, hỗ trợ đầy đủ smart contract, mở cho công chúng vào tháng 3/2023 và nhanh chóng thu hút người dùng mong được airdrop. Token ZK chính thức hoạt động ngày 17/6/2024 với khoảng 3,6 tỷ token được phát cho chừng 700.000 ví, cách phân phối bị nhiều người dùng chê là quá ít. Giá lập đỉnh trong những ngày đầu rồi giảm gần như suốt hai năm sau đó khi token của nhà đầu tư và đội ngũ bắt đầu được mở khóa từ tháng 6/2025. Lộ trình 2026 của ZKsync công bố dừng ZKsync Lite và tập trung vào hệ thống bằng chứng mới Airbender cùng các chuỗi cho doanh nghiệp.

## Các lựa chọn thay thế

Đối thủ gần nhất là các layer 2 khác của Ethereum: [Starknet]({lang}/strk/), [Scroll]({lang}/scr/) và [Linea]({lang}/linea/) cũng dùng zero-knowledge proof, còn [Optimism]({lang}/op/) và [Mantle]({lang}/mnt/) là optimistic rollup. [Polygon]({lang}/pol/) cũng tự xây dựng công nghệ ZK. Các blockchain độc lập tốc độ cao như [Solana]({lang}/sol/) cạnh tranh giành cùng người dùng và ứng dụng.

## Rủi ro chính

- **Biến động mạnh:** ZK đã giảm hơn 95% so với đỉnh trong tuần đầu tiên.
- **Mở khóa token:** phần phân bổ cho nhà đầu tư và đội ngũ tiếp tục được mở khóa, làm tăng nguồn cung trên thị trường.
- **Gắn kết yếu với mức sử dụng:** phí được trả bằng ETH, nên mạng đông đúc không tự tạo ra nhu cầu với ZK.
- **Cạnh tranh:** hàng chục layer 2 tranh giành cùng người dùng, và hoạt động có thể nhanh chóng chuyển sang đối thủ.
- **Tập trung và công nghệ:** Matter Labs vận hành sequencer chính và dẫn dắt phát triển; một lỗi trong bằng chứng hoặc cầu nối (bridge) có thể khiến người dùng mất tiền.

## Ý nghĩa nếu bạn mua định kỳ

ZK mới có lịch sử ngắn, và gần như toàn bộ là đà giảm từ giá ra mắt. Mua một số tiền cố định đều đặn giúp dàn trải giá vào lệnh, nhưng không thể cứu một token có nguồn cung liên tục tăng trong khi công dụng vẫn đang được định hình. Nhiều người chỉ để những token như ZK chiếm một phần nhỏ trong khoản đầu tư tiền mã hóa mà họ chấp nhận được nếu giá giảm mạnh. Kết quả trong quá khứ không bảo đảm lợi nhuận trong tương lai.

*Không phải lời khuyên đầu tư.*

## Nguồn

- [Tài liệu ZKsync (docs.zksync.io)](https://docs.zksync.io/)
- [ZKsync ra mắt chương trình thử nghiệm staking ZKnomics (KuCoin News, tháng 2/2026)](https://www.kucoin.com/news/articles/zksync-launches-zknomics-staking-pilot-second-evolution-of-token-economics-for-ethereum-layer-2)
- [Lộ trình 2026 của ZKsync: Prividium và Airbender (KuCoin News, tháng 2/2026)](https://www.kucoin.com/news/articles/zksync-unveils-2026-roadmap-how-prividium-and-airbender-are-reshaping-the-crypto-ecosystem)
- [Giá, vốn hóa và đỉnh kỷ lục của ZKsync (CoinGecko)](https://www.coingecko.com/en/coins/zksync)
