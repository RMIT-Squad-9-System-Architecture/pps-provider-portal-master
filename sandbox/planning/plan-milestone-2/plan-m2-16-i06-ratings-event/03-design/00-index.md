---
id: PLAN-M2-16
tags: [moc, planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# 🧩 PLAN-M2-16 - I06 Design (Mục lục)

> [!abstract] TL;DR
> Design dự kiến của I06, theo cột "Đề xuất" ở Câu hỏi mở. Chốt khác thì sửa ở đây trước khi code.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index|PLAN-M2-16]]

## Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/01-flows\|Luồng]] | Đường đi của một thao tác, từ màn tới Kafka |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/02-api-and-events\|API và sự kiện]] | Endpoint, mã lỗi, topic, contract |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/03-data\|Dữ liệu]] | Bảng, shard, migration, seed |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/04-security-and-edge\|Bảo mật và edge]] | Danh tính, quyền sở hữu, lỗi hạ tầng |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/05-frontend\|Frontend]] | Màn, việc phải sửa khi nối API |

## Design Source

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/07-rating-service-field-guide|D04 Rating fields]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/08-event-notification-service-field-guide|D04 Event fields]]: bảng và cột
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State machines]]: SM-12 hỏi rating, SM-13 lịch sự kiện
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Service Decomposition]] R4: hỏi summaries mỗi 10 phút
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] §4.1, §4.2: thời gian chờ, gửi lại; [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]
- [[design-rationales/integration-design-rationales/05-event-favorite-withdrawal-reschedule-rationale|Rationale tích hợp 05]]: khách bỏ yêu thích, đổi ngày
- Contract với CP: `cp-provided/01-ratings-reviews.md`, `cp-provided/03-regional-event-topics.md`, `pp-provided/03-event-suggestions.md`

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index|PLAN-M2-16]]
