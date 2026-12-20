---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, backlog, cp-integration, pps]
aliases: [Sprint 5 Backlog không màn, PLAN-M2-08 Non-screen Backlog]
status: Draft
created: 2026-12-20
updated: 2026-12-20
---
# 🛰️ Backlog không màn (phục vụ CP và nền tảng)

> [!abstract] TL;DR
> Việc backend không gắn với màn nào: chủ yếu phục vụ CP và Shared PMS qua Kafka, partner key. Xếp theo Epic, PIC điền sau. Đụng code của domain khác thì hai người tự trao đổi và rebase.
> **Sprint 5: 10 task · 28 h** · phần còn lại chờ xếp sprint

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|Screen Domains]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/04-github-backlog|GitHub Backlog]]

## 1. Bản đồ

```mermaid
flowchart LR
    CP["Customer Portal"] -- "partner key" --> GW["Gateway S5-46"]
    CP -- "Kafka request" --> SE["Search<br/>S5-47 → S5-50"]
    CP -- "Kafka booking" --> BK["Booking S5-51"]
    CP -- "rs.event.favorite" --> EV["Event Notification<br/>S5-53, S5-54"]
    RT["Rating S5-52"] -- "summary" --> SE
    SE -- "top 2" --> EV
    EV -- "rs.event.notification" --> CP
    style CP fill:#1F618D,stroke:#154360,color:#ffffff
    style SE fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 2. Sprint 5

| ID | Việc | Epic | US | Deadline | Giờ | PIC |
|---|---|---|---|---|---|---|
| S5-46 | Partner key cho REST của CP (city list, booking status) | M2-01 Gateway | M2-01.3 | 27/12 | 2 h | `[CẦN ĐIỀN]` |
| S5-47 | Search: read model từ snapshot provider, listing, inventory, rating | M2-06 Search | M2-06.7 | 27/12 | 4 h | `[CẦN ĐIỀN]` |
| S5-48 | Search: tìm theo từ khóa, thành phố, loại qua Kafka | M2-06 Search | M2-06.1 | 29/12 12:00 | 4 h | `[CẦN ĐIỀN]` |
| S5-49 | Search: tóm tắt, chi tiết provider | M2-06 Search | M2-06.2 | 29/12 12:00 | 2 h | `[CẦN ĐIỀN]` |
| S5-50 | Search: listing còn trống kèm ảnh | M2-06 Search | M2-06.3 | 29/12 12:00 | 3 h | `[CẦN ĐIỀN]` |
| S5-51 | Booking: nhận quote, eligibility, create từ CP | M2-07 Booking | M2-07.1 | 27/12 | 5 h | `[CẦN ĐIỀN]` |
| S5-52 | Rating: phát rating summary cho Search | M2-08 Rating | M2-08.4 | 27/12 | 2 h | `[CẦN ĐIỀN]` |
| S5-53 | Event: nhận favorite, sự kiện, thành phố từ CP | M2-09 Event | M2-09.1 | 27/12 | 2 h | `[CẦN ĐIỀN]` |
| S5-54 | Event: trả 2 provider điểm cao nhất của thành phố | M2-09 Event | M2-09.2 | 29/12 12:00 | 3 h | `[CẦN ĐIỀN]` |
| S5-55 | Infra: topic search, booking request, event | M2-12 Deploy | M2-12.1 | 24/12 | 1 h | `[CẦN ĐIỀN]` |
| | **Tổng** | | | | **28 h** | |

### Kiểm từng task

| ID | Kiểm |
|---|---|
| S5-46 | `curl` route CP: không key `401`, sai key `401`, đúng key `200` |
| S5-47 | Gửi lại cùng event 2 lần không nhân bản; xóa index Elasticsearch rồi dựng lại từ PostgreSQL ra cùng kết quả |
| S5-48 | Gửi message mẫu theo D06, reply đúng correlation ID, lọc đúng tên, thành phố, loại |
| S5-49 | Response chỉ có trường trong contract, không lộ email, điện thoại |
| S5-50 | Phòng có ảnh: response có URL ảnh và số trống từ inventory snapshot |
| S5-51 | Message create mẫu tạo reservation kèm khách, thành viên; reply lên topic; booking hiện ở màn D05 |
| S5-52 | Thêm rating thì có event summary; Search cập nhật điểm |
| S5-53 | Message favorite mẫu (`ADDED`, `REMOVED`) ghi, xóa đúng `event_favorite_schedule` |
| S5-54 | Seed 3 provider cùng thành phố, response trả đúng 2 provider điểm cao nhất |
| S5-55 | Topic có trên Máy 4 theo D06, PR `pps-deploy` đã merge |

CP chưa có client Kafka thì kiểm bằng message mẫu; E2E với CP ở M2-13.2.

## 3. Chưa xếp sprint

| Epic | US | Việc | Wave | Giờ ước |
|---|---|---|---|---|
| M2-01 Gateway | M2-01.4 | Rate limit theo IP, partner key, provider | W3 | 3 h |
| M2-01 Gateway | M2-01.5 | Circuit breaker mỗi instance, retry một lần | W3 | 3 h |
| M2-04 PMS | M2-04.3 | Chia phòng lên Shared PMS | W2 | 5 h |
| M2-04 PMS | M2-04.4 | Chuyển booking partner sang Booking, trả kết quả | W2 | 5 h |
| M2-06 Search | M2-06.4 | Full-text search OR 🎁 | W3 | 4 h |
| M2-06 Search | M2-06.5 | Cursor cho kết quả | W2 | 2 h |
| M2-06 Search | M2-06.6 | Đọc đúng shard theo quốc gia, cache | W3 | 3 h |
| M2-07 Booking | M2-07.5 | Escrow PayPal Sandbox 🎁 (chờ TD-07) | W3 | 6 h |
| M2-07 Booking | M2-07.6 | Áp giảm giá Premium vào booking | W2 | 2 h |
| M2-07 Booking | M2-07.7 | Instance Booking dự phòng, shard | W3 | 3 h |
| M2-07 Booking | M2-07.8 | API trạng thái booking cho CP | W2 | 2 h |
| M2-09 Event | M2-09.3 | Publish thông báo lên topic CP 🎁 | W3 | 3 h |
| M2-09 Event | M2-09.4 | Lịch báo theo mốc 2 tháng, đổi ngày, rút favorite 🎁 | W3 | 4 h |
| M2-13 Tích hợp | M2-13.2 | E2E với CP và Shared PMS | W2 | - |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough|D14 Feature Flows]]
- [[design-rationales/integration-design-rationales/05-event-favorite-withdrawal-reschedule-rationale|Rationale tích hợp 05]] (favorite rút, đổi ngày)
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]]
