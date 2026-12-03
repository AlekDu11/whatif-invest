---
title: Convex Finance (CVX) giải thích dễ hiểu: bộ tăng thưởng cho Curve từ 2021, giới hạn 100 triệu token và "Curve Wars"
description: Convex Finance bằng ngôn ngữ đơn giản: cách tăng phần thưởng Curve, CVX và vlCVX dùng để làm gì, "Curve Wars", đối thủ và rủi ro chính.
date: 2026-12-03
kind: analysis
---
**Convex Finance** là giao thức DeFi trên Ethereum giúp mọi người kiếm được nhiều hơn từ Curve, sàn giao dịch lớn dành cho stablecoin và các tài sản tương tự. Convex gom tiền gửi vào Curve của nhiều người dùng và dùng kho token Curve bị khóa khổng lồ của mình để tăng phần thưởng cho tất cả. Token của nó, CVX, cho quyền quyết định phần thưởng của Curve chảy về đâu — một quyền lực mà các dự án khác sẵn sàng trả tiền. Vốn hóa của Convex hiện là {{mcap:cvx-token}} ({{rank:cvx-token}} trong các đồng tiền mã hóa).

> **Điểm chính**
> - Convex hoạt động bên trên Curve: người dùng nhận phần thưởng Curve được tăng cường mà không phải tự khóa CRV trong nhiều năm.
> - Convex kiểm soát khoảng một nửa tổng lượng CRV bị khóa để bỏ phiếu, nên có tiếng nói quyết định trong các cuộc bỏ phiếu phân bổ phần thưởng của Curve.
> - Sẽ không bao giờ có quá 100 triệu CVX, và gần như toàn bộ đã được phát hành.
> - Đỉnh kỷ lục là {{ath:cvx-token}} ({{athd:cvx-token}}); giá hiện tại cách đỉnh {{fromath:cvx-token}}.

## Cách hoạt động

Trên [Curve]({lang}/crv/), ai khóa CRV tối đa bốn năm sẽ nhận "veCRV", giúp tăng phần thưởng và được bỏ phiếu chọn pool nào nhận CRV mới. Rất ít người muốn khóa lâu như vậy. Convex làm việc đó thay họ: người dùng gửi CRV và nhận cvxCRV — token được bảo chứng bằng CRV mà Convex khóa vĩnh viễn — hoặc gửi token pool của Curve và hưởng mức tăng thưởng tối đa của Convex. Convex giữ lại 17% phần thưởng thu hoạch được và chia cho người stake cvxCRV, người khóa CVX, quỹ dự trữ của giao thức và những người kích hoạt việc thu hoạch.

## Vì sao người ta cho rằng nó có giá trị

Người nắm CVX có thể khóa token trong 16 tuần dưới dạng vlCVX. CVX bị khóa điều khiển quyền biểu quyết veCRV khổng lồ của Convex, qua đó quyết định pool nào của Curve nhận nhiều phần thưởng nhất. Các dự án muốn có thanh khoản sâu cho stablecoin hay token của mình sẽ trả "hối lộ" (bribes) cho người nắm vlCVX qua các nền tảng như Votium — cuộc đua giành phiếu này được gọi là "Curve Wars". Người khóa còn được chia một phần phí giao thức. Vì vậy CVX là quyền đối với ảnh hưởng và dòng tiền bên trong Curve, chứ không phải một đồng tiền độc lập.

## Các con số hiện tại

- Giá hôm nay: {{price:cvx-token}}
- Đỉnh kỷ lục: {{ath:cvx-token}} ({{athd:cvx-token}}), cách đỉnh {{fromath:cvx-token}}
- Vốn hóa thị trường: {{mcap:cvx-token}} ({{rank:cvx-token}} trong các đồng tiền mã hóa)
- Biến động giá trong 12 tháng: {{chg1y:cvx-token}}
- 10 USD mỗi ngày trong 3 năm: {{dca:cvx-token:3}} từ {{dcainv:3}} đã đầu tư ({{dcaroi:cvx-token:3}})

## Câu chuyện của Convex

Convex ra mắt ngày 17/5/2021, do một nhà phát triển ẩn danh có biệt danh C2tP tạo ra. Chỉ trong vài tháng, Convex đã nắm hơn một nửa tổng lượng veCRV, và ở đỉnh điểm "Curve Wars" đầu năm 2022, tiền gửi vào giao thức trị giá khoảng 20 tỷ USD; CVX đạt đỉnh gần 60 USD vào thời điểm chuyển giao 2021–2022. Cú sập năm 2022 và sự sụp đổ của UST thuộc Terra đã rút cạn tiền khỏi DeFi, và CVX mất hơn 90% giá trị trong những năm sau đó. Một lỗi trong một số pool của Curve vào tháng 7/2023 gây thiệt hại khoảng 73 triệu USD và khiến tiền gửi giảm mạnh. Từ đó Convex mở rộng sang các mạng layer 2, còn việc bỏ phiếu vẫn diễn ra trên Ethereum.

## Các lựa chọn thay thế

Đối thủ gần nhất là các "lớp bọc" khác cho Curve như Stake DAO và Yearn. Số phận của Convex gắn liền với chính [Curve DAO]({lang}/crv/), nên nhiều nhà đầu tư so sánh trực tiếp hai dự án. Để tiếp cận DeFi rộng hơn, mọi người xem xét các giao thức cho vay như [Aave]({lang}/aave/) hoặc các sàn như [Uniswap]({lang}/uni/).

## Rủi ro chính

- **Biến động mạnh:** CVX đã giảm hơn 90% từ đỉnh; token DeFi có thể tiếp tục giảm trong nhiều năm.
- **Phụ thuộc vào Curve:** nếu Curve mất người dùng hoặc phần thưởng, hoạt động của Convex cũng thu hẹp theo.
- **Rủi ro hợp đồng thông minh:** một lỗi trong Convex hoặc Curve, như vụ tấn công tháng 7/2023, có thể khiến người dùng mất tiền.
- **Khóa token:** vlCVX bị khóa 16 tuần, còn cvxCRV không thể đổi trực tiếp về CRV mà chỉ có thể bán theo giá thị trường.
- **Quản trị và pháp lý:** đội ngũ ẩn danh nắm quyền quản trị, và quy định về DeFi còn chưa rõ ràng ở nhiều nước.

## Ý nghĩa nếu bạn mua định kỳ

CVX là một ván cược vào một góc nhỏ của DeFi, và lịch sử của nó cho thấy một đợt bùng nổ nhanh rồi suy giảm kéo dài. Mua một số tiền cố định đều đặn giúp dàn trải giao dịch qua cả tháng tốt lẫn tháng xấu mà không cần đoán đáy — nhưng không loại bỏ rủi ro thua lỗ. Nhiều người chỉ giữ những token như thế này ở một phần nhỏ khoản tiết kiệm mà họ chấp nhận được nếu nó giảm mạnh. Kết quả trong quá khứ không đảm bảo lợi nhuận trong tương lai.

*Không phải lời khuyên đầu tư.*

## Nguồn

- [Convex Finance documentation (docs.convexfinance.com)](https://docs.convexfinance.com/)
- [What is Convex Finance? CVX and Curve booster guide (DEXTools, 2026)](https://www.dextools.io/news/what-is-convex-finance-cvx-curve-booster-defi-guide-2026)
- [Convex Finance price, market cap and all-time high (CoinGecko)](https://www.coingecko.com/en/coins/convex-finance)
