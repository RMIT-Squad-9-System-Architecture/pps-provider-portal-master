---
id: PLAN-M2-36
tags: [planning, milestone-2, sprint-6, deployment, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-28
---
# ↩️ S6-17 - Rollback

> [!abstract] TL;DR
> Deploy lại tag cũ của đúng service bị lỗi. Không có migration nên quay lại không ảnh hưởng dữ liệu.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/02-verify-on-main|Kiểm trên main]]

Container mới không healthy thì script deploy **tự quay về** tag cũ. Chỉ làm tay khi service chạy được nhưng sai:

1. Mở `pps-deploy` → Actions → `deploy` → Run workflow.
2. Chọn service và nhập tag ở bảng dưới.
3. Revert PR trên `main`, nếu không lần merge sau lại đưa bản lỗi lên.

| Service | Chọn trong workflow | Tag trước refactor |
|---|---|---|
| Event Notification | `event-notification` | `sha-a633cc8` |
| Rating | `rating` | `sha-b693565` |
| Search | `search` | `sha-98c5683` |
| Catalogue | `catalogue` | `sha-2f8c5f4` |
| Booking | `booking` | `sha-c61f83b` |

Tag lấy theo `main` ngày 28/12. Có PR khác vào `main` trước thì dùng tag của lần deploy ngay trước đó.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/01-merge-and-deploy|Merge và deploy]]
