---
id: PLAN-M2-50
tags: [planning, milestone-2, sprint-6, booking, pps]
domain: I05
status: Draft
created: 2027-01-02
updated: 2027-01-02
---
# ↩️ PLAN-M2-50 - S6-07 - Rollback

> [!abstract] TL;DR
> Deploy lại tag cũ. Không phải sửa database.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/03-rollout/02-verify-on-main|Kiểm trên main]]

- [ ] GitHub Actions của `pps-deploy` → deploy → Run workflow, chọn service cần quay lại (Booking hoặc web) và tag đã ghi ở R3

| Dữ liệu | Sau khi quay lại |
|---|---|
| Booking đã giảm giá | Giữ nguyên số tiền, hoàn tiền vẫn đúng. CP không thấy chi tiết gói giảm nữa |
| Báo giá đã giảm, chưa đặt | Vẫn đặt được với giá đã giảm trong 15 phút |
| Báo giá mới | Quay về giá đủ |
