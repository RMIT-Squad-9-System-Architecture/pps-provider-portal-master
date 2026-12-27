---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, pps]
domain: I04
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🛠️ PLAN-M2-14 - I04 Triển khai

> [!abstract] TL;DR
> Đã code xong. Hai repo, dùng lại nhánh và PR đang mở.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/00-index|PLAN-M2-14]]

## Việc theo lớp BE / FE / infra

| Lớp | Việc |
|---|---|
| BE Catalogue | Migration, `DiscountController`, `DiscountRepository`, event, seed. `DiscountService` giữ mọi nghiệp vụ: gói, gán phòng, áp thay đổi, quét bù. `DiscountApplier` (`worker`) chỉ hẹn giờ gọi service, như D20 |
| FE | Bỏ ngày, thêm hủy gói, nhãn 3 thứ tiếng, sửa mock |
| Infra | Không có |

## Branch và PR

| Repo | Nhánh | PR |
|---|---|---|
| `pps-catalogue-service` | `feature/hai/s5-28-branches-rooms-seed` | #4 |
| `pps-provider-client` | `fix/hai/s5-29-price-usd` | #9 |

## Thứ tự làm và phụ thuộc

S5-39 → S5-40. Không chờ ai. S5-09 đã có trên `main`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|PLAN-M2-08 I04]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package|SM-06]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough#6. Gói giảm giá|D20 §6]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.4. Các luồng khác|D05 §5.4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide#3.1. discount_package|ERD 3.1]]
