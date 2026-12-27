---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, pps]
domain: I04
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# 🗄️ PLAN-M2-14 - I04 Dữ liệu

> [!abstract] TL;DR
> Gói nằm ở global vì một provider có thể có chi nhánh ở cả hai nước. Phòng chỉ giữ `discount_package_id`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/03-design/00-index|03-design]]

## Bảng và shard

| Bảng | Nơi | Ghi chú |
|---|---|---|
| `discount_package` | `catalogue_global` | Đúng cột của [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide#3.1. discount_package\|ERD 3.1]], gồm `status`, `cancelled_at`, `version` |
| `outbox_message` | `catalogue_global` | Báo cho applier trong service, không gửi ra Kafka (D05 §6.1) |
| `room_listing.discount_package_id` | Shard | Cột đã có từ S5-29 |

## Migration và index

- `global/V2__discount_packages.sql`: hai bảng trên, index theo `provider_id`.
- `shard/V5__discount_room_index.sql`: index theo `discount_package_id`.

## Dữ liệu seed

`owner.vn` hai gói (10%, 15%), `owner.th` một gói (12%), cùng tên với dữ liệu mock.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|PLAN-M2-08 I04]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package|SM-06]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough#6. Gói giảm giá|D20 §6]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.4. Các luồng khác|D05 §5.4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide#3.1. discount_package|ERD 3.1]]
