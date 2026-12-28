---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-27
updated: 2026-12-28
---
# PLAN-M2-29 - INF-TD-01 - Rollback

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/00-index|Rollout]]

## Cách quay lại

### INF-TD-01 PayPal

| Tình huống | Làm |
|---|---|
| Key sai | Sửa `.secrets/paypal.env`, **xóa hai dòng `PAYPAL_*` trong `.secrets/env-m1` và `env-m2`** (nếu không script giữ giá trị cũ), cập nhật lại secret, deploy lại Booking |
| Muốn tạm ngừng hoàn tiền | Để trống hai key trong `ENV_M1`, `ENV_M2`, deploy lại Booking. Các khoản hoàn **nằm chờ**, có key lại thì tự hoàn. Không còn chế độ giả lập trên server |
| Bản Booking mới lỗi | GitHub Actions của `pps-deploy` → deploy → Run workflow, service `booking`, tag của lần deploy Booking#8 (đã ghi ở bước deploy). `sha-c61f83b` là bản trước cả Booking#8. **Cẩn thận:** hai bản cũ này dùng PayPal giả, nên khoản nào đang chờ sẽ bị ghi "đã hoàn tiền" mà khách không nhận được. Kiểm bảng `payment_operation` không còn dòng `REQUESTED`, `UNKNOWN` rồi mới quay lại |
| Booking#10 lỗi | Deploy lại tag của lần deploy Booking#9. Bản đó không biết bảng `owner_payment`, nên khoản hoàn cho khách squad khác **nằm chờ**, không mất. Trước khi quay lại, xem bảng này còn dòng `REFUND_PENDING` không |

