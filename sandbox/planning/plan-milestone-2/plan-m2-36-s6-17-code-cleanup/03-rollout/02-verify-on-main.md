---
id: PLAN-M2-36
tags: [planning, milestone-2, sprint-6, deployment, testing, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-28
---
# ✅ S6-17 - Kiểm trên main

> [!abstract] TL;DR
> Refactor không đổi hành vi, nên mọi thứ phải **giống hệt trước khi merge**.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/01-merge-and-deploy|Merge và deploy]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/03-rollback|Rollback]]

## Mọi service

| # | Làm | Phải thấy |
|---|---|---|
| 1 | Mở Actions của `pps-deploy` | Run `deploy` xanh, có dòng `OK TAG_...=sha-...` |
| 2 | Xem log lúc khởi động | Không có dòng `ERROR` mới |

## Riêng từng service

| Service | Làm | Phải thấy |
|---|---|---|
| Event Notification | Xem log vài phút sau deploy | Vẫn nhận tin Kafka, không lỗi đọc tin |
| Rating | Mở màn Ratings | Điểm và nhận xét hiện như cũ |
| Search | Gửi thử theo [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/06-kafka-smoke-test\|Kafka smoke test của I03]] | Có câu trả lời, đủ trường |
| Catalogue | Mở màn Properties, Discounts; sửa thử một phòng mẫu | Danh sách, ảnh, giá hiện đủ; lưu được |
| Booking | Mở màn Bookings, xem chi tiết một booking | Khách, tiền, trạng thái hiện đủ |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/00-index|Testing Tasks T01 → T07]]
