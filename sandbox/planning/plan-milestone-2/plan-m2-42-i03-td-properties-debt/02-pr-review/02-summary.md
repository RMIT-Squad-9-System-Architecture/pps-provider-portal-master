---
id: PLAN-M2-42
tags: [summary, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 📋 I03-TD - Tóm tắt review

> [!abstract] TL;DR
> Phần I03 có 10 comment. 1 🔴 (mất tin khi database tắt) **đã sửa**, 3 🟡 đã sửa, 6 ⚪ thì 5 đã sửa và 1 đã chốt giữ nguyên. Không còn comment nào chặn merge. **Bảng ở mục 1 là nơi duy nhất ghi trạng thái review.**

> [!warning] Ai viết ở folder này
> Theo AGENTS §3m chỉ reviewer được viết ở đây. Bản nháp này do Claude kiểm code và ghi ngày 30/12 **theo yêu cầu của Luong Chi Bach**. Luong Chi Bach là PIC nên không tự approve được: Tran Dinh Hai hoặc Tran Nhat Minh phải đọc lại và approve trên GitHub. Chưa comment nào được đăng lên GitHub.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/01-pr-list-and-merge-order|Danh sách PR]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/03-pps-catalogue-service-pr-9|pps-catalogue-service-pr-9]]

## 1. Bảng tóm tắt

Trạng thái: ⚪ Chưa review · 🟡 Đang review · 🔴 Yêu cầu sửa · 🟢 Approved · 🔵 Đã merge. Cột Đạt là số comment đã xử lý trên tổng số.

| # | PR | Trọng tâm | 🔴 | 🟡 | ⚪ | Đạt | Trạng thái |
|---|---|---|---|---|---|---|---|
| 1 | [pps-catalogue-service#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/9) | K1 lưu trữ phòng cách D, K3 khóa và outbox, K7 database tắt | 1 | 2 | 3 | 6/6 | 🟡 |
| 2 | [pps-search-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/10) | K1 mẫu `DeadLetter`, K4 không lộ nội dung tin, K7 database tắt | 0 | 1 | 2 | 3/3 | 🟡 |
| 3 | [pps-provider-client#11](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/11) | K1 chờ tối đa 30 giây, K5 mã lỗi mới, K8 test màn hình | 0 | 0 | 1 | 1/1 | 🟡 |
| 4 | [pps-deploy#33](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/33) | K10 công tắc xóa ảnh mặc định tắt | 0 | 0 | 0 | - | 🟡 |

## 2. Kết quả theo K1 → K10

| Khía cạnh | Kết quả |
|---|---|
| K1 Khớp spec | ✅ Khớp Design, D19, D20 §5, SM-05 và mẫu `DeadLetter`. Không đổi contract và ERD |
| K2 Kiến trúc | ✅ Đúng tầng L1, không service nào đọc database của service khác |
| K3 Dữ liệu | ✅ Khóa phòng và chi nhánh đúng thứ tự, outbox cùng giao dịch. V8 chỉ thêm index |
| K4 Bảo mật | ✅ Chủ sở hữu lấy từ token. Tin lỗi không chứa nội dung tin gốc |
| K5 API và sự kiện | ✅ Dấu `archiving` không ra Kafka. Mã `ROOM_ARCHIVING` chỉ dùng giữa web và Catalogue |
| K6 Clean code | ✅ I03-RC-09 đã chốt không tách |
| K7 Độ bền | ✅ I03-RC-01, I03-RC-07 và I03-RC-10 đã sửa; I03-RC-05 đã sửa |
| K8 Test | ✅ I03-RC-02 và I03-RC-03 đã thêm test |
| K9 Hiệu năng | ✅ Tìm tín hiệu mới nhất của phòng có index; các job dọn đọc theo trang |
| K10 Vận hành | ✅ I03-RC-06 đã sửa. Thứ tự merge bắt buộc: Booking trước Catalogue |

## 3. Đã kiểm thế nào

- Đọc mọi thay đổi so với `main` và phần code xung quanh, đối chiếu Design và bảng test của plan.
- Catalogue, ở máy: `KafkaConsumerConfigTests`, `DeadLettersTests`, `DirectoryCleanupServiceTests`, `PhotoCleanupServiceTests` và 7 test được chọn của `CatalogueApiTests` đều đạt. Các test còn lại chỉ chạy trên CI.
- Search, ở máy: `KafkaConsumerConfigTests` và `DeadLettersTests` đạt. `SearchFlowTests` chỉ chạy trên CI.
- Client, ở máy: `tsc`, lint và 213 test đạt.
- Thử bỏ phần sửa I03-RC-01, I03-RC-07, I03-RC-10 và bỏ khóa của I03-RC-03: test tương ứng đỏ đúng như mong đợi.
- I03-RC-01 được kiểm bằng cách giả lỗi trong test. Chưa thử tắt database thật.
- Phần sửa trong bảng do chính Claude viết, nên người duyệt cần đọc kỹ commit `9453897`, `59cb5d5`, `b9ffa9b`, `b7826c2` và `f274d62`.
- Hai agent riêng đã làm sau khi viết code: một agent nghĩ và viết test, một agent phản biện code và đối chiếu D05, D06, D19, D20, SM-05, SM-13. Agent phản biện tìm ra một lỗi 🔴 trong bản sửa đầu tiên: kết nối đứt giữa giao dịch thì tin bị bỏ ra sau 3 lần. Lỗi này đã sửa trước khi push và có test. Chưa thử với PostgreSQL hay Kafka bị đứt thật.

## 4. Bước tiếp theo

1. Không còn câu hỏi nào chờ trả lời.
2. Tran Dinh Hai hoặc Tran Nhat Minh đọc lại, đăng comment nếu cần và approve trên GitHub. Hỏi đáp ghi ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/01-qna-log|QnA Log]].

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/00-index|PR Review QnA]]
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
