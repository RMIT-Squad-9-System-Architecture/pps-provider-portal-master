---
id: PLAN-M2-13
tags: [moc, planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🧩 PLAN-M2-13 - I03 Design (Mục lục)

> [!abstract] TL;DR
> Design của I03. Mô tả code đã viết của cả Catalogue và Search.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/00-index|PLAN-M2-13]]

## Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/01-flows\|Luồng]] | Đường đi của một thao tác, từ màn tới Kafka |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/02-api-and-events\|API và sự kiện]] | Endpoint, mã lỗi, topic, contract |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/03-data\|Dữ liệu]] | Bảng, shard, migration, seed |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/04-security-and-edge\|Bảo mật và edge]] | Danh tính, quyền sở hữu, lỗi hạ tầng |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/05-frontend\|Frontend]] | Màn, việc phải sửa khi nối API |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/06-outbox-relay\|Outbox relay]] | Cách gửi outbox, chung cho Catalogue, Booking, Rating, Event |

## Design Source

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough|D20 Catalogue]]: component và luồng của Catalogue
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide|D04 Catalogue fields]]: bảng và cột
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]] §4, §5.4, §6: shard, thứ tự ghi, outbox
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]], [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]: topic, envelope, phiên bản
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image Flow]]: ảnh (S5-32)

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/00-index|PLAN-M2-13]]
