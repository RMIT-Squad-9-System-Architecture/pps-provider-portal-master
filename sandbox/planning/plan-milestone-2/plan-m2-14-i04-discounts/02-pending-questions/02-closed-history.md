---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, pps]
domain: I04
status: In Progress
created: 2026-12-21
updated: 2027-01-02
---
# 📜 PLAN-M2-14 - I04 Lịch sử đã chốt

> [!abstract] TL;DR
> Các câu đều trả lời theo spec M1 và contract.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/02-pending-questions/00-index|02-pending-questions]]

## Đã chốt

| ID | Câu hỏi | Chốt | Ngày | Căn cứ |
|---|---|---|---|---|
| PQ-1401 | Gói có ngày bắt đầu, kết thúc không? | Không, hiệu lực tới khi hủy | 2026-12-22 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package\|SM-06]], PP-DISCOUNT-S01 |
| PQ-1402 | Phần trăm tối đa bao nhiêu? | **Web: số nguyên từ 1 đến 99** (đổi 2027-01-02, [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/04-pending-questions/02-closed-history\|PQ-5001, PQ-5002]]). API giữ như chốt lần đầu: tối đa 100, hai số lẻ | 2026-12-22, đổi 2027-01-02 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package\|SM-06]] T1, contract `DiscountPolicy` |
| PQ-1403 | Sửa gói có đổi giá booking cũ không? | Không, chỉ báo giá mới | 2026-12-22 | Contract PP-API-06 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|PLAN-M2-08 I04]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package|SM-06]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough#6. Gói giảm giá|D20 §6]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.4. Các luồng khác|D05 §5.4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide#3.1. discount_package|ERD 3.1]]
