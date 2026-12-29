---
id: PLAN-M2-36
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-28
---
# 📝 S6-17 - Comment pps-search-service#8

> [!abstract] TL;DR
> 1 comment, không có 🔴. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/09-pps-rating-service-pr-9|pps-rating-service-pr-9]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/11-pps-catalogue-service-pr-8|pps-catalogue-service-pr-8]]

| Mục | Nội dung |
|---|---|
| PR | [pps-search-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/8), commit `efef018` |
| Domain | I03 Search |
| Trọng tâm | K2 listener chỉ gọi `service`, K3 ghi theo shard |
| Điểm ổn | Phần ghi dữ liệu chuyển nguyên vẹn sang `SearchProjectionService`, vẫn trong transaction của shard. Hai consumer group giữ nguyên tên |
| Chưa kiểm | Không tự chạy test ở máy; dựa vào CI xanh (31/31 test). Chưa chạy trên server |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| RC-01 | `messaging/package-info.java:2` | K6 | ⚪ | Mô tả nói thư mục này gửi outbox, nhưng Search không có Outbox Relay: hàng chờ của Search do `indexing` xử lý | Sửa mô tả: chỉ gửi tin và giữ tin hỏng | Chưa đăng | Nháp |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/04-module-architecture|Module architecture]]
