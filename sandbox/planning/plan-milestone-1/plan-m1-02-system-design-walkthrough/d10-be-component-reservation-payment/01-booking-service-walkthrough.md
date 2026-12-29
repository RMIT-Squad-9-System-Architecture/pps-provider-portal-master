---
id: PLAN-M1-02
design: D10
tags: [planning, milestone-1, design-walkthrough, c4, component, booking, escrow, pps]
aliases: [D10 Walkthrough, Booking Service Component Walkthrough]
status: proposed
created: 2026-11-26
---
# 🧾 D10 - Walkthrough Booking Service (Reservation & Payment/Escrow)

> [!abstract] Tóm tắt
> D10 phóng to **Booking Service** thành component diagram theo bốn tầng L1: hàng điểm vào (Security Filter, hai REST controller, hai Kafka listener, Booking Scheduler), ba Service, bốn Domain Model, ba Repository và hai component hạ tầng (Outbox Relay & Applier, PayPal Client). Note này đi qua tám luồng, nói rõ component nào tham gia và chuyện gì xảy ra khi hỏng. Sơ đồ, element và spec ở [[technical-documents/c4/04-component-booking-service|C4 L3 - Booking Service]]. Đã chốt (Tran Nhat Minh, 2026-11-26): cách tổ chức theo L1, sơ đồ gọn, giữ PP-MONEY-M03, API frontend (PQ-60). Phần lấy từ D07 đã duyệt (PQ-61, 2026-11-28). Phần lấy từ D05 đã duyệt (PQ-48, 2026-11-30); phần D06 đã duyệt (PQ-52, 2026-11-30); phía CP đã đồng ý (PQ-53: quota K75, phần còn lại 2026-12-03), phía PMS PQ-55 đã đóng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/00-index|D10 Index]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/01-backend-container-walkthrough|D08 Backend Container]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index|D11 PMS Integration]]

**Sơ đồ:** [[technical-documents/c4/04-component-booking-service#View chia theo CL-03|Bốn view C4 L3 - Booking Service (sơ đồ nộp)]] · [[technical-documents/c4/04-component-booking-service.excalidraw|Sơ đồ đầy đủ (tham chiếu)]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 0 | [[#0. Đầu vào và quyết định]] |
| 1 | [[#1. CP tạo booking qua Kafka]] |
| 2 | [[#2. Báo giá và kiểm điều kiện]] |
| 3 | [[#3. Lễ tân duyệt và release escrow]] |
| 4 | [[#4. Hủy, hoàn tiền và chặn hủy]] |
| 5 | [[#5. Ba cặp request/response với PMS Integration]] |
| 6 | [[#6. Failover hai cửa vào]] |
| 7 | [[#7. Khi từng thành phần hỏng]] |
| 8 | [[#8. Độ phủ requirement và thay đổi truy vết]] |

## 0. Đầu vào và quyết định

| Nguồn | D10 dùng gì | Trạng thái |
|---|---|---|
| [[technical-documents/c4/02-container-provider-portal\|D08]] | Ranh giới Booking Service x 2, các kho `booking_vn`, `booking_th`, `booking_global`, Booking Routing Cache, Kafka, PayPal, Gateway, Discovery | 🟡 v2 chờ review |
| D04 field guide, SM-07 → SM-11, SM-18, R13, R13a | Bảng dữ liệu, trạng thái booking, escrow, thao tác tiền, outbox, breaker PayPal | ✅ R13 (Q-D04-3), PQ-13, PQ-37, PQ-43 · 📝 SM-07 → SM-11, SM-18 (HO-M1-03, chờ team review), R13a |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.3. Tạo booking và gửi lại\|D05 §5.3]] | Ghi `booking_directory` trước, một giao dịch shard, reconciler, relay và applier | ✅ 3 PostgreSQL + Redis (PQ-44, PQ-119) · ✅ giao thức (PQ-48) |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4. Request/response, thời gian và idempotency\|D06 §3, §4, §7]] | Topic, group, khóa nghiệp vụ, thời gian chờ, phản hồi muộn, ba cặp PMS | ✅ PQ-52 · ✅ PQ-53 · ✅ PMS PQ-55 |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#8. Booking failover\|D07 §4.3, §7.2, §8]] | Kiểm lại JWE, secret Gateway, readiness không gồm DB, timeout SQL 1 s, lặp lại an toàn, `504 OUTCOME_UNKNOWN` | ✅ E1, E2 · ✅ E3 → E13 (PQ-61, quota K75) |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough#5. API đề xuất cho frontend\|D12 §5]] | API REST cho frontend | ✅ PQ-60 (Tran Nhat Minh, 2026-11-26) |

**Quyết định của D10** (Tran Nhat Minh, 2026-11-26; lý do ở [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale|Rationale 08]]):

| # | Quyết định | Đã loại |
|---|---|---|
| Q1 | 18 component theo bốn tầng L1, có hàng điểm vào. Idempotency gộp vào Reservation Service vì kết quả phải ghi cùng giao dịch shard (D06 §4.6); reconciler và job release gộp thành Booking Scheduler ở hàng điểm vào; thêm Replica Projection Service | Chia theo tính năng (25–30 box); gộp còn 8–10 box; tách Idempotency Service riêng |
| Q2 | Giữ API D12 §5, thêm hành vi lặp lại an toàn, luật `409`, `504 OUTCOME_UNKNOWN` | Bỏ `funds-retry`; đổi sang `PATCH` trạng thái |
| Q4 | Giữ PP-MONEY-M03, truy vết vào `funds.status` (SM-11) và tham chiếu PayPal trong `payment_operation` | Coi M03 bị escrow thay thế |
| Q6 | Ngoài ranh giới chỉ vẽ 9 element mà Booking gọi trực tiếp hoặc gọi vào Booking; Search, Catalogue, Account, PMS Integration nằm trên nhãn Kafka | Vẽ thêm PMS Integration; vẽ đủ mọi container |

Nhãn trong note: ✅ đã chốt · 📝 đề xuất kèm mã PQ · 🤝 cần CP đồng ý. Tên component dưới đây đúng tên trên sơ đồ.

## 1. CP tạo booking qua Kafka

**Component tham gia:** Booking Request Listener → Reservation Service → Booking Directory Repository, Shard Routing Cache Client, Shard Booking Repository → Reservation, Room Night Inventory, Escrow Transaction; Reservation Service → Escrow Service; sau đó Booking Request Listener và Outbox Relay & Applier ra Kafka.

| Bước | Việc | Nguồn |
|---|---|---|
| 1 | Customer Portal gửi `rs.booking.create.request` lên Kafka; Booking Request Listener (group `pp-booking-requests`) nhận, kiểm topic phản hồi theo allowlist và quyền của caller | 📝 D06 §4.4 |
| 2 | Reservation Service tính khóa `(partner, operation, businessKey)` với `businessKey = orderId` và fingerprint của payload đã chuẩn hóa | 📝 D06 §4.4 |
| 3 | Booking Directory Repository ghi `booking_directory` **trước** (`INSERT ... ON CONFLICT DO NOTHING`) để cố định shard và fingerprint; lần gửi lại cùng payload dùng lại shard đó, khác payload thì trả xung đột | ✅ D05 §5.3, D06 §4.5 (PQ-48) |
| 4 | Shard Routing Cache Client đọc route `room:{id}:shard`; cache miss thì đọc `room_directory_replica` ở global | ✅ PQ-43 · 📝 D05 §4 |
| 5 | Shard Booking Repository chạy **một giao dịch shard**: giữ đêm trong `room_night_inventory` (SM-07), tạo `reservation` `PENDING_APPROVAL` (SM-08 T1), tạo `escrow_transaction` `HELD` khi `payment_status = CAPTURED_HELD` (SM-09 T1, qua Escrow Service), ghi `request_response` và outbox | 📝 SM-07, SM-08, SM-09 (HO-M1-03) · ✅ D06 §4.6 (PQ-52) |
| 6 | Sau commit, Booking Request Listener publish `rs.booking.create.response`, chờ Kafka ack rồi mới commit offset | 📝 D06 §4.6 |
| 7 | Outbox Relay & Applier publish `pp.booking.inventory-changed` cho Search và Catalogue | 📝 D06 §3 |

**Gửi lại và phản hồi muộn.** CP chờ 10 s mỗi lần và gửi lại sau 2, 4, 8 s, tối đa bốn lần, giữ cùng `orderId` (📝 D06 §4.1). Hai instance nhận cùng khóa thì một giao dịch thắng, bên kia đọc kết quả đã lưu trong `request_response` và bọc lại với `correlationId` hiện tại (📝 D06 §4.6). Kết quả giữ tối thiểu 24 h.

**Kết quả chưa rõ.** Khi CP đã đóng lượt chờ mà booking có thể đã commit, Booking ghi bằng chứng đối soát trước khi commit offset; Booking Scheduler kích hoạt reconciler của Reservation Service để kiểm kết quả trên shard đã ghi trong directory trước khi xóa bản ghi mồ côi. Cách báo kết quả này cho CP ✅ **PQ-53** (CP đồng ý 2026-12-03).

## 2. Báo giá và kiểm điều kiện

**Component tham gia:** Booking Request Listener → Reservation Service → Shard Routing Cache Client, Shard Booking Repository → Room Night Inventory, Reservation.

`rs.booking.quote.request` tạo `booking_quote` (giá mỗi đêm, giảm giá đã áp, tổng tiền, hạn dùng) từ `room_replica`; `rs.booking.eligibility.request` kiểm còn phòng và điều kiện mà không giữ phòng. Đây là thao tác đọc nên khóa idempotency là `(partner, operation, correlationId)` (📝 D06 §4.4). Báo giá truy vết vào PP-BOOK-S01, PP-DISCOUNT-S02 và PP-API-06 theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-field-guide|field guide]]; bước tạo booking ở §1 kiểm quote còn hạn hoặc `captured_at <= expires_at` (SM-08 T1). Phản hồi đi theo cùng đường với §1, bước 6.

## 3. Lễ tân duyệt và release escrow

**Component tham gia:** API Gateway → Security Filter → Booking REST Controller → Reservation Service → Shard Booking Repository → Reservation; Reservation Service → Escrow Service; Booking Scheduler → Escrow Service → PayPal Client → PayPal Sandbox.

| Bước | Việc | Nguồn |
|---|---|---|
| 1 | Lễ tân gọi `POST /bookings/{bookingId}/approval` với `If-Match`; Security Filter kiểm lại JWE; Reservation Service kiểm provider sở hữu booking | ✅ PQ-60 · ✅ D07 E3 |
| 2 | `PENDING_APPROVAL` → `CONFIRMED` (SM-08 T2); escrow **vẫn `HELD`**; outbox `rs.booking.outcome` `BOOKING_CONFIRMED` | ✅ R13 (Q-D04-3) · 📝 SM-08 T2 (HO-M1-03) |
| 3 | Duyệt lại booking đã `CONFIRMED` trả trạng thái hiện tại; lệch `version` khi chưa đạt đích trả `409 VERSION_CONFLICT`; hết thời gian chờ thì Gateway trả `504 OUTCOME_UNKNOWN` và frontend đọc lại | ✅ PQ-60 · ✅ D07 §8 (PQ-61) |
| 4 | Đầu ngày check-in theo giờ branch, Booking Scheduler gọi Escrow Service: `HELD` → `RELEASE_PENDING`, tạo `payment_operation` `ESCROW_RELEASE` trong cùng giao dịch (SM-09 T2, SM-10 T1). Nếu lễ tân duyệt **từ** ngày check-in, Reservation Service gọi Escrow Service release ngay | ✅ R13 (Q-D04-3) · 📝 SM-09, SM-10 (HO-M1-03) |
| 5 | Sau commit, PayPal Client gọi PayPal với `PayPal-Request-Id = idempotency_key`; thành công → `RELEASED`, `FUNDS_UPDATED` qua outbox (SM-09 T3, SM-11) | 📝 R13a |

Booking Scheduler chạy ở cả hai instance, nên mỗi lượt release khóa theo bản ghi và dựa vào khóa idempotency `{bookingId}-{type}-{attempt}` để không gọi PayPal hai lần.

## 4. Hủy, hoàn tiền và chặn hủy

**Component tham gia:** Booking Request Listener (CP) hoặc Booking REST Controller (lễ tân) → Reservation Service → Escrow Service → PayPal Client; Shard Booking Repository → Reservation, Room Night Inventory, Escrow Transaction, Payment Operation.

| Tình huống | Kết quả | Nguồn |
|---|---|---|
| Khách hủy qua `rs.booking.cancel.request`, hôm nay < check-in | `CANCELLED`, nhả đêm (SM-07 T3), escrow `HELD` → `REFUND_PENDING` → `REFUNDED`; khóa `cancel-{bookingId}` | 📝 SM-08 T3/T4, SM-09 T4 (HO-M1-03), D06 §4.4 |
| Khách hủy từ ngày check-in | Từ chối `422 CHECK_IN_REACHED`, không nhả phòng | ✅ lỗi có sẵn của contract PP-API-08 · 📝 SM-08 T6 (HO-M1-03) |
| Lễ tân hủy khi escrow `RELEASE_PENDING` / `RELEASED` | Từ chối với lỗi nội bộ `FUNDS_RELEASED` (SM-08 T7; mã HTTP chưa có trong SDD §9, D10 không tự đặt), frontend khóa nút theo `allowedActions` | ✅ PQ-37 · 📝 SM-08 T7 (HO-M1-03) |
| Lễ tân hủy khi release đã `FAILED` | Được hủy, escrow `FAILED` → `REFUND_PENDING` | ✅ PQ-37 · 📝 SM-09 T4 (HO-M1-03) |
| Gửi lại yêu cầu hủy đã xong | Trả booking đã lưu, không tạo hiệu ứng mới | ✅ contract PP-API-08 (idempotent) · 📝 SM-08 T5 (HO-M1-03) |
| Refund hoặc release lỗi | Escrow `FAILED`, lễ tân thấy nút thử lại; `POST /bookings/{bookingId}/funds-retry` tạo `payment_operation` **mới** | ✅ PQ-60 · 📝 SM-09 T6, T7 (HO-M1-03) |

Mọi thay đổi trạng thái tiền được gửi CP trong `rs.booking.outcome` với `funds.status` (pending, failed, success) và tham chiếu PayPal được giữ trong `payment_operation`. Đó là cách D10 đáp ứng **PP-MONEY-M03** (Q4).

**Archive quy trình (PP-ROOM-M02).** `PUT` / `DELETE /bookings/{bookingId}/workflow-archive` đi qua Booking REST Controller → Reservation Service, thêm hoặc xóa dòng `workflow_archive` (Reservation) mà không đổi `status`. Đề xuất chỉ cho archive khi booking `CONFIRMED` hoặc `CANCELLED` (📝 SM-08 phần archive, HO-M1-03; B5 ✅ PQ-59). Danh sách bốn quy trình đọc cả hai shard và báo `unavailableCountries` khi một shard lỗi (✅ PQ-24).

## 5. Ba cặp request/response với PMS Integration

**Component tham gia:** Kafka → Booking Request Listener → Reservation Service → Shard Booking Repository; phản hồi qua Booking Request Listener; `pp.booking.status-changed` qua Outbox Relay & Applier.

| Cặp | Topic vào Booking | Phản hồi | Ghi chú |
|---|---|---|---|
| Báo giá | `pp.pms.quote.request` | `pp.pms.quote.response` | Như §2 |
| Tạo | `pp.pms.booking-create.request` | `pp.pms.booking-create.response` | Khóa `pmsBookingId`; booking `OWNER_COLLECTED`: Booking tự kiểm tra khách đã trả tiền qua `OwnerPaymentService`, **không** tạo escrow (contract PMS phần 4 (bản 18/12)) |
| Hủy | `pp.pms.booking-cancel.request` | `pp.pms.booking-cancel.response` | Hủy được khi booking `PENDING_APPROVAL` hoặc `CONFIRMED` và hôm nay theo giờ branch chưa qua `checkOut` (SM-08 T8); đã qua thì trả `BOOKING_ENDED` (SM-08 T9, D18-9); booking đã hủy thì trả kết quả đã lưu (SM-08 T5). Hoàn tiền do squad đã thu thực hiện |

Booking chờ tối đa 2 s mỗi lần cho chặng nội bộ, trong deadline mà PMS Integration mang theo (📝 D06 §4.1). Lễ tân duyệt hoặc hủy booking của PMS chỉ phát `pp.booking.status-changed`, không gửi `rs.booking.outcome` và không gọi PayPal. Luật hủy theo D18-9; schema `pms.*` và cách xử lý khi chưa biết kết quả (PQ-55, CP đồng ý 2026-11-28) ở contract PMS của D18, còn chờ Squad 10; D11 vẽ phía PMS Integration của ba cặp này.

## 6. Failover hai cửa vào

| | Cửa REST (lễ tân, PP-API-09) | Cửa Kafka (CP, PMS Integration) |
|---|---|---|
| Ai phát hiện instance chết | API Gateway: kết nối lỗi, breaker theo instance, health check | Kafka: mất heartbeat của consumer |
| Chuyển sang đâu | Instance Booking còn lại | Partition gán lại trong group `pp-booking-requests` |
| Vì sao không xử lý trùng | Duyệt, hủy kiểm trạng thái và `version` (SM-08) | `request_response` theo khóa nghiệp vụ, một giao dịch shard |
| Component tham gia | Security Filter, Booking REST Controller, Partner Booking Controller | Booking Request Listener, Reservation Service |
| Nguồn | ✅ D07 §7, §8 (PQ-61) | ✅ D06 §3, §4.6 (PQ-52) |

Readiness của Booking chỉ trả lời process có nhận request được không, **không** gồm trạng thái từng shard, nên `booking_vn` hỏng không làm Gateway loại cả hai instance (✅ D07 §4.3). Timeout SQL 1 s ngắn hơn timeout route `/bookings/**` 5 s của Gateway. Đây là dự phòng cấp service, đúng chữ của PP-BOOK-U01; hai instance dùng chung kho ở Máy 6, không có standby (✅ PQ-44).

## 7. Khi từng thành phần hỏng

| Hỏng | Người dùng thấy gì | Component xử lý |
|---|---|---|
| Một shard (`booking_vn` hoặc `booking_th`) | Booking của nước đó trả `503 DATA_SHARD_UNAVAILABLE`; nước kia bình thường; danh sách có `unavailableCountries` | Shard Booking Repository, Reservation Service (✅ D07 §4.3, §7.2) |
| `booking_global` | Không tạo được booking mới vì không ghi được directory; booking đã có vẫn tra được qua Booking Routing Cache tới khi cache hết hạn | Booking Directory Repository, Shard Routing Cache Client (📝 D05 §9) |
| Booking Routing Cache | Chậm hơn: tra `booking_directory` ở global thay cho cache; không sai dữ liệu vì route không đổi | Shard Routing Cache Client (✅ PQ-44 · 📝 D05 §4) |
| Kafka | REST của lễ tân vẫn chạy; yêu cầu của CP và PMS dừng; outbox giữ sự kiện `PENDING` tới khi Kafka lên lại | Outbox Relay & Applier (📝 D06 §5) |
| PayPal | Duyệt và hủy vẫn chạy; breaker `paypal` mở, thao tác tiền giữ `REQUESTED` / `*_PENDING`, CP thấy `funds.status = PENDING`; Booking Scheduler gửi lại cùng khóa khi breaker đóng | PayPal Client, Escrow Service, Booking Scheduler (📝 R13a, SM-10 T4 → T6) |
| Một instance Booking | Không thấy gì, có thể chậm một lần | §6 |

## 8. Độ phủ requirement và thay đổi truy vết

| ID | Đáp ứng ở | Component chính | Ghi chú |
|---|---|---|---|
| PP-BOOK-S01 | §1, §2 | Booking Request Listener, Reservation Service | |
| PP-BOOK-S02 | §1, §3, §4 | Reservation Service, Room Night Inventory | Giữ phòng tới khi lễ tân duyệt, không tự hết hạn |
| PP-BOOK-U01 | §6 | API Gateway (ngoài), Booking Request Listener | |
| PP-MONEY-S01 | §3, §4 | Reservation Service | Còn hiệu lực cho booking không qua escrow |
| PP-MONEY-M01, M02 | - | - | Bị PP-MONEY-U01 thay thế (SRS ghi rõ, AGENTS §3b.1) |
| PP-MONEY-M03 | §3, §4 | Escrow Service, Escrow Transaction, Outbox Relay & Applier | **Giữ** (Q4): SRS không ghi M03 bị thay. Đây là giả định của nhóm; đề xuất hỏi giảng viên khi người dùng đồng ý cách hỏi |
| PP-MONEY-U01 🎁 | §1, §3, §4 | Escrow Service, PayPal Client, Booking Scheduler | CP làm Authorize + Capture (Q-03); PP làm Release và Refund |
| PP-DISCOUNT-S02, PP-API-06 | §2 | Reservation Service | Báo giá |
| PP-API-09 | §6 | Partner Booking Controller | |
| PP-ROOM-M02 | §4 (archive) | Booking REST Controller, Reservation Service, Reservation | Archive và khôi phục quy trình qua `workflow-archive` (D12 §5, SM-08 phần archive) |
| PP-ROOM-U02 | - | - | 🔀 Thuộc Search (D01 A02), không phải D10 |
| ARCH-D02 | Sơ đồ | Toàn bộ | Component nói chuyện với nhau, với Customer Portal và PayPal Sandbox |
| ARCH-D04 | Sơ đồ | Element ngoài ranh giới | Container khác là box trừu tượng |
| ARCH-D05 | Sơ đồ | Toàn bộ | Mỗi box có trách nhiệm, công nghệ; mỗi mũi tên có kênh |

### Thay đổi truy vết để dán vào PR

| Hạng mục D01 | Đề xuất cập nhật |
|---|---|
| PP-BOOK-S01, S02, PP-MONEY-S01, M03, U01 | Trỏ thêm D10 §1 → §4 và C4 L3 Booking Service |
| PP-BOOK-U01 | Trỏ D10 §6 cùng D07 §8 |
| PP-ROOM-M02 | Trỏ thêm D10 (Booking REST Controller, `workflow-archive`) cùng D12 |
| ARCH-D02 (backend 1/2) | Trỏ `technical-documents/c4/04-component-booking-service` |
| PP-MONEY-M03 | Ghi giả định "giữ, không bị U01 thay" cho tới khi giảng viên trả lời |

Câu hỏi còn mở: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]] (PQ-48, PQ-52, PQ-53, PQ-55 đều đã đóng).

## 🔗 Liên kết kiến thức

- [[technical-documents/c4/04-component-booking-service|C4 L3 - Booking Service]]
- [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale|Rationale 08 - Booking Service Component]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-07-d10-booking-component/00-index|HO-M1-07]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#R13a - Circuit breaker cho lời gọi PayPal (release / refund)|Rationale R13a]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka Catalog]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]]
