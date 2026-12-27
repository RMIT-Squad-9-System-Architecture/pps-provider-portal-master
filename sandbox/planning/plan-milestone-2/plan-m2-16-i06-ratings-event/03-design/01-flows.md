---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🔀 PLAN-M2-16 - I06 Luồng end-to-end

> [!abstract] TL;DR
> Mở màn là hỏi CP qua Kafka. Trong lúc chờ, màn hiện bản đã lưu. CP trả lời thì đổi sang số mới; không trả lời thì giữ số cũ và báo cho lễ tân.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/00-index|03-design]]

## Luồng màn

```mermaid
flowchart LR
    O["Mở màn Ratings<br/>hoặc bấm reload"] --> A["Hỏi CP"]
    A -->|"trong lúc chờ"| V["Hiện bản đã lưu,<br/>kèm giờ lấy"]
    A -->|"trả lời<br/>trong 10 giây"| N["Hiện số mới"]
    A -->|"quá 10 giây"| W["202, web hỏi lại;<br/>PP gửi lại ngầm"]
    W -->|"CP trả lời"| N
    W -->|"hết 4 lần gửi"| K["Giữ số cũ,<br/>stale = true"]
    style V fill:#1F618D,stroke:#154360,color:#ffffff
    style K fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

Theo PQ-1603. `stale = true` thì màn hiện dòng báo chưa lấy được số mới. Chưa có bản lưu nào mà CP không trả lời thì màn báo lỗi, có nút thử lại.

Trang Tổng quan chỉ đọc bản đã lưu (`GET /ratings/me/saved`), không hỏi CP.

## Sequence FE → Gateway → service → DB/Redis/Kafka → CP/PMS

```mermaid
sequenceDiagram
    participant W as Web
    participant R as Rating
    participant D as Database rating
    participant K as Kafka
    participant CP
    W->>R: GET /api/v1/ratings/me
    R->>D: ghi rating_request PENDING
    R->>K: rs.rating.statistics.request, reviews.request
    K->>CP: chuyển yêu cầu
    CP->>K: statistics.response, reviews.response
    K->>R: ghép theo correlationId
    R->>D: một transaction: số liệu, bình luận, outbox
    R-->>W: 200 số mới; quá 10 giây thì 202, web hỏi lại
    R->>K: pp.rating.summary-updated cho Search
```

**Gửi lại (S5-49).** Mỗi lượt chờ 10 giây. Không có trả lời, hoặc CP báo lỗi thử lại được, thì gửi lại sau 2, 4, 8 giây với cùng `correlationId`. Sau 4 lần thì đánh dấu thất bại. Lịch gửi lại nằm trong database nên khởi động lại không mất. Web chỉ chờ lượt đầu.

**Sự kiện (S5-51, S5-52).**

```mermaid
flowchart LR
    CP["CP"] -->|"rs.event.favorite"| E["Event Notification"]
    E -->|"ADDED: ghi lịch<br/>REMOVED: xóa lịch"| T["event_favorite_schedule"]
    E -->|"top-providers.request"| SE["Search"]
    SE -->|"2 provider điểm cao nhất"| E
    E -.->|"rs.event.notification<br/>Sprint 6"| CP
    style E fill:#1F618D,stroke:#154360,color:#ffffff
```

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State machines]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
