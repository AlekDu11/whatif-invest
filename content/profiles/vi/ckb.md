---
title: Nervos Network (CKB) giải thích dễ hiểu: blockchain bằng chứng công việc từ 2019, mô hình Cell và 1 CKB = 1 byte lưu trữ
description: Nervos Network dễ hiểu: chuỗi bằng chứng công việc và mô hình Cell hoạt động ra sao, vì sao 1 CKB đổi được 1 byte, phát hành và rủi ro.
date: 2026-12-06
kind: analysis
---
**Nervos Network** là blockchain bằng chứng công việc (proof of work), được thiết kế làm lớp nền an toàn để lưu dữ liệu và tài sản giá trị, còn các mạng nhanh hơn chạy phía trên. Chuỗi chính tên là Common Knowledge Base, và đồng coin **CKB** hiện có tổng giá trị {{mcap:ckb}} ({{rank:ckb}} trong các đồng tiền mã hóa). Từ năm 2024, dự án còn tự giới thiệu là cách bổ sung hợp đồng thông minh cho bitcoin.

> **Điểm chính**
> - Nervos ra mắt mạng chính ngày 16/11/2019 và, giống bitcoin, được bảo vệ bởi thợ đào chứ không phải người staking.
> - Một CKB cho quyền lưu một byte dữ liệu trên chuỗi, nên đồng coin gắn trực tiếp với dung lượng lưu trữ.
> - Đỉnh kỷ lục là {{ath:ckb}} ({{athd:ckb}}); giá hôm nay cách đỉnh {{fromath:ckb}}.
> - Nguồn cung không có trần cố định: ngoài phần phát hành "cơ bản" giảm một nửa theo chu kỳ, còn có phần phát hành "thứ cấp" cố định 1,344 tỷ CKB mỗi năm.

## Cách hoạt động

Như bitcoin, Nervos dùng cơ chế đào: các máy tính cạnh tranh để thêm khối và nhận CKB mới. Nhưng mô hình dữ liệu của nó, gọi là "ô" (cells), linh hoạt hơn bitcoin. Một ô có thể chứa coin, token hay bất kỳ dữ liệu nào, kèm các chương trình nhỏ quy định ai được tiêu hoặc thay đổi nó. Nhờ vậy nhà phát triển xây được hợp đồng thông minh mà không phải bỏ mức an toàn kiểu bitcoin. Năm 2024 đội ngũ giới thiệu RGB++, liên kết giao dịch bitcoin với các ô trên CKB để token phát hành trên bitcoin có thể được quản lý bằng hợp đồng thông minh của CKB, đồng thời đang xây Fiber, mạng kênh thanh toán giống Lightning của bitcoin.

## Token dùng để làm gì

CKB dùng để trả phí giao dịch và, khá đặc biệt, đóng vai trò tiền thuê chỗ trên chuỗi: muốn lưu 1 byte phải giữ 1 CKB. Phần phát hành "thứ cấp" chia cho thợ đào, cho người khóa coin trong Nervos DAO (giúp họ không bị pha loãng), còn phần ứng với coin để không thì vào ngân quỹ. Phần phát hành "cơ bản" giảm một nửa sau mỗi bốn năm như phần thưởng của bitcoin; lần halving đầu tiên diễn ra vào tháng 11/2023.

## Các con số hiện tại

- Giá hôm nay: {{price:ckb}}
- Đỉnh kỷ lục: {{ath:ckb}} ({{athd:ckb}}), cách đỉnh {{fromath:ckb}}
- Vốn hóa thị trường: {{mcap:ckb}} ({{rank:ckb}} trong các đồng tiền mã hóa)
- Biến động giá trong 12 tháng: {{chg1y:ckb}}
- 10 USD mỗi ngày trong 5 năm: {{dca:ckb:5}} từ {{dcainv:5}} đã đầu tư ({{dcaroi:ckb:5}})

## Câu chuyện của Nervos

Nervos được thành lập năm 2018 bởi Jan Xie, Kevin Wang, Terry Tai và Daniel Lv, các nhà phát triển trong giới blockchain Trung Quốc, và năm 2019 đã bán token cho nhà đầu tư tư nhân cùng một đợt bán công khai trên CoinList. Mạng chính hoạt động từ ngày 16/11/2019. CKB lập kỷ lục khoảng 0,044 USD ngày 31/3/2021 giữa cơn sốt tiền mã hóa, rồi mất phần lớn giá trị. Năm 2024 giá hồi lên một thời gian ngắn nhờ câu chuyện "lớp 2 của bitcoin" quanh RGB++, và cuối tháng 11/2026 rơi xuống đáy mới, thấp hơn đỉnh năm 2021 hơn 98%.

## Các lựa chọn thay thế

Chính [bitcoin]({lang}/btc/) là nền tảng mà Nervos muốn mở rộng. [Kaspa]({lang}/kas/) và [Ergo]({lang}/erg/) là những chuỗi bằng chứng công việc khác có tính năng lập trình, còn [Ethereum]({lang}/eth/) vẫn là ngôi nhà chính của hợp đồng thông minh.

## Rủi ro chính

- **Biến động mạnh:** CKB đã giảm hơn 98% từ đỉnh năm 2021 và có thể giảm tiếp.
- **Pha loãng:** nguồn cung tăng mỗi năm; ai không khóa coin trong Nervos DAO sẽ mất dần tỷ trọng trong mạng.
- **Mức độ sử dụng:** mô hình Cell, RGB++ và Fiber cần nhà phát triển và người dùng; đến nay mức sử dụng còn nhỏ so với các chuỗi lớn.
- **Tập trung:** đội sáng lập, quỹ và nhà đầu tư sớm nhận phần lớn, và việc phát triển phụ thuộc vào một nhóm nhỏ.
- **Pháp lý:** quy định về tiền mã hóa, sàn giao dịch và bán token khác nhau giữa các nước và có thể thay đổi nhanh.

## Ý nghĩa nếu bạn mua định kỳ

Biểu đồ CKB cho thấy một đỉnh lớn năm 2021 và đà trượt dài kể từ đó. Mua định kỳ một số tiền cố định giúp dàn đều giá vào, nhưng không bù được cho một dự án không thu hút được người dùng. Nhiều người chỉ giữ những đồng như CKB ở một phần nhỏ trong khoản tiền mã hóa mà họ chấp nhận được việc giảm mạnh. Kết quả quá khứ không đảm bảo lợi nhuận tương lai.

*Không phải lời khuyên đầu tư.*

## Nguồn

- [Nervos Network — trang chính thức (nervos.org)](https://www.nervos.org/)
- [Tài liệu Nervos CKB (docs.nervos.org)](https://docs.nervos.org/)
- [Nervos Network (CKB) là gì? (KuCoin Learn)](https://www.kucoin.com/knowledge-base/Concepts/what-is-nervos-network-ckb)
- [Giá, vốn hóa và đỉnh kỷ lục của Nervos Network (CoinGecko)](https://www.coingecko.com/en/coins/nervos-network)
