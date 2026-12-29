---
id: PLAN-M2-36
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-28
---
# 📝 S6-17 - Comment pps-event-notification-service#8

> [!abstract] TL;DR
> 1 comment, không có 🔴. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/07-pps-booking-service-pr-8|pps-booking-service-pr-8]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/09-pps-rating-service-pr-9|pps-rating-service-pr-9]]

| Mục | Nội dung |
|---|---|
| PR | [pps-event-notification-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/8), commit `652beef` |
| Domain | I06 Event |
| Trọng tâm | K2 `messaging` không gọi `service`, K5 tên topic |
| Điểm ổn | Hai tên topic giữ nguyên giá trị. Không còn vòng phụ thuộc giữa `service` và `messaging` |
| Chưa kiểm | Không tự chạy test ở máy; dựa vào CI xanh (20/20 test). Chưa chạy trên server |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| RC-01 | `SuggestionService.java:33`, `TopProvidersListener.java:30` | K6 | ⚪ | Topic nhận câu trả lời của Search còn nằm trong service, trong khi hai topic kia đã ở `messaging/Topics` | Chuyển `ANSWER_TOPIC` sang `Topics` để tra tên topic ở một chỗ | Chưa đăng | Nháp |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/04-module-architecture|Module architecture]]
