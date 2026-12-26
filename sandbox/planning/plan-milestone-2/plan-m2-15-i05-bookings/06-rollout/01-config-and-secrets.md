---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-26
---
# 🔧 PLAN-M2-15 - I05 Cấu hình và secret

> [!abstract] TL;DR
> Booking chạy hai bản (Máy 1, Máy 2), nên secret mới phải có ở cả hai máy.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/06-rollout/00-index|06-rollout]]

## Biến môi trường

| Biến | Giá trị |
|---|---|
| `PP_DB_BOOKING_VN_URL`, `_USERNAME`, `_MIGRATION_USERNAME` (và `TH`) | Đặt sẵn trong `compose.yaml` của Máy 1, Máy 2 |
| `PPS_SEED_ENABLED` | `true` chỉ ở Máy 1 |
| `JWE_ENC_KEYS`, `JWT_VERIFY_PUBLIC_KEYS` | Đã có sẵn từ I01. Thiếu thì service không khởi động |

## Secret (chỉ ghi tên)

`PP_DB_BOOKING_VN_APP_PASSWORD`, `PP_DB_BOOKING_VN_MIGRATION_PASSWORD`, `PP_DB_BOOKING_TH_APP_PASSWORD`, `PP_DB_BOOKING_TH_MIGRATION_PASSWORD`: đã sinh cho Máy 6, cần thêm vào `ENV_M1` và `ENV_M2`.

## Topic và ACL Kafka

Thêm vào `topics.txt`: `rs.booking.quote.request`, `rs.booking.create.request`, `rs.booking.cancel.request`, `rs.booking.eligibility.request` (không có `.dlt`, PQ-1501); `pp.booking.inventory-changed` và `.dlt`. Topic `.response` và `rs.booking.outcome` do CP tạo. `pp.account.provider-changed` do I01 thêm. ACL: TD-06.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/13-guide-s10-kafka-topics|Guide S10 Topic Kafka]]
