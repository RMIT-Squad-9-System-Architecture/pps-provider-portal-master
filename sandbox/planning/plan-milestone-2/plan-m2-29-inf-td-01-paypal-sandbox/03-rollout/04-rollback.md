---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-27
updated: 2026-12-27
---
# PLAN-M2-29 - INF-TD-01 - Rollback

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/00-index|Rollout]]

## Cách quay lại

### INF-TD-01 PayPal

| Tình huống | Làm |
|---|---|
| Key sai | Sửa `.secrets/paypal.env`, **xóa hai dòng `PAYPAL_*` trong `.secrets/env-m1` và `env-m2`** (nếu không script giữ giá trị cũ), cập nhật lại secret, deploy lại Booking |
| Muốn về giả lập | Để trống hai key trong `ENV_M1`, `ENV_M2`, deploy lại Booking |
| Bản Booking mới lỗi | GitHub Actions của `pps-deploy` → deploy → Run workflow, service `booking`, tag `sha-c61f83b` (bản trước) |

