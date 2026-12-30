---
id: PLAN-M2-45
tags: [summary, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 📋 I06-TD - Tóm tắt review

> [!abstract] TL;DR
> Phần I06 có 3 comment, không có 🔴. 1 🟡 đã sửa, 2 ⚪ đã sửa. Không còn comment nào chặn merge. **Bảng ở mục 1 là nơi duy nhất ghi trạng thái review.**

> [!warning] Ai viết ở folder này
> Theo AGENTS §3m chỉ reviewer được viết ở đây. Bản nháp này do Claude kiểm code và ghi ngày 30/12 **theo yêu cầu của Luong Chi Bach**. Luong Chi Bach là PIC nên không tự approve được: Tran Dinh Hai hoặc Tran Nhat Minh phải đọc lại và approve trên GitHub. Chưa comment nào được đăng lên GitHub.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/02-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/02-pr-review/01-pr-list-and-merge-order|Danh sách PR]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/02-pr-review/03-pps-event-notification-service-pr-10|pps-event-notification-service-pr-10]]

## 1. Bảng tóm tắt

Trạng thái: ⚪ Chưa review · 🟡 Đang review · 🔴 Yêu cầu sửa · 🟢 Approved · 🔵 Đã merge. Cột Đạt là số comment đã xử lý trên tổng số.

| # | PR | Trọng tâm | 🔴 | 🟡 | ⚪ | Đạt | Trạng thái |
|---|---|---|---|---|---|---|---|
| 1 | [pps-event-notification-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/10) | K1 mẫu `DeadLetter`, K5 giữ nguyên `rs.event.favorite.dlt` của contract | 0 | 1 | 2 | 3/3 | 🟡 |
| 2 | [pps-deploy#33](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/33) | K1 SM-13 T11, K3 chọn đúng yêu thích, K10 xem trước rồi mới đổi | 0 | 0 | 0 | - | 🟡 |
| 3 | [pps-rating-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/10) | K7 lỗi dữ liệu không chặn partition | 0 | 0 | 0 | - | 🟡 |

## 2. Kết quả theo K1 → K10

| Khía cạnh | Kết quả |
|---|---|
| K1 Khớp spec | ✅ Khớp Design, D06 §5.5, SM-13 T11 và contract PP-API-12 |
| K2 Kiến trúc | ✅ Đúng tầng L1. Script chỉ đụng database `event_notification` |
| K3 Dữ liệu | ✅ Mỗi yêu thích nhận đúng một gợi ý, kể cả khi chạy script nhiều lần. Không có migration |
| K4 Bảo mật | ✅ Tin lỗi nội bộ không chứa nội dung tin gốc. Không có secret hay địa chỉ server trong script |
| K5 API và sự kiện | ✅ `rs.event.favorite.dlt` giữ nguyên mẫu của contract |
| K6 Clean code | ✅ Không có góp ý riêng. Bốn bản `DeadLetters` giống nhau: xem I03-RC-09 |
| K7 Độ bền | ✅ I06-RC-03 đã sửa ở Event và Rating |
| K8 Test | ✅ I06-RC-01 đã thêm test |
| K9 Hiệu năng | Không áp dụng: PR không thêm câu SQL nào chạy thường xuyên |
| K10 Vận hành | ✅ Chỉ chạy script khi Search đã chạy lại |

## 3. Đã kiểm thế nào

- Đọc mọi thay đổi so với `main` và phần code xung quanh, đối chiếu Design và bảng test của plan.
- Event Notification, ở máy: 2 test của `EventFlowTests` (vòng chạy lại, tin sai mẫu) và `DeadLettersTests` đạt. Các test còn lại chỉ chạy trên CI.
- `pps-deploy`, ở máy: `scripts-smoke.sh` (13 mục), `replay-favorites-test.sh` với PostgreSQL trong container, và shellcheck cho ba file script liên quan đều đạt.
- Test I06-RC-01 chép lại câu SQL của script, không gọi script. Ai đổi câu SQL trong script thì phải đổi cả test.
- Test I06-RC-01 do chính Claude viết, nên người duyệt cần đọc kỹ commit `331607a`, `bb81aac` và Rating `aa16e99`.
- Hai agent riêng đã làm sau khi viết code: một agent nghĩ và viết test, một agent phản biện code và đối chiếu D05, D06, D19, D20, SM-05, SM-13. Agent phản biện tìm ra một lỗi 🔴 trong bản sửa đầu tiên: kết nối đứt giữa giao dịch thì tin bị bỏ ra sau 3 lần. Lỗi này đã sửa trước khi push và có test. Chưa thử với PostgreSQL hay Kafka bị đứt thật.

## 4. Bước tiếp theo

1. Không còn câu hỏi nào chờ trả lời.
2. Tran Dinh Hai hoặc Tran Nhat Minh đọc lại, đăng comment nếu cần và approve trên GitHub. Hỏi đáp ghi ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-45-i06-td-ratings-event-debt/01-pr-review-qna/01-qna-log|QnA Log]].

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-45-i06-td-ratings-event-debt/01-pr-review-qna/00-index|PR Review QnA]]
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
