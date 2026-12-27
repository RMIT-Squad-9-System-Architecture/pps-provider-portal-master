---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, pps]
domain: I04
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# 🔀 PLAN-M2-14 - I04 Luồng end-to-end

> [!abstract] TL;DR
> Trạng thái gói nằm ở `catalogue_global`, phòng nằm ở hai shard. Hủy hoặc sửa gói được ghi một lần ở global, rồi áp dần xuống từng shard và chạy lại được.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/03-design/00-index|03-design]]

## Luồng màn

1. Lễ tân bấm "+", nhập tên và phần trăm, lưu gói.
2. Ở bảng phòng, chọn gói cho từng phòng hoặc "Không giảm giá".
3. Hết chương trình thì hủy gói. Gói biến khỏi mọi phòng đang dùng.

## Sequence FE → Gateway → service → DB/Redis/Kafka → CP/PMS

```mermaid
sequenceDiagram
    participant UI as Discounts
    participant C as Catalogue
    participant G as catalogue_global
    participant S as Shard VN, TH
    participant K as Kafka
    UI->>C: Hủy gói
    C->>G: Một transaction: CANCELLED và outbox
    C-->>UI: 200, gói đã hủy
    C->>G: Applier đọc outbox
    C->>S: Gỡ gói khỏi từng phòng, ghi outbox listing-changed
    S->>K: ListingChanged, discountPolicy null
    C->>G: Đánh dấu outbox đã xong
```

| Luồng | Thứ tự | Lỗi giữa chừng |
|---|---|---|
| Gán gói | Kiểm gói `ACTIVE` → ghi phòng và outbox ở shard → đọc lại gói ở global | Gói vừa bị hủy thì gỡ ngay và trả `409` |
| Hủy gói | Ghi `CANCELLED` và outbox ở global → gỡ khỏi phòng ở từng shard | Một shard chết thì outbox chưa xong, lần sau chạy lại |
| Sửa gói | Ghi gói và outbox ở global → phát lại `ListingChanged` cho phòng đang dùng | Như hủy |
| Quét bù | Định kỳ tìm phòng còn gán gói đã hủy và gỡ | Bắt ca gán chạy song song với hủy |

Nguồn: [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package|SM-06]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.4. Các luồng khác|D05 §5.4]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough#6. Gói giảm giá|D20 §6]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|PLAN-M2-08 I04]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package|SM-06]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough#6. Gói giảm giá|D20 §6]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.4. Các luồng khác|D05 §5.4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide#3.1. discount_package|ERD 3.1]]
