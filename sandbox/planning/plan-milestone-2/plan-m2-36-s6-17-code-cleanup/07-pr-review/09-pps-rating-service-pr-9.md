---
id: PLAN-M2-36
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-28
---
# 📝 S6-17 - Comment pps-rating-service#9

> [!abstract] TL;DR
> 1 comment, không có 🔴. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/08-pps-event-notification-service-pr-8|pps-event-notification-service-pr-8]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/10-pps-search-service-pr-8|pps-search-service-pr-8]]

| Mục | Nội dung |
|---|---|
| PR | [pps-rating-service#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/9), commit `3cd5ad7` |
| Domain | I06 Ratings |
| Trọng tâm | K2 relay không gọi `service`, K3 outbox cùng transaction, K4 cột sắp xếp |
| Điểm ổn | `SummaryEvents` giữ nguyên nội dung tin và vẫn ghi outbox trong transaction của người gọi. Tên cột sắp xếp chọn bằng `switch`, không ghép chuỗi từ web |
| Chưa kiểm | Không tự chạy test ở máy; dựa vào CI xanh (31/31 test). Chưa chạy trên server |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| RC-01 | `RatingService.java:57` | K2 | ⚪ | `RatingService` trả thẳng record của `dto/response`, còn Booking và Catalogue trả `domain` rồi controller mới đổi sang `dto` | Giữ nguyên lúc này: đúng quy tắc S6-17 và không sai L1. Chỉ đổi khi có thêm nơi khác dùng service này | Chưa đăng | Nháp |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/04-module-architecture|Module architecture]]
