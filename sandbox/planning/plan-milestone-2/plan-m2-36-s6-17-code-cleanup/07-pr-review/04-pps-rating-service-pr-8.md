---
id: PLAN-M2-36
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-28
---
# 📝 S6-17 - Comment pps-rating-service#8

> [!abstract] TL;DR
> Không có comment riêng. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/03-pps-event-notification-service-pr-7|pps-event-notification-service-pr-7]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/05-pps-search-service-pr-7|pps-search-service-pr-7]]

| Mục | Nội dung |
|---|---|
| PR | [pps-rating-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/8), commit `179b575` |
| Domain | I06 Ratings |
| Trọng tâm | K2 đúng tầng, K5 JSON |
| Điểm ổn | So từng dòng code với `main`: chỉ khác một chỗ gọi tên record. JSON giữ nguyên; `Comment` sang `domain/model` là đúng, vì `dto` không còn phụ thuộc `repository` |
| Chưa kiểm | Không tự chạy test ở máy; dựa vào CI xanh (24/24 test). Chưa chạy trên server |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| - | - | - | - | Không có comment riêng, xem comment chung | - | - | - |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/04-module-architecture|Module architecture]]
