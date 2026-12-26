---
id: PLAN-M2-15
tags: [moc, planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-21
---
# 🧩 PLAN-M2-15 - I05 Design (Mục lục)

> [!abstract] TL;DR
> Design của I05, mô tả code đã viết.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/00-index|PLAN-M2-15]]

## Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/01-flows\|Luồng]] | Đường đi của một thao tác, từ màn tới Kafka |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/02-api-and-events\|API và sự kiện]] | Endpoint, mã lỗi, topic, contract |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/03-data\|Dữ liệu]] | Bảng, shard, migration, seed |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/04-security-and-edge\|Bảo mật và edge]] | Danh tính, quyền sở hữu, lỗi hạ tầng |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/05-frontend\|Frontend]] | Màn, việc phải sửa khi nối API |

## Design Source

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]]: component và luồng
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-field-guide|D04 Booking fields]]: bảng và cột
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State machines]]: SM-07 tồn kho, SM-08 booking, SM-09 escrow, SM-11 trạng thái tiền
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]] §4, §5.3; [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] §4 → §6; [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]
- Contract với CP: `pp-provided/02-booking-payment.md` (PP-API-06, 07, 10, 11)

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/00-index|PLAN-M2-15]]
