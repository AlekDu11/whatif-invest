---
title: Quantum Resistant Ledger (QRL) giải thích dễ hiểu: chữ ký dựa trên hàm băm từ 2018, nguồn cung tối đa 105 triệu
description: QRL bằng ngôn ngữ đơn giản: chữ ký chống lượng tử hoạt động ra sao, đồng coin dùng để làm gì, QRL 2.0 chuyển sang proof of stake, lịch sử, đối thủ và rủi ro.
date: 2026-12-04
kind: analysis
---
**Quantum Resistant Ledger (QRL)** là một blockchain được xây dựng ngay từ đầu để chống lại các cuộc tấn công của máy tính lượng tử trong tương lai. Mạng chính của nó hoạt động từ tháng 6/2018, nhiều năm trước khi "hậu lượng tử" trở thành từ khóa thời thượng, và tổng vốn hóa của đồng coin hiện là {{mcap:qrl}} ({{rank:qrl}} trong các đồng tiền mã hóa). Nhiều người theo dõi QRL như một canh bạc rằng một ngày nào đó máy tính lượng tử sẽ phá được lớp mật mã đang bảo vệ bitcoin và phần lớn các đồng coin khác.

> **Điểm chính**
> - QRL ký mọi giao dịch bằng XMSS, một cơ chế dựa trên hàm băm được IETF chuẩn hóa (RFC 8391), thay vì chữ ký đường cong elliptic mà bitcoin và Ethereum đang dùng.
> - Sẽ không bao giờ có quá 105 triệu QRL; coin mới được phát hành chậm rãi trong khoảng hai thế kỷ.
> - QRL 2.0 ("Project Zond") chuyển mạng sang proof of stake kèm hợp đồng thông minh; testnet thứ hai đã chạy từ đầu năm 2026, còn mainnet đang chờ kiểm toán bảo mật.
> - Đỉnh kỷ lục là {{ath:qrl}} ({{athd:qrl}}); giá hiện tại cách đỉnh {{fromath:qrl}} — một đồng coin nhỏ biến động dữ dội mỗi khi có tin về lượng tử.

## Cách hoạt động

Phần lớn blockchain chứng minh quyền sở hữu coin bằng chữ ký đường cong elliptic. Về lý thuyết, một máy tính lượng tử đủ lớn chạy thuật toán Shor có thể suy ra khóa riêng tư từ khóa công khai và lấy cắp coin. QRL tránh điều này bằng XMSS, loại chữ ký chỉ được xây dựng từ hàm băm — thứ mà đến nay chưa có cách nào cho thấy máy tính lượng tử phá được. Cái giá phải trả: mỗi địa chỉ XMSS chỉ ký được một số giao dịch giới hạn, và chữ ký lớn hơn nhiều. Mạng QRL hiện tại (phiên bản 1) được bảo vệ bằng bằng chứng công việc (proof of work) mà bộ vi xử lý máy tính thông thường cũng đào được. QRL 2.0 thay nó bằng proof of stake, ký khối bằng ML-DSA-87 (thuật toán được NIST chuẩn hóa, trước đây gọi là Dilithium) và bổ sung một máy ảo tách nhánh (fork) từ máy ảo của Ethereum, để nhà phát triển chạy hợp đồng thông minh bằng các công cụ quen thuộc.

## Đồng coin dùng để làm gì

QRL dùng để trả phí giao dịch, thưởng cho các thợ đào đang bảo vệ mạng hiện nay và sau QRL 2.0 sẽ được các validator đem đi staking. Giá trị của nó dựa trên một ý tưởng: nếu mối đe dọa lượng tử trở thành hiện thực, một blockchain vốn đã an toàn trước lượng tử có thể hút dòng tiền và ứng dụng rời bỏ các blockchain cũ. Ý tưởng đó được củng cố từ bên ngoài khi các nhà nghiên cứu của Google nêu tên QRL là một blockchain đã an toàn hậu lượng tử trong một bài báo tháng 3/2026.

## Các con số hiện tại

- Giá hôm nay: {{price:qrl}}
- Đỉnh kỷ lục: {{ath:qrl}} ({{athd:qrl}}), cách đỉnh {{fromath:qrl}}
- Vốn hóa thị trường: {{mcap:qrl}} ({{rank:qrl}} trong các đồng tiền mã hóa)
- Biến động giá trong 12 tháng: {{chg1y:qrl}}
- 10 USD mỗi ngày trong 3 năm: {{dca:qrl:3}} từ {{dcainv:3}} đã đầu tư ({{dcaroi:qrl:3}})

## Câu chuyện của QRL

QRL do Peter Waterland sáng lập và bán đợt token đầu tiên qua một đợt gọi vốn cộng đồng (crowdsale) năm 2017. Trong cơn sốt tiền mã hóa tháng 1/2018, token này lên gần 4 USD, khi mạng lưới riêng của nó thậm chí còn chưa tồn tại; mainnet ra mắt vào tháng 6/2018. Sau đó sự quan tâm nguội dần và giá mất hơn 95%, chạm khoảng 0,04 USD vào tháng 12/2023. Công việc phát triển QRL 2.0 vẫn tiếp tục: devnet công khai năm 2022, testnet beta năm 2024, Testnet V1 đầu năm 2025 và Testnet V2 đầu năm 2026, cùng các đợt kiểm toán độc lập bắt đầu ngay trong năm đó. Ngày 3/12/2026, sau khi các cơ quan Mỹ kêu gọi đẩy nhanh việc chuyển sang mã hóa chống lượng tử, QRL tăng gần 40% chỉ trong một ngày.

## Các lựa chọn thay thế

Nhiều dự án cùng cạnh tranh câu chuyện "an toàn trước lượng tử". [Algorand]({lang}/algo/) đã dùng chữ ký hậu lượng tử Falcon cho state proof của mình, còn [Starknet]({lang}/strk/) công bố blockchain chống lượng tử riêng vào tháng 12/2026. Các blockchain lớn nhất là [Bitcoin]({lang}/btc/) và [Ethereum]({lang}/eth/) cũng đang nghiên cứu nâng cấp của riêng họ — nếu thành công, lợi thế đi trước của QRL sẽ bớt ý nghĩa.

## Rủi ro chính

- **Biến động mạnh:** vốn hóa nhỏ khiến giá có thể dao động 30–50% chỉ trong vài ngày, thường do tin tức chi phối.
- **Thanh khoản:** QRL chỉ giao dịch trên ít sàn, nên mua hoặc bán một khoản lớn có thể làm giá dịch chuyển.
- **Tiến độ:** QRL 2.0 chưa có ngày ra mắt mainnet; chậm trễ hoặc phát hiện từ kiểm toán có thể làm giảm niềm tin.
- **Cạnh tranh:** nếu bitcoin và Ethereum bổ sung chữ ký an toàn trước lượng tử, lý do chính để nắm giữ QRL sẽ yếu đi.
- **Đội ngũ và cộng đồng nhỏ:** việc phát triển phụ thuộc vào một nhóm người và nguồn vốn hạn chế.

## Ý nghĩa nếu bạn mua định kỳ

QRL là một canh bạc hẹp, rủi ro cao vào một chủ đề công nghệ duy nhất. Mua một khoản cố định đều đặn giúp trải giá vốn của bạn theo thời gian, nhưng không thể bảo vệ bạn nếu dự án thất bại hoặc chủ đề này hạ nhiệt. Nếu muốn nắm giữ, nhiều người chỉ để những đồng coin như thế này ở một phần rất nhỏ trong danh mục tiền mã hóa. Kết quả trong quá khứ không đảm bảo lợi nhuận tương lai.

*Không phải lời khuyên đầu tư.*

## Nguồn

- [The Quantum Resistant Ledger — trang chính thức và QRL 2.0 (theqrl.org)](https://www.theqrl.org/2/)
- [Celebrating 8 years of QRL — lộ trình và tình trạng kiểm toán (theqrl.org, tháng 6/2026)](https://www.theqrl.org/blog/celebrating-8-years/)
- [RFC 8391: XMSS — eXtended Merkle Signature Scheme (IETF)](https://www.rfc-editor.org/rfc/rfc8391)
- [Giá và lịch sử Quantum Resistant Ledger (CoinGecko)](https://www.coingecko.com/en/coins/quantum-resistant-ledger)
