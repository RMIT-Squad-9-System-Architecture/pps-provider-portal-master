---
id: PLAN-M2-36
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-28
---
# 📝 S6-17 - Comment pps-booking-service#8

> [!abstract] TL;DR
> 1 comment, không có 🔴. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/06-pps-catalogue-service-pr-7|pps-catalogue-service-pr-7]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/08-pps-event-notification-service-pr-8|pps-event-notification-service-pr-8]]

| Mục | Nội dung |
|---|---|
| PR | [pps-booking-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/8), commit `f4a2c3b` |
| Domain | I05 Bookings |
| Trọng tâm | K2 đúng tầng, K5 JSON |
| Điểm ổn | So từng dòng code với `main`: chỉ khác một chỗ gọi tên record. Lỗi trùng version vẫn trả kèm booking mới nhất |
| Chưa kiểm | Không tự chạy test ở máy; dựa vào CI xanh (45/45 test). Chưa chạy trên server |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| RC-01 | Mô tả PR | K10 | ⚪ | Mô tả nói sẽ merge `main` vào Booking#7 rồi sửa conflict. Việc này đã xong bằng rebase | Sửa lại đoạn đó trong mô tả PR | Chưa đăng | Nháp |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/04-module-architecture|Module architecture]]
