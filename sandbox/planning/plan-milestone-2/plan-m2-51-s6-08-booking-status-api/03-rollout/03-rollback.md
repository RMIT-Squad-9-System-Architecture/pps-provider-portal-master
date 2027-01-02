---
id: PLAN-M2-51
tags: [planning, milestone-2, sprint-6, booking, pps]
domain: I05
status: Draft
created: 2027-01-02
updated: 2027-01-02
---
# ↩️ PLAN-M2-51 - S6-08 - Rollback

> [!abstract] TL;DR
> Deploy lại tag cũ. Không phải sửa database.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/03-rollout/02-verify-on-main|Kiểm trên main]]

- [ ] GitHub Actions của `pps-deploy` → deploy → Run workflow, chọn Booking và tag đã ghi ở R3
- [ ] Báo CP là API tạm dừng

Sau khi quay lại, CP nhận `404` như hiện nay. Tin báo qua Kafka vẫn chạy bình thường.
