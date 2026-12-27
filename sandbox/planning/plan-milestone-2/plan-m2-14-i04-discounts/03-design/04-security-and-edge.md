---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, pps]
domain: I04
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# 🔐 PLAN-M2-14 - I04 Bảo mật và edge

> [!abstract] TL;DR
> Chủ sở hữu lấy từ security context. Gói của provider khác trả `403`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/03-design/00-index|03-design]]

## Auth và phân quyền

Lễ tân dùng tài khoản provider. Mọi lệnh kiểm `provider_id` của cả gói và phòng.

## Rate limit và ACL

Theo route `/discounts/**` có sẵn ở SDD 01, không thêm gì.

## Timeout, retry, fail-closed

- Mỗi câu SQL tối đa 1 giây. Global chết thì không tạo, sửa, gán được gói (D20 §8).
- Danh sách phòng cần cả hai shard; một shard chết thì trả `503`, không trả thiếu mà không báo.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|PLAN-M2-08 I04]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package|SM-06]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough#6. Gói giảm giá|D20 §6]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.4. Các luồng khác|D05 §5.4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide#3.1. discount_package|ERD 3.1]]
