---
id: PLAN-M2-44
tags: [summary, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 📋 I05-TD - Tóm tắt review

> [!abstract] TL;DR
> Booking#14 có 6 comment. 1 🔴 (mất tin khi database tắt) **đã sửa**, 2 🟡 đã sửa, 3 ⚪ đã sửa. Không còn comment nào chặn merge. **Bảng ở mục 1 là nơi duy nhất ghi trạng thái review.**

> [!warning] Ai viết ở folder này
> Theo AGENTS §3m chỉ reviewer được viết ở đây. Bản nháp này do Claude kiểm code và ghi ngày 30/12 **theo yêu cầu của Luong Chi Bach**. Luong Chi Bach là PIC nên không tự approve được: Tran Dinh Hai hoặc Tran Nhat Minh phải đọc lại và approve trên GitHub. Chưa comment nào được đăng lên GitHub.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/02-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/02-pr-review/01-pr-list-and-merge-order|Danh sách PR]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/02-pr-review/03-pps-booking-service-pr-14|pps-booking-service-pr-14]]

## 1. Bảng tóm tắt

Trạng thái: ⚪ Chưa review · 🟡 Đang review · 🔴 Yêu cầu sửa · 🟢 Approved · 🔵 Đã merge. Cột Đạt là số comment đã xử lý trên tổng số.

| # | PR | Trọng tâm | 🔴 | 🟡 | ⚪ | Đạt | Trạng thái |
|---|---|---|---|---|---|---|---|
| 1 | [pps-booking-service#14](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/14) | K1 contract §8.3, K3 đặt phòng cùng lúc đóng phòng, K7 database tắt | 1 | 2 | 3 | 6/6 | 🟡 |

## 2. Kết quả theo K1 → K10

| Khía cạnh | Kết quả |
|---|---|
| K1 Khớp spec | ✅ Khớp Design, contract §8.3 và SM-05. Không đổi contract và ERD |
| K2 Kiến trúc | ✅ Đúng tầng L1 |
| K3 Dữ liệu | ✅ Báo giá và câu trả lời ghi cùng một giao dịch; đặt phòng và đóng phòng dùng chung một khóa. Không có migration |
| K4 Bảo mật | ✅ Tin lỗi không chứa nội dung tin gốc. Không có secret |
| K5 API và sự kiện | ✅ CP gửi lại cùng `correlationId` thì nhận đúng câu trả lời cũ |
| K6 Clean code | ✅ Không có góp ý riêng. Bốn bản `DeadLetters` giống nhau: xem I03-RC-09 |
| K7 Độ bền | ✅ I05-RC-01 và I05-RC-05 đã sửa |
| K8 Test | ✅ I05-RC-02 và I05-RC-03 đã thêm test |
| K9 Hiệu năng | ✅ I05-RC-06 đã sửa: job dọn chạy mỗi ngày một lần |
| K10 Vận hành | ✅ Phải merge trước Catalogue#9 |

## 3. Đã kiểm thế nào

- Đọc mọi thay đổi so với `main` và phần code xung quanh, đối chiếu Design và bảng test của plan.
- Ở máy: `QuoteRequestTests` (10 test, PostgreSQL và Kafka thật trong container), `KafkaConsumerConfigTests` và `DeadLettersTests` đạt. Các test còn lại chỉ chạy trên CI.
- Thử bỏ phần sửa I05-RC-01 và bỏ khóa của I05-RC-02: test tương ứng đỏ đúng như mong đợi.
- I05-RC-01 được kiểm bằng cách giả lỗi trong test. Chưa thử tắt database thật.
- Hai giới hạn đã biết và chấp nhận: Booking không lưu câu từ chối của phòng không tồn tại, vì không biết phòng thuộc shard nào; Booking không phát hiện được một `correlationId` dùng lại cho phòng ở nước khác.
- Phần sửa trong bảng do chính Claude viết, nên người duyệt cần đọc kỹ commit `8083c0f`, `fb77dfc` và `5e6b6be`.
- Hai agent riêng đã làm sau khi viết code: một agent nghĩ và viết test, một agent phản biện code và đối chiếu D05, D06, D19, D20, SM-05, SM-13. Agent phản biện tìm ra một lỗi 🔴 trong bản sửa đầu tiên: kết nối đứt giữa giao dịch thì tin bị bỏ ra sau 3 lần. Lỗi này đã sửa trước khi push và có test. Chưa thử với PostgreSQL hay Kafka bị đứt thật.

## 4. Bước tiếp theo

1. Không còn câu hỏi nào chờ trả lời.
2. Tran Dinh Hai hoặc Tran Nhat Minh đọc lại, đăng comment nếu cần và approve trên GitHub. Hỏi đáp ghi ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-44-i05-td-bookings-debt/01-pr-review-qna/01-qna-log|QnA Log]].

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-44-i05-td-bookings-debt/01-pr-review-qna/00-index|PR Review QnA]]
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
