---
tags: [forum-qna, pms, ultra-hd, assessment, rating, payment, interpretation, pps]
aliases: [Discussion 11 Interpretation]
---
# 🧭 Discussion 11 - Cách hiểu đã chốt và tác động

> [!abstract] Tóm tắt
> Giảng viên đã trả lời nên đây là **requirement** (AGENTS.md §3e). PMS "Ultra HD" là một phần của Ultimo và **phải làm thật với squad khác**: mock không được tính cho PMS. Rating và review phải hiển thị sang khách của nền tảng partner. Thanh toán cho booking liên hệ sinh thái là bài toán nhóm tự đề xuất rồi thảo luận với giảng viên.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-11/00-index|🏠 Discussion 11]] · ← Prev [[assignment-requirements/forum-qna/discussion-11/02-answers|Answers]]

## 1. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu | Căn cứ (nguyên văn) | Requirement |
|---|---|---|---|---|
| 1 | Ultra HD | Ultra HD **không** phải cấp riêng ngoài Ultimo; PMS Ultra HD nằm trong yêu cầu Ultimo | *"The PMS "Ultra HD" is still a part of the Ultimo requirement"* | BE-U09, DEP-U05, PP-PMS-S02 |
| 2 | Chấm khi hai team khác cấp | Mỗi team chấm theo kiến trúc, tính năng và tích hợp của mình; hai team khác kiểu kiến trúc vẫn giao tiếp qua Kafka hoặc REST | *"graded based on their architecture, feature, and integration implementation"* | INT-U01…U03 |
| 3 | PMS phải liên squad | PMS **phải làm với squad khác** (đàm phán, thiết kế chung). Mock system **không** được tính cho PMS; mock chỉ là yêu cầu tích hợp Simplex áp cho các tính năng khác | *"the PMS must be done with another Squad"*; *"Mock system is a Simplex integration requirement ... not the PMS"* | PP-PMS-S01/S02, BE-U09 |
| 4 | Trách nhiệm của CP | CP phải hiển thị provider và phòng lấy từ PP của squad partner qua PMS | *"CP is required to show the Providers and Rooms from the PMS partner"* | PMS (CP side) |
| 5 | Team không tham gia PMS | Team nào cũng có thể không làm PMS; việc đó **không** ảnh hưởng điểm của team kia hay squad partner. Nếu CP squad mình không tham gia, PP mình vẫn cung cấp phòng và xử lý booking từ squad partner | *"any team can decide to not work on the PMS, and that does not affect the other team or collaborated squad"* | PP-PMS-S01/S02 |
| 6 | Gói 200 USD | 200 USD là phí provider tham gia PMS (khớp Forum D03) | *"The 200 USD is for a Provider to join the PMS"* | PP-PMS-S02 |
| 7 | Rating và review | Muốn điểm tối đa, rating và review của phòng chia sẻ phải **hiển thị cho khách của nền tảng partner** | *"the ratings and reviews must be displayed to the customers of another platform as well"* | SRS Introduction, PMS |
| 8 | Thanh toán liên nền tảng | Là yêu cầu Ultra HD; giảng viên không gợi ý. Nhóm phải phân tích, đề xuất hướng (bên thu tiền, escrow, refund) rồi thảo luận | *"you should analyze the problem, propose a direction, and then we can discuss"* | PP-MONEY-M01/M02/U01 |
| 9 | Tên nền tảng | "WorldTravel" trên Canvas là lỗi đã sửa; tiếp tục theo RoomScanner | *"It is corrected"* | — |

> [!warning] Thay thế một phần Forum D02
> Forum D02 cho dùng **mock application** khi partner trễ. Với **PMS**, câu trả lời mới hơn ở đây thắng (AGENTS.md §3e.2): mock không được tính cho PMS. Mock vẫn dùng được cho các tích hợp khác.

## 2. Tác động

| Tài liệu / việc | Tác động | Mức |
|---|---|---|
| D11 PMS Integration, PMS contract với squad partner | Bỏ phương án dựa vào mock cho PMS; cần squad partner thật và contract thật | 🔴 Cao |
| Rating & review | Thêm luồng chia sẻ rating/review của phòng PMS sang nền tảng partner (contract, API hoặc Kafka) | 🔴 Cao |
| Thanh toán, escrow cho booking liên squad | Viết đề xuất hướng thiết kế (ai thu tiền, giữ escrow, hoàn tiền) để thảo luận với giảng viên | 🟡 Trung bình |
| Kế hoạch M2 | Mock app chỉ còn cho các tích hợp ngoài PMS | 🟡 Trung bình |
| Report M1 | Ghi PMS là phần Ultimo làm cùng squad khác, trích `Forum D11` | 🟢 Thấp |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Discussion 02 Interpretation]]
- [[assignment-requirements/forum-qna/discussion-03/03-interpretation|Discussion 03 Interpretation]]
- [[assignment-requirements/forum-qna/discussion-05/03-interpretation|Discussion 05 Interpretation]]
