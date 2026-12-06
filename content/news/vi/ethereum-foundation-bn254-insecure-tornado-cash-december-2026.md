---
title: Ethereum có an toàn không? Foundation: BN254 không an toàn, hãy rút khỏi Tornado Cash
description: Ethereum có an toàn không? Ngày 6/12, Ethereum Foundation nói đường cong BN254 không an toàn, kêu gọi rút tiền khỏi Tornado Cash; ví ETH không cần làm gì.
date: 2026-12-06 18:30
tags: ethereum, hacks, defi
assets: eth, torn
---
Bản thân Ethereum vẫn an toàn, theo Ethereum Foundation — nhưng một phần mật mã học mà nhiều ứng dụng xây trên nó sử dụng thì không. Chủ nhật 6/12, hai nhà nghiên cứu của Foundation là Justin Drake và Antonio Sanso cho biết đường cong elliptic BN254 «giờ nên được coi là không an toàn», kể cả trước máy tính thông thường, và đề nghị người dùng Tornado Cash bình tĩnh rút tiền gửi trong vài tuần tới.

## Chuyện gì đã xảy ra

- **14:12 UTC.** Foundation đăng cảnh báo bảo mật: BN254 (còn gọi là alt_bn128), dùng để kiểm tra bằng chứng zero-knowledge, không còn đáng tin cậy. Chưa có báo cáo nào về tấn công hay tiền bị đánh cắp.
- **Ai bị ảnh hưởng.** Tornado Cash, với hợp đồng không thể thay đổi, cùng các ứng dụng riêng tư RAILGUN (khoảng 100 triệu USD) và Privacy Pools. Các rollup và cầu nối dùng bằng chứng BN254 được yêu cầu kiểm tra lại các lớp bảo vệ; Drake nói không hệ thống nào ông đã xem xét chỉ dựa vào BN254.
- **Ai không bị ảnh hưởng.** Chuỗi chính của Ethereum, ETH và token trong ví thông thường, cùng phần lớn ứng dụng — không cần làm gì.
- **Dòng tiền dịch chuyển.** Bốn pool ETH của Tornado Cash nắm khoảng 306.500 ETH (khoảng 444 triệu USD) vào khoảng 17:00 UTC; khoảng 5.150 ETH đã rời hai pool lớn nhất trong ba giờ đầu, theo The Block.

## ETH của tôi có an toàn không — và vì sao lại là lúc này?

Nếu bạn giữ ETH trên sàn hoặc trong ví thông thường, Foundation cho biết không có gì thay đổi với bạn. Rủi ro nằm ở các ứng dụng mà chỉ một bằng chứng giả mạo cũng có thể cho kẻ tấn công rút số tiền không phải của họ. Cảnh báo đến một ngày sau khi OpenAI và Anthropic cho biết các mô hình AI chưa phát hành đã tìm ra những điểm yếu tồn tại từ lâu trong một số loại mã hóa; không rõ ai đã phát hiện lỗ hổng BN254, nhưng Drake cho rằng các mô hình AI công khai sẽ đạt kết quả tương tự trong vài tháng. Hãy cảnh giác với các trang «Tornado Cash» giả và «dịch vụ khôi phục» — đừng bao giờ chia sẻ deposit note của bạn.

Ether hồi phục cùng thị trường hôm Chủ nhật: khoảng 1.450 USD lúc 17:00 UTC, cao hơn khoảng 10% so với một ngày trước. Hiện giá là {{price:eth}} ({{chg1y:eth}} trong 12 tháng), còn xa mức kỷ lục {{ath:eth}} ({{athd:eth}}) — xem [trang cách đỉnh ATH]({lang}/ath/). Bối cảnh: [vì sao bitcoin giảm mạnh]({lang}/news/why-is-bitcoin-crashing-today-quantum-december-2026/).

{{whales:ETH}}

Những trader lớn nhất đang làm gì? Vị thế long và short của cá voi với ETH, trực tiếp: [công cụ theo dõi cá voi Hyperliquid]({lang}/trading/hyperliquid/).

## Ý nghĩa nếu bạn mua đều đặn

10 USD mỗi ngày vào ether trong 5 năm qua — tổng cộng {{dcainv:5}} — hôm nay có giá trị {{dca:eth:5}} ({{dcaroi:eth:5}}); cùng kế hoạch đó với bitcoin: {{dca:btc:5}} ({{dcaroi:btc:5}}). Đó là lịch sử, không phải dự báo — so sánh trong [công cụ tính DCA]({lang}/compare/).

## Nguồn

- [Ethereum Foundation Blog — A security warning about the BN254 curve](https://blog.ethereum.org/2026/12/06/bn254-security-warning)
- [The Block — Ethereum Foundation says widely used cryptography is weak, urges Tornado Cash users to withdraw funds](https://www.theblock.co/news/ecosystems/2026-12-06-ethereum-foundation-says-widely-used-cryptography-is-weak-urges-tornado-cash-users-to-withdraw-funds-450811)
- [crypto.news — Ethereum Foundation declares BN254 insecure](https://crypto.news/ethereum-foundation-bn254-security-warning-tornado/)

*Không phải lời khuyên đầu tư.*
