---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, pps]
domain: I04
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# ✅ PLAN-M2-14 - I04 Kiểm và DoD

> [!abstract] TL;DR
> Test của Discounts đều đạt, trong 51/51 của Catalogue, trên PostgreSQL và Kafka thật (Testcontainers). UI 199/199. Chưa kiểm trên `main`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/00-index|PLAN-M2-14]]

## Test case theo AC

| # | Kiểm | Task |
|---|---|---|
| 1 | Tạo gói, đọc lại vẫn còn; phần trăm 0, 100.01, ba số lẻ bị `400` | S5-39 |
| 2 | Gói của provider khác: `403` | S5-39 |
| 3 | Gán gói cho phòng VN và phòng TH, event có `discountPolicy` | S5-40 |
| 4 | Lọc theo gói ra đúng hai phòng; lọc `none` không ra hai phòng đó | S5-40 |
| 5 | Hủy gói: cả hai phòng hết gói, event có `discountPolicy` là `null` | S5-39 |
| 6 | Gói đã hủy: sửa, gán bị `409` | S5-39, S5-40 |
| 7 | Phòng còn sót gói đã hủy được quét bù gỡ | S5-40 |
| 8 | Một nước lỗi thì nước kia vẫn nhận thay đổi của gói; chỉ một bản service áp thay đổi mỗi lúc | S5-40 |

## Chạy local mock

`npm run dev`, vào Discounts: tạo, sửa, hủy gói, gán cho phòng.

## Kiểm trên môi trường thật

Sau khi Catalogue #4 và UI #9 lên `main`.

## Screen Acceptance

Màn 8 ở PLAN-M2-10.

## Definition of Done

DoD chung của PLAN-M2-08. Dòng "ngày kết thúc trước ngày bắt đầu bị `400`" của S5-39 không áp dụng, vì M1 không có ngày (PQ-1401).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|PLAN-M2-08 I04]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package|SM-06]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough#6. Gói giảm giá|D20 §6]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.4. Các luồng khác|D05 §5.4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide#3.1. discount_package|ERD 3.1]]
