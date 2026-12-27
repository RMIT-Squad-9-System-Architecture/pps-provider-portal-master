---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🔌 PLAN-M2-15 - I05 API và sự kiện

> [!abstract] TL;DR
> REST cho lễ tân, Kafka cho CP. Mọi lệnh ghi gửi `version` qua `If-Match`; lệch và chưa đạt đích thì `409`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/00-index|03-design]]

## Endpoint

Tiền tố `/api/v1/bookings`.

| Method, path | Task | Ghi chú |
|---|---|---|
| `GET /` | S5-41 | `list=pending, confirmed, cancelled, archived`; `branchId`, `q` (tên khách hoặc mã), `sort=guest, room, stay, total, status`, `cursor`, `limit`. Không gửi `sort` thì theo D12 §4: chờ duyệt mới nhận trước; đã duyệt check-in gần nhất trước, kỳ ở đã qua xếp cuối; đã hủy và lưu trữ mới nhất trước |
| `GET /counts`, `/branches`, `/{id}` | S5-41 | Một nước lỗi thì vẫn trả nước còn lại, tên nước lỗi ở `unavailableCountries` (PQ-24) |
| `POST /{id}/approval` | S5-42 | Duyệt lại booking đã duyệt thì trả `200`, không đổi gì (PQ-1504) |
| `POST /{id}/cancellation` | S5-42 | Bắt buộc có lý do, tối đa 500 ký tự |
| `PUT`, `DELETE /{id}/workflow-archive` | S5-42 | Lưu trữ, khôi phục |
| `POST /{id}/funds-retry` | S5-45 | Gửi lại khoản hoàn bị lỗi. Đường dẫn theo D10, D12; bảng sprint ghi `/funds/retry` |

## Mã lỗi

| Cho web | HTTP | Khi nào |
|---|---|---|
| `VERSION_CONFLICT` | 409 | Booking đã đổi từ lúc đọc và chưa ở trạng thái đích; `error.details.booking` là bản mới |
| `DATA_SHARD_UNAVAILABLE` | 503 | Database của nước đó không trả lời trong 1 giây, hoặc danh sách không đọc được nước nào. Kèm header `X-Dependency-Failure` (D07 §7.2) |
| `INVALID_STATE` | 409 | Thao tác không hợp trạng thái |
| `FUNDS_RELEASED` | 409 | Lễ tân hủy khi tiền đã chuyển cho provider (SM-08 T7). M1 chưa đặt mã HTTP, tạm dùng 409 như các lỗi trạng thái khác |
| `FORBIDDEN`, `NOT_FOUND` | 403, 404 | Booking của provider khác, không có |

Cho CP, theo contract: `ROOM_NOT_FOUND`, `INVALID_DATE_RANGE`, `INVALID_QUANTITY`, `NOT_ENOUGH_ROOMS`, `QUOTE_NOT_FOUND`, `QUOTE_EXPIRED`, `QUOTE_MISMATCH`, `QUANTITY_EXCEEDS_GUESTS`, `PAYMENT_NOT_COMPLETED`, `PAYMENT_AMOUNT_MISMATCH`, `PAYOUT_RECEIVER_REQUIRED`, `PROVIDER_NOT_FOUND`, `BOOKING_NOT_FOUND`, `NOT_BOOKING_OWNER`, `CHECK_IN_REACHED`, `BOOKING_UNAVAILABLE` (gửi lại được). Thêm `INVALID_REQUEST`, khi tin thiếu trường bắt buộc hoặc sai kiểu. D06 §5.4 cho phép trả lỗi này. CP đồng ý ngày 2026-12-27, mã nằm ở [contract PR #17](https://github.com/RMIT-Squad-9-System-Architecture/squad-9-room-scanner-api-contract/pull/17), chờ merge vào contract 2.0.0.

Lỗi cho web có dạng `{error, requestId}`, xem [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/02-api-and-events#Mã lỗi|I03 Mã lỗi]]. Booking mới của `VERSION_CONFLICT` nằm ở `error.details.booking`.

### CP gửi lại yêu cầu đặt phòng

Theo D05 §5.3 và D06 §4.6, khóa là `orderId`:

| CP gửi lại | Booking trả |
|---|---|
| Cùng `orderId`, cùng nội dung, kể cả `correlationId` mới | Đúng kết quả lần đầu, kể cả lời từ chối |
| Cùng `orderId`, khác nội dung (khác phòng, khác nước, khác số khách) | `QUOTE_MISMATCH`, booking cũ giữ nguyên |
| Phòng chưa có trong sổ tra | `BOOKING_UNAVAILABLE`, chưa lưu kết quả nên CP gửi lại được |

Bị từ chối rồi mà khách muốn đặt lại thì CP phải tạo `orderId` mới.

## Sự kiện Kafka và outbox

| Topic | Chiều | Group, ghi chú |
|---|---|---|
| `rs.booking.quote`, `create`, `cancel`, `eligibility` (`.request`) | Nhận | `pp-booking-requests`, hai bản service dùng chung |
| `rs.booking.quote`, `create`, `cancel`, `eligibility` (`.response`) | Gửi | Gửi xong mới xác nhận đã đọc yêu cầu |
| `rs.booking.outcome` | Gửi | Qua outbox: duyệt, hủy, mỗi lần trạng thái hoàn tiền đổi (`FUNDS_UPDATED`) |
| `pp.booking.inventory-changed` | Gửi | Qua outbox; ảnh chụp 366 đêm của một phòng |
| `pp.account.provider-changed`, `pp.catalogue.branch-changed`, `pp.catalogue.listing-changed` | Nhận | `pp-booking-vn`, `pp-booking-th`; giữ bản sao |

Một topic lỗi thì relay chỉ dừng topic đó, các topic khác vẫn gửi. Topic của CP hỏng không kéo theo topic của PP, kể cả khi có hàng trăm tin đang chờ. Inventory được đọc lại lúc gửi; kết quả booking gửi đúng nội dung đã lưu. Thiết kế: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/06-outbox-relay|Outbox relay]].

Mỗi đêm 00:05, Booking gửi lại inventory của phòng có kỳ ở vừa kết thúc. Database một nước lỗi thì nước kia vẫn chạy, nước lỗi được bù ở đêm sau.

## Contract với CP

| API | Trạng thái |
|---|---|
| PP-API-06 báo giá | Xong; `discount` luôn `null` tới M2-07.6 |
| PP-API-07 đặt phòng | Xong; `provider.name` tạm dùng tên chi nhánh tới khi có `ProviderChanged` (S5-22) |
| PP-API-10 được đánh giá không | Xong |
| PP-API-08 khách hủy | Xong. Hủy trước ngày check-in; gửi lại thì trả booking đã lưu |
| PP-API-11 kết quả | Xong: duyệt, hủy, `FUNDS_UPDATED` |
| PP-API-09 trạng thái | Chưa làm (M2-07.8, Sprint 6) |

## Ví dụ dữ liệu

Lấy từ bản chạy thử ở laptop, tên khách là giả.

CP hỏi giá, `rs.booking.quote.request` (key là `roomId`):

```json
{ "messageId": "b0e3...", "correlationId": "5c1f...", "type": "QuoteRequest", "version": 1, "source": "CP",
  "replyTo": "rs.booking.quote.response", "attempt": 1,
  "payload": { "roomId": "00000000-0000-4000-8000-120000000050", "checkIn": "2027-01-10", "checkOut": "2027-01-13",
    "quantity": 2, "membership": { "tier": "STANDARD", "validUntil": null } } }
```

Booking trả lời: 3 đêm, 2 phòng, 55 USD một đêm, tổng 330 USD. Hết phòng thì trả:

```json
{ "correlationId": "5c1f...", "type": "Quote", "version": 1, "source": "PP", "status": "ERROR", "payload": null,
  "error": { "code": "NOT_ENOUGH_ROOMS", "message": "Not enough free rooms for the stay", "retryable": false,
    "details": { "available": 4, "requested": 5 } } }
```

Một booking trong `GET /api/v1/bookings`:

```json
{ "bookingId": "9ac1114b-a3e9-3880-a226-f79e09fe80c7", "version": 2, "status": "CONFIRMED", "source": "CP",
  "branchName": "Da Nang Riverside", "roomName": "Twin Ocean View", "quantity": 2,
  "checkIn": "2027-01-10", "checkOut": "2027-01-13", "createdAt": "2026-12-21T05:34:09.825138Z",
  "guest": { "fullName": "Test Guest CP", "email": "cp.guest@example.test", "phone": "+84900000001",
    "adults": 2, "children": 0, "premium": false },
  "total": { "currency": "USD", "value": "330.00" }, "paymentMode": "SIMULATED",
  "funds": { "status": "ORDER_COMPLETED", "failureReason": null },
  "cancelReason": null, "allowedActions": ["CANCEL", "ARCHIVE"], "blockedReason": null }
```

Lễ tân từ chối một booking escrow, `rs.booking.outcome`:

```json
{ "messageId": "cfdce727-6538-47c1-b2e3-ba9c711109af", "correlationId": "4248a00f-7f24-4fde-99d5-653d5764ad3c",
  "type": "BookingOutcome", "version": 1, "source": "PP", "sentAt": "2026-12-21T05:34:27.280Z",
  "payload": { "outcomeId": "4248a00f-7f24-4fde-99d5-653d5764ad3c", "type": "BOOKING_CANCELLED",
    "bookingId": "28dd5711-66d2-337c-848d-33c58e87dc0a", "orderId": "75e1ae60-4eb1-3149-b434-c9714e7e60fb",
    "status": "CANCELLED", "cancelledBy": "RECEPTIONIST", "reason": "Room under maintenance",
    "funds": { "movement": "ESCROW_REFUND", "status": "PENDING", "amount": { "currency": "USD", "value": "198.00" },
      "reference": null, "failureReason": null },
    "inventory": { "releasedQuantity": 1 }, "occurredAt": "2026-12-21T05:34:27.273Z" } }
```

`pp.booking.inventory-changed` (rút gọn còn 1 đêm):

```json
{ "type": "InventoryChanged", "version": 1, "source": "booking", "countryCode": "VN",
  "aggregateId": "00000000-0000-4000-8000-120000000020", "sourceVersion": 5,
  "payload": { "roomId": "00000000-0000-4000-8000-120000000020", "status": "ACTIVE",
    "windowStart": "2026-12-21", "windowEndExclusive": "2027-12-22", "activeBookingCount": 3,
    "nights": [{ "stayDate": "2027-01-13", "heldQuantity": 1, "confirmedQuantity": 0 }] } }
```

## 🔗 Liên kết kiến thức
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD 01 Edge, Security]]
