---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, pps]
domain: I04
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# 🎯 PLAN-M2-14 - I04 Phạm vi và truy vết

> [!abstract] TL;DR
> Lễ tân tạo nhiều gói giảm giá cho khách Premium, gán tối đa một gói cho mỗi phòng, và hủy gói khi hết chương trình.
> Catalogue chỉ phát chính sách. Tính giá là việc của Booking ở Sprint 6.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/00-index|PLAN-M2-14]]

## Chuỗi truy vết US → AC → task → API → màn → service

| US | Điều kiện chấp nhận (AC) | Task | API, topic | Màn | Service |
|---|---|---|---|---|---|
| M2-05.7 | Tạo, sửa, hủy gói; tải lại trang vẫn còn | S5-39 [#284](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/284) | `GET`, `POST /discounts`, `PUT /discounts/{id}`, `POST /discounts/{id}/cancellation` | Discounts | Catalogue |
| M2-05.7 | Gán gói cho phòng thì phát chính sách | S5-40 [#285](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/285) | `GET /discounts/policies`, `PUT /discounts/policies/{roomId}`; `pp.catalogue.listing-changed` | Discounts, Room detail | Catalogue |

## Ngoài phạm vi

- Xét khách Premium và trừ tiền trong báo giá: Booking, M2-07.6, Sprint 6 (PP-DISCOUNT-S02).
- Mở lại gói đã hủy: [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package|SM-06]] không có bước này. Muốn dùng lại thì tạo gói mới.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|PLAN-M2-08 I04]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package|SM-06]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough#6. Gói giảm giá|D20 §6]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.4. Các luồng khác|D05 §5.4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide#3.1. discount_package|ERD 3.1]]
