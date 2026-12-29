---
id: PLAN-M2-17
tags: [planning, milestone-2, domain, pps]
domain: I07
status: Draft
created: 2026-12-21
updated: 2026-12-29
---
# PLAN-M2-17 - I07 Cấu hình và secret

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/06-rollout/00-index|06-rollout]]

## Biến môi trường

| Biến | Service | Giá trị | Cần cho | Trạng thái |
|---|---|---|---|---|
| `PP_PMS_RETURN_ORIGINS_SQUAD_10` | Booking (Máy 1 và Máy 2) | `https://roomscanner.itsb1n.id.vn` | S6-16: Booking chỉ nhận báo giá của khách Squad 10 khi `successUrl`, `cancelUrl` nằm ở địa chỉ này | ⬜ Chưa đặt trên server |

- Địa chỉ do Luong Chi Bach cung cấp ngày 29/12, chốt ở [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/05-pending-questions/02-closed-history|PQ-2901]].
- **Không có dấu `/` ở cuối.** Booking so khớp nguyên chuỗi `https://tên-miền`, thừa dấu `/` thì mọi báo giá của Squad 10 bị từ chối.
- Biến đã khai báo sẵn trong `compose.yaml` của Máy 1, Máy 2. Còn phải điền vào `ENV_M1`, `ENV_M2` rồi deploy lại Booking.

## Secret (chỉ ghi tên)

## Topic và ACL Kafka
