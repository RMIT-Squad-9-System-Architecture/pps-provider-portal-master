---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🔀 PLAN-M2-15 - I05 Luồng end-to-end

> [!abstract] TL;DR
> CP hỏi giá rồi mới đặt. Đặt thành công là phòng bị giữ ngay, không hết hạn, tới khi lễ tân quyết định.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/00-index|03-design]]

## Luồng màn

```mermaid
stateDiagram-v2
    [*] --> PENDING_APPROVAL: CP đặt, giữ phòng
    PENDING_APPROVAL --> CONFIRMED: Lễ tân duyệt
    PENDING_APPROVAL --> CANCELLED: Lễ tân từ chối, nhả phòng
    CONFIRMED --> CANCELLED: Lễ tân hủy, nhả phòng
```

Lưu trữ là trục riêng: chỉ ẩn booking khỏi danh sách, không đổi trạng thái, không nhả phòng. Booking đang chờ duyệt thì không lưu trữ được.

## Sequence FE → Gateway → service → DB/Redis/Kafka → CP/PMS

```mermaid
sequenceDiagram
    participant CP
    participant K as Kafka
    participant B as Booking
    participant S as booking_vn hoặc th
    participant W as Web lễ tân
    CP->>K: rs.booking.quote.request
    K->>B: hỏi giá
    B->>S: lưu báo giá, hạn 15 phút
    B->>CP: Quote (qua Kafka)
    CP->>K: rs.booking.create.request
    K->>B: đặt phòng
    B->>S: khóa phòng, kiểm còn chỗ
    B->>S: một transaction: booking, giữ phòng, câu trả lời, outbox
    B->>CP: Booking PENDING_APPROVAL (qua Kafka)
    B->>K: pp.booking.inventory-changed
    W->>B: POST /bookings/ID/approval, If-Match
    B->>S: một transaction: CONFIRMED, outbox
    B->>K: rs.booking.outcome, inventory-changed
```

Ba điểm chính:

- **Không bán trùng phòng cuối.** Mọi thay đổi khóa dòng của phòng trước, nên hai yêu cầu cùng lúc phải xếp hàng, kể cả khi chạy hai bản service.
- **Gửi lại không tạo booking thứ hai.** ID booking tính từ `orderId`; kết quả đặt phòng cũng lưu theo `orderId` (D05 §5.3), nên `correlationId` mới vẫn nhận đúng kết quả cũ.
- **Đã từ chối thì giữ lời.** CP gửi lại đúng yêu cầu cũ vẫn nhận từ chối, dù phòng vừa trống. Nếu không, CP đã hoàn tiền mà PP lại có booking.

Redis định tuyến (`booking:*`, `room:*`) chưa dùng: tra thẳng `booking_global`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State machines]]
