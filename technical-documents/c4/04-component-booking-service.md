---
id: D10
tags: [c4, component, architecture, backend, booking, pps]
aliases: [Booking Service Component Diagram, D10 C4 Component, BE Component 1]
status: in-progress
created: 2026-11-26
---
# 🧾 C4 L3 - Booking Service (Backend component 1/2)

> [!abstract] Tóm tắt
> Component diagram của **Booking Service** (D10), backend component diagram thứ nhất của ARCH-D02. Sơ đồ chia theo bốn tầng L1: một hàng điểm vào (Controller), Service, Domain Model và Repository, cộng hai component hạ tầng. Booking nói chuyện với đối tác **Customer Portal** (Kafka và PP-API-09 qua Gateway) và hệ thống ngoài **PayPal Sandbox** (escrow 🎁). Bản v1 ngày 2026-11-26. API REST cho frontend đã được Tran Nhat Minh xác nhận (PQ-60). Phần lấy từ D07 đã duyệt (PQ-61, 2026-11-28), quota với CP đã chốt (K75). Phần lấy từ D05, D06 vẫn là đề xuất (PQ-48, PQ-52); kết quả chưa rõ với CP chờ PQ-53; phía PMS chờ PQ-55.

**Điều hướng:** ⬆ [[technical-documents/c4/00-index|C4 Architecture]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Walkthrough]] · ← [[technical-documents/c4/02-container-provider-portal|D08 Backend Container]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Sơ đồ]] |
| 2 | [[#2. Element]] |
| 3 | [[#3. Quan hệ và traceability]] |
| 4 | [[#4. API REST cho frontend (PQ-60)]] |
| 5 | [[#5. Spec]] |
| 6 | [[#6. Design discussion]] |
| 7 | [[#7. Checklist C4]] |

## 1. Sơ đồ

![[technical-documents/c4/04-booking-service-view-0-overview.excalidraw]]

Hình trên là View 0 (tổng quan). Bốn view ở [[#View chia theo CL-03]] là sơ đồ nộp. Sơ đồ đầy đủ là bản tham chiếu, nằm ở folder planning D10: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/04-component-booking-service.excalidraw|Excalidraw]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/04-component-booking-service.excalidraw.svg|SVG]]. Các đoạn dưới đây tả sơ đồ đầy đủ.

Sơ đồ đầy đủ đọc từ trên xuống theo L1. API Gateway và Customer Portal gọi vào hàng điểm vào; điểm vào chỉ gọi Service; Service dùng Domain Model và gọi Repository; Repository ánh xạ Domain Model và đọc ghi kho dữ liệu ở hàng dưới cùng. Đường liền là lời gọi đồng bộ (HTTP, in-process, JDBC, RESP), đường đứt là trao đổi qua Kafka. Khung đứt bao ngoài là ranh giới container Booking Service, chạy 2 instance theo D08; boundary và component không vẽ box chồng (MI-8). Container ngoài ranh giới có nhiều instance thì vẽ box chồng lệch như D08: `Discovery Service x 2` là hai box (MI-1 → MI-3).

Theo quyết định Q6 của D10, ngoài ranh giới chỉ vẽ những container và hệ thống mà Booking gọi trực tiếp hoặc gọi vào Booking: API Gateway, Discovery Service, Kafka Broker, `booking_vn`, `booking_th`, `booking_global`, Booking Routing Cache, PayPal Sandbox và Customer Portal. Search, Catalogue, Account và PMS Integration chỉ trao đổi với Booking qua Kafka. Tên các service này được ghi trong đặc tả quan hệ ở §5 (ARCH-D04). Mã element ngoài ranh giới giữ đúng mã của D08.

Sơ đồ và SVG lấy các quan hệ từ spec ở §5. Bên trong ranh giới Booking Service, bốn khung nét đứt phân nhóm Controller, Service, Domain Model và Repository. Hai component hạ tầng có box riêng bên trong Booking Service. Các hàng được giãn theo chiều dọc và mỗi khung tầng có khoảng đệm quanh component. Mọi mũi tên dùng nét liền, với động từ ngắn đặt phía trên đoạn ngang. Chi tiết công nghệ và giao thức nằm trong §5. Obsidian Excalidraw xuất lại SVG khi mở và lưu file.

Màu (người dùng chọn 2026-11-29): mọi chữ trong box có nền màu là trắng, đậm (font Lilita One); chữ ngoài box giữ màu tối. Component có nền `#1F618D`, viền `#154360`, theo cặp nền đậm - chữ trắng của [[obsidian-skills/obsidian-skills/03-mermaid-guidelines|Mermaid Guidelines]]. Cách này lệch [[c4-rules/03-excalidraw-c4-drawing#2. Ký hiệu element|C4 Rules §2]] (nền `#85BBF0`, chữ `#1a1a1a`). Spec ở §5 không chứa màu, nên sinh lại sơ đồ thì giữ các màu này.

### View chia theo CL-03

Người dùng duyệt bốn view ngày 2026-11-30 ([[assignment-requirements/clarifications/03-2026-11-30-c4-diagram-views|CL-03]]). Cùng ngày, người dùng quyết định bốn view là sơ đồ nộp và chuyển sơ đồ đầy đủ khỏi `technical-documents/c4/` sang folder planning D10 làm bản tham chiếu.

| View | Nội dung |
|---|---|
| [[technical-documents/c4/04-booking-service-view-0-overview.excalidraw\|View 0]] ([SVG](04-booking-service-view-0-overview.excalidraw.svg)) | Tổng quan |
| [[technical-documents/c4/04-booking-service-view-1-lifecycle.excalidraw\|View 1]] ([SVG](04-booking-service-view-1-lifecycle.excalidraw.svg)) | Vòng đời booking |
| [[technical-documents/c4/04-booking-service-view-2-escrow.excalidraw\|View 2]] ([SVG](04-booking-service-view-2-escrow.excalidraw.svg)) | Escrow và thanh toán |
| [[technical-documents/c4/04-booking-service-view-3-sync.excalidraw\|View 3]] ([SVG](04-booking-service-view-3-sync.excalidraw.svg)) | Đồng bộ bản sao và outbox |

Quy ước trên view: nhãn mũi tên in đậm, gồm động từ và đối tượng; mũi tên ra ngoài process ghi thêm `[công nghệ]` ở dòng dưới, mũi tên không ghi là lời gọi trong process. Khung đứt là ranh giới container và các layer; box xếp chồng là số instance.

Mỗi view có legend ở góc dưới phải theo [[c4-rules/03-excalidraw-c4-drawing#5. Legend và trình bày|C4 Rules §5]] (thêm 2026-11-30). Còn lệch: nhãn mũi tên của view chi tiết hơn nhãn trên sơ đồ đầy đủ (bốn view dùng cùng một bộ nhãn).

## 2. Element

Cột "Trạng thái" cho biết căn cứ của trách nhiệm đó: ✅ là đã chốt, 📝 là đề xuất kèm mã PQ. State machine SM-07 → SM-11, SM-18 ở HO-M1-03 vẫn là đề xuất chờ team review, nên chỉ ghi ✅ cho phần có nguồn đã chốt (R13 qua Q-D04-3, PQ-13, PQ-37, PQ-43, PQ-44, PQ-119, PQ-60, Q-03).

| Element | Tầng | Trách nhiệm | `[Kind: Technology]` | Kênh | Requirement | Trạng thái |
|---|---|---|---|---|---|---|
| Security Filter (`security_filter`) | Điểm vào (Controller) | Re-checks JWE; verifies Gateway secret on partner calls | `[Component: Spring Security]` | HTTPS (từ Gateway) | PP-LOGIN-M01, BE-S03, INT-M03 | ✅ D07 E3, E12 (PQ-61) |
| Booking REST Controller (`booking_rest_controller`) | Điểm vào (Controller) | Serves receptionist booking API from D12 | `[Component: Spring MVC]` | REST | PP-BOOK-S02, PP-MONEY-S01, FE-L04, PP-ROOM-M02 | ✅ API PQ-60; ✅ hành vi lặp lại D07 (PQ-61) |
| Partner Booking Controller (`partner_booking_controller`) | Điểm vào (Controller) | Serves PP-API-09 booking status to Customer Portal | `[Component: Spring MVC]` | REST | PP-API-09, PP-MONEY-M03 | ✅ PP-API-09 trong contract |
| Booking Request Listener (`booking_request_listener`) | Điểm vào (Controller) | Consumes CP and PMS requests as one group | `[Component: Spring Kafka]` | Kafka | PP-BOOK-S01, PP-BOOK-U01, BE-U09, INT-U01 | 📝 D06 §3, §4 (PQ-52) |
| Replica Event Listener (`replica_event_listener`) | Điểm vào (Controller) | Consumes provider, branch and listing changes per shard | `[Component: Spring Kafka]` | Kafka | BE-U02, BE-U03 | 📝 D06 §3 (PQ-52) |
| Booking Scheduler (`booking_scheduler`) | Điểm vào (Controller) | Triggers escrow release and reconciliation runs | `[Component: Spring Scheduling]` | Lịch nội bộ | PP-MONEY-U01, PP-BOOK-U01 | ✅ R13 release ngày check-in (Q-D04-3) · 📝 reconciler D05 §5.3 (PQ-48) |
| Reservation Service (`reservation_service`) | Service | Holds, approves, cancels; stores result in same transaction | `[Component: Spring Boot]` | in-process | PP-BOOK-S01, PP-BOOK-S02, PP-MONEY-S01, PP-DISCOUNT-S02, PP-API-06, PP-ROOM-M02 | ✅ PQ-37 · 📝 SM-08 (HO-M1-03), giao dịch shard D05 (PQ-48) |
| Escrow Service (`escrow_service`) | Service | Holds, releases, refunds funds; derives funds status | `[Component: Spring Boot]` | in-process | PP-MONEY-U01, PP-MONEY-M03 | ✅ R13 (Q-D04-3) · 📝 R13a, SM-09 (HO-M1-03) |
| Replica Projection Service (`replica_projection_service`) | Service | Applies provider, room and listing replicas | `[Component: Spring Boot]` | in-process | BE-U02, BE-U03 | 📝 D05 §6, D06 §6 (PQ-48, PQ-52) |
| Reservation (`reservation_model`) | Domain Model | SM-08 lifecycle, guests, quotes, archive, location | `[Component: Domain Model]` | in-process | PP-BOOK-S02, PP-MONEY-S01, PP-ROOM-M02 | ✅ PQ-13, PQ-37 · 📝 SM-08 (HO-M1-03) |
| Room Night Inventory (`inventory_model`) | Domain Model | SM-07 held and confirmed nights, room replicas | `[Component: Domain Model]` | in-process | PP-BOOK-S02, PP-ROOM-S04 | 📝 SM-07 (HO-M1-03) |
| Escrow Transaction (`escrow_model`) | Domain Model | SM-09 lifecycle, payee, SM-11 funds status | `[Component: Domain Model]` | in-process | PP-MONEY-U01, PP-MONEY-M03 | 📝 SM-09, SM-11 (HO-M1-03) |
| Payment Operation (`payment_model`) | Domain Model | SM-10 PayPal operation with idempotency key | `[Component: Domain Model]` | in-process | PP-MONEY-U01 | 📝 SM-10 (HO-M1-03) |
| Shard Booking Repository (`shard_repository`) | Repository | Maps domain to vn and th shard tables | `[Component: Spring Data JDBC]` | JDBC | BE-U03, PP-BOOK-S02 | ✅ shard PQ-44; 📝 outbox D05 (PQ-48) |
| Booking Directory Repository (`directory_repository`) | Repository | Maps booking and room locations in global | `[Component: Spring Data JDBC]` | JDBC | BE-U03, BE-M07 | 📝 ghi directory trước D05 §5.3 (PQ-48) |
| Shard Routing Cache Client (`routing_cache_client`) | Repository | Caches booking and room shard routes | `[Component: Lettuce]` | RESP | BE-M07, BE-M08 | ✅ Redis PQ-44, PQ-119 |
| Outbox Relay & Applier (`outbox_relay`) | Hạ tầng | Publishes outbox to Kafka; applies global room directory | `[Component: Spring Boot]` | Kafka, JDBC | BE-U02, INT-U02, PP-MONEY-M03 | 📝 D05 §5.3, D06 §6 (PQ-48, PQ-52) |
| PayPal Client (`paypal_client`) | Hạ tầng | Calls PayPal with breaker and idempotency key | `[Component: Resilience4j + HTTP]` | HTTPS | PP-MONEY-U01 | 📝 R13a |
| API Gateway (`api_gateway`) | Ngoài ranh giới | Routes /bookings and partner status to Booking | `[Container: Spring Cloud Gateway]` | HTTPS | BE-U05, BE-U07 | ✅ D07 (PQ-61) |
| Discovery Service x 2 (`discovery_service`) | Ngoài ranh giới | One credential per service | `[Container: Eureka]` | HTTPS | BE-U06 | ✅ D07 E9 (PQ-61) |
| Kafka Broker (`kafka_broker`) | Ngoài ranh giới | Shared with CP; topic ACLs and quotas | `[Container: Kafka KRaft]` | Kafka | BE-U02, BE-U09, INT-U01 | ✅ D03; ✅ quota (CP K75) |
| booking_vn (`booking_vn`) | Ngoài ranh giới | VN booking and escrow | `[Container: PostgreSQL]` | JDBC | BE-U03, PP-BOOK-S02 | ✅ PQ-44, PQ-119 |
| booking_th (`booking_th`) | Ngoài ranh giới | TH booking and escrow | `[Container: PostgreSQL]` | JDBC | BE-U03, PP-BOOK-S02 | ✅ PQ-44, PQ-119 |
| booking_global (`booking_global`) | Ngoài ranh giới | Booking and room directories | `[Container: PostgreSQL]` | JDBC | BE-U03, BE-M07 | ✅ PQ-44, PQ-119 |
| Booking Routing Cache (`booking_routing_cache`) | Ngoài ranh giới | Maps bookings and rooms to shards | `[Container: Redis]` | RESP | BE-M07, BE-M08 | ✅ PQ-44, PQ-119 |
| PayPal Sandbox (`payment_gateway`) | Ngoài ranh giới | Holds escrow, releases and refunds | `[External System: Payment gateway]` | HTTPS | PP-MONEY-U01, ARCH-D02 | ✅ Q-03 (CP làm Authorize + Capture) |
| Customer Portal (`customer_portal`) | Ngoài ranh giới | Books rooms, pays and reads booking status | `[External System: RoomScanner partner]` | Kafka, HTTPS | INT-U01, PP-BOOK-S01, ARCH-D02 | 🤝 contract PR #3; PQ-53 |

**Bảng gán bảng dữ liệu vào Domain Model.** Bốn box Domain Model phủ đủ 11 bảng trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-field-guide|field guide Booking]], cộng hai bảng hạ tầng.

| Domain Model | Bảng | Ghi chú |
|---|---|---|
| Reservation | `reservation`, `reservation_guest`, `booking_quote`, `workflow_archive`, `booking_directory` (global), `request_response` | `request_response` là kết quả cuối, ghi trong cùng giao dịch shard (📝 D06 §4, PQ-52) |
| Room Night Inventory | `room_night_inventory`, `room_replica`, `room_directory_replica` (global) | SM-07 |
| Escrow Transaction | `escrow_transaction`, `provider_replica` (payee) | SM-09, SM-11 |
| Payment Operation | `payment_operation` | SM-10, khóa idempotency `{bookingId}-{type}-{attempt}` |
| (hạ tầng) | outbox (SM-18) | Shard Booking Repository ghi, Outbox Relay & Applier đọc |

## 3. Quan hệ và traceability

| Quan hệ (`id`) | Từ → Tới | Nhãn | Kênh | Requirement |
|---|---|---|---|---|
| `gateway_filter` | API Gateway → Security Filter | Routes /bookings and partner status | HTTPS | BE-U05, PP-BOOK-S02, PP-API-09 |
| `filter_rest` | Security Filter → Booking REST Controller | Delegates verified receptionist calls | in-process | PP-LOGIN-M01, BE-S03 |
| `filter_partner` | Security Filter → Partner Booking Controller | Delegates verified partner calls | in-process | INT-M03, PP-API-09 |
| `rest_reservation` | Booking REST Controller → Reservation Service | Calls list, approve, cancel, archive | in-process | PP-BOOK-S02, PP-MONEY-S01, PP-ROOM-M02 |
| `rest_escrow` | Booking REST Controller → Escrow Service | Calls funds retry | in-process | PP-MONEY-U01 |
| `partner_reservation` | Partner Booking Controller → Reservation Service | Gets booking and funds status | in-process | PP-API-09, PP-MONEY-M03 |
| `listener_reservation` | Booking Request Listener → Reservation Service | Delegates quote, create, cancel, eligibility | in-process | PP-BOOK-S01, PP-BOOK-U01, PP-API-06, BE-U09 |
| `replica_projection` | Replica Event Listener → Replica Projection Service | Delegates replica changes | in-process | BE-U02 |
| `scheduler_escrow` | Booking Scheduler → Escrow Service | Triggers check-in release and PayPal reconciliation | in-process | PP-MONEY-U01, PP-MONEY-M03 |
| `scheduler_reservation` | Booking Scheduler → Reservation Service | Triggers reconciliation | in-process | PP-BOOK-U01 |
| `reservation_escrow` | Reservation Service → Escrow Service | Delegates escrow hold, release, refund | in-process | PP-MONEY-U01, PP-MONEY-S01 |
| `reservation_uses_model` | Reservation Service → Reservation | Uses reservation rules | in-process | PP-BOOK-S02 |
| `reservation_uses_inventory` | Reservation Service → Room Night Inventory | Uses night holds | in-process | PP-BOOK-S02, PP-ROOM-S04 |
| `escrow_uses_model` | Escrow Service → Escrow Transaction | Uses escrow rules | in-process | PP-MONEY-U01 |
| `escrow_uses_payment` | Escrow Service → Payment Operation | Uses payment operations | in-process | PP-MONEY-U01 |
| `projection_uses_inventory` | Replica Projection Service → Room Night Inventory | Uses room replicas | in-process | BE-U02 |
| `projection_uses_escrow` | Replica Projection Service → Escrow Transaction | Uses provider payee | in-process | PP-MONEY-U01 |
| `reservation_shard` | Reservation Service → Shard Booking Repository | Writes one shard transaction | in-process | BE-U03, PP-BOOK-S02 |
| `reservation_directory` | Reservation Service → Booking Directory Repository | Writes booking location first | in-process | BE-U03, BE-M07 |
| `reservation_cache` | Reservation Service → Shard Routing Cache Client | Reads shard routes | in-process | BE-M07, BE-M08 |
| `escrow_shard` | Escrow Service → Shard Booking Repository | Writes escrow and payment state | in-process | PP-MONEY-U01 |
| `escrow_paypal` | Escrow Service → PayPal Client | Calls release and refund | in-process | PP-MONEY-U01 |
| `projection_shard` | Replica Projection Service → Shard Booking Repository | Writes replicas | in-process | BE-U02, BE-U03 |
| `shard_maps_reservation` | Shard Booking Repository → Reservation | Maps reservations and results | JDBC rows | BE-U03 |
| `shard_maps_inventory` | Shard Booking Repository → Room Night Inventory | Maps nights and room replicas | JDBC rows | BE-U03 |
| `shard_maps_escrow` | Shard Booking Repository → Escrow Transaction | Maps escrow and payees | JDBC rows | BE-U03 |
| `shard_maps_payment` | Shard Booking Repository → Payment Operation | Maps payment operations | JDBC rows | BE-U03 |
| `directory_maps_reservation` | Booking Directory Repository → Reservation | Maps booking locations | JDBC rows | BE-M07 |
| `directory_maps_inventory` | Booking Directory Repository → Room Night Inventory | Maps room locations | JDBC rows | BE-M07 |
| `cache_maps_reservation` | Shard Routing Cache Client → Reservation | Maps cached routes | RESP values | BE-M08 |
| `shard_vn` | Shard Booking Repository → booking_vn | Reads and writes VN data | JDBC | BE-U03 |
| `shard_th` | Shard Booking Repository → booking_th | Reads and writes TH data | JDBC | BE-U03 |
| `directory_global` | Booking Directory Repository → booking_global | Reads and writes directories | JDBC | BE-U03, BE-M07 |
| `cache_redis` | Shard Routing Cache Client → Booking Routing Cache | Caches routes | RESP | BE-M08 |
| `relay_shard` | Outbox Relay & Applier → Shard Booking Repository | Reads pending outbox | in-process | BE-U02 |
| `relay_directory` | Outbox Relay & Applier → Booking Directory Repository | Applies room directory | in-process | BE-M07 |
| `relay_kafka` | Outbox Relay & Applier ⇢ Kafka Broker | Publishes outcome, inventory and status events | Kafka | BE-U02, PP-MONEY-M03, PP-ROOM-S04 |
| `kafka_requests` | Kafka Broker ⇢ Booking Request Listener | Sends CP and PMS Integration requests | Kafka, group pp-booking-requests | PP-BOOK-S01, PP-BOOK-U01, BE-U09 |
| `listener_responses` | Booking Request Listener ⇢ Kafka Broker | Publishes responses after commit | Kafka | INT-U02, PP-BOOK-S01 |
| `kafka_replicas` | Kafka Broker ⇢ Replica Event Listener | Sends Account and Catalogue changes | Kafka, group pp-booking-{vn,th} | BE-U02 |
| `paypal_call` | PayPal Client → PayPal Sandbox | Releases or refunds escrow | HTTPS | PP-MONEY-U01, ARCH-D02 |
| `cp_kafka` | Customer Portal ⇢ Kafka Broker | Exchanges rs.booking.* messages | Kafka | INT-U01, INT-U02, PP-BOOK-S01 |
| `cp_gateway` | Customer Portal → API Gateway | Gets booking status with partner key | HTTPS | PP-API-09, INT-M03 |
| `booking_discovery` | Booking Service → Discovery Service x 2 | Registers / sends heartbeat | HTTPS | BE-U06 |

**Luồng chính trên sơ đồ.**

| Luồng | Đường đi | Requirement |
|---|---|---|
| CP tạo, hủy, báo giá, kiểm điều kiện | Customer Portal → Kafka → Booking Request Listener → Reservation Service → Booking Directory Repository (ghi vị trí trước) → Shard Booking Repository (một giao dịch shard: tồn kho, booking, kết quả, outbox). Sau commit, Booking Request Listener publish response, chờ Kafka ack rồi commit offset; sự kiện `rs.booking.outcome`, `pp.booking.inventory-changed` đi qua Outbox Relay & Applier → Kafka | PP-BOOK-S01, PP-BOOK-S02, PP-API-06, PP-DISCOUNT-S02, INT-U01, INT-U02 (📝 D05 §5.3, D06 §4) |
| Lễ tân duyệt, hủy, archive | API Gateway → Security Filter → Booking REST Controller → Reservation Service → Shard Booking Repository | PP-BOOK-S02, PP-MONEY-S01 |
| Escrow 🎁 | Reservation Service → Escrow Service: tạo escrow `HELD` khi tạo booking (SM-09 T1), refund khi hủy (T4), release khi lễ tân duyệt từ ngày check-in (T2). Booking Scheduler → Escrow Service: release đầu ngày check-in và đối soát thao tác `UNKNOWN`. Booking REST Controller → Escrow Service: thử lại khi `FAILED` (T7). Escrow Service → PayPal Client → PayPal Sandbox; trạng thái tiền về CP qua outbox | PP-MONEY-U01, PP-MONEY-M03 (R13, R13a, SM-09, SM-10) |
| CP tra trạng thái | Customer Portal → API Gateway → Security Filter → Partner Booking Controller → Reservation Service | PP-API-09, INT-M03 |
| Booking từ PMS | PMS Integration → Kafka → Booking Request Listener → Reservation Service; kết quả và `pp.booking.status-changed` qua Outbox Relay & Applier | BE-U09, PP-PMS-S02 (📝 D06 §7, PQ-55) |
| Bản sao | Account, Catalogue → Kafka → Replica Event Listener → Replica Projection Service → Shard Booking Repository | BE-U02, BE-U03 |
| Failover | API Gateway chọn instance khỏe; Booking Request Listener chia partition trong group `pp-booking-requests` | PP-BOOK-U01 (✅ D07 §8, PQ-61) |

## 4. API REST cho frontend (PQ-60)

✅ Tran Nhat Minh xác nhận ở D10, 2026-11-26: giữ bộ API mà [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough#5. API đề xuất cho frontend|D12 §5]] đề xuất. Booking REST Controller phục vụ các API này qua API Gateway, tiền tố `/api/v1`, danh tính JWE. Contract với CP không chứa API này.

| API | Việc | Lỗi riêng |
|---|---|---|
| `GET /bookings?list=&branchId=&cursor=&limit=` | Một trang danh sách, keyset | `DATA_SHARD_UNAVAILABLE` khi cả hai shard lỗi; trang có `unavailableCountries` khi một shard lỗi |
| `GET /bookings/{bookingId}` | Chi tiết | `404` |
| `POST /bookings/{bookingId}/approval` | Duyệt | `409 VERSION_CONFLICT`, `409 INVALID_STATE` |
| `POST /bookings/{bookingId}/cancellation` | Hủy, có `reason` | như trên, `FUNDS_RELEASED` (PQ-37; lỗi nội bộ theo SM-08 T7, mã HTTP chưa có trong SDD §9) |
| `PUT` / `DELETE /bookings/{bookingId}/workflow-archive` | Archive / khôi phục | `409 INVALID_STATE` |
| `POST /bookings/{bookingId}/funds-retry` | Tạo thao tác tiền mới khi `FAILED` (SM-09 T7) | `409 INVALID_STATE` |

D10 bổ sung ba hành vi, lấy từ D07 §8 (✅ PQ-61):

1. **Lặp lại an toàn.** Gửi lại duyệt hoặc hủy cho một booking **đã ở trạng thái đích** thì trả trạng thái hiện tại với `200`, không tạo hiệu ứng lần hai và không báo lỗi.
2. **`409 VERSION_CONFLICT` chỉ khi** `If-Match` lệch `version` **và** booking chưa ở trạng thái đích. Phản hồi kèm trạng thái mới để frontend vẽ lại.
3. **Hết thời gian chờ khi ghi.** Gateway không tự gửi lại và trả `504 OUTCOME_UNKNOWN`; frontend đọc lại bằng `GET /bookings/{bookingId}` rồi mới cho bấm tiếp.

Mọi thao tác ghi gửi `If-Match: <version>`; phản hồi luôn có `allowedActions` để frontend bật nút, còn backend vẫn kiểm lại luật khi nhận thao tác.

## 5. Spec

Mã element ngoài ranh giới thống nhất với D08. Mỗi element và quan hệ có `covers`. Mũi tên trên sơ đồ có `customData.relId` bằng `id` của quan hệ. `label` và `tech` ghi mô tả đầy đủ và công nghệ của quan hệ.

```json
{
 "title": "[Component Diagram] Provider Portal - Booking Service",
 "elements": [
  {
   "id": "booking_service",
   "kind": "boundary",
   "name": "Booking Service",
   "tech": "Spring Boot",
   "desc": "Container boundary, 2 instances (D08)",
   "covers": [
    "ARCH-D02",
    "PP-BOOK-U01"
   ]
  },
  {
   "id": "security_filter",
   "kind": "component",
   "layer": "entry",
   "parent": "booking_service",
   "name": "Security Filter",
   "tech": "Spring Security",
   "desc": "Re-checks JWE; verifies Gateway secret on partner calls",
   "covers": [
    "PP-LOGIN-M01",
    "BE-S03",
    "INT-M03"
   ]
  },
  {
   "id": "booking_rest_controller",
   "kind": "component",
   "layer": "entry",
   "parent": "booking_service",
   "name": "Booking REST Controller",
   "tech": "Spring MVC",
   "desc": "Serves receptionist booking API from D12",
   "covers": [
    "PP-BOOK-S02",
    "PP-MONEY-S01",
    "FE-L04",
    "PP-ROOM-M02"
   ]
  },
  {
   "id": "partner_booking_controller",
   "kind": "component",
   "layer": "entry",
   "parent": "booking_service",
   "name": "Partner Booking Controller",
   "tech": "Spring MVC",
   "desc": "Serves PP-API-09 booking status to Customer Portal",
   "covers": [
    "PP-API-09",
    "PP-MONEY-M03"
   ]
  },
  {
   "id": "booking_request_listener",
   "kind": "component",
   "layer": "entry",
   "parent": "booking_service",
   "name": "Booking Request Listener",
   "tech": "Spring Kafka",
   "desc": "Consumes CP and PMS requests as one group",
   "covers": [
    "PP-BOOK-S01",
    "PP-BOOK-U01",
    "BE-U09",
    "INT-U01"
   ]
  },
  {
   "id": "replica_event_listener",
   "kind": "component",
   "layer": "entry",
   "parent": "booking_service",
   "name": "Replica Event Listener",
   "tech": "Spring Kafka",
   "desc": "Consumes provider, branch and listing changes per shard",
   "covers": [
    "BE-U02",
    "BE-U03"
   ]
  },
  {
   "id": "booking_scheduler",
   "kind": "component",
   "layer": "entry",
   "parent": "booking_service",
   "name": "Booking Scheduler",
   "tech": "Spring Scheduling",
   "desc": "Triggers escrow release and reconciliation runs",
   "covers": [
    "PP-MONEY-U01",
    "PP-BOOK-U01"
   ]
  },
  {
   "id": "reservation_service",
   "kind": "component",
   "layer": "service",
   "parent": "booking_service",
   "name": "Reservation Service",
   "tech": "Spring Boot",
   "desc": "Holds, approves, cancels; stores result in same transaction",
   "covers": [
    "PP-BOOK-S01",
    "PP-BOOK-S02",
    "PP-MONEY-S01",
    "PP-DISCOUNT-S02",
    "PP-API-06",
    "PP-ROOM-M02"
   ]
  },
  {
   "id": "escrow_service",
   "kind": "component",
   "layer": "service",
   "parent": "booking_service",
   "name": "Escrow Service",
   "tech": "Spring Boot",
   "desc": "Holds, releases, refunds funds; derives funds status",
   "covers": [
    "PP-MONEY-U01",
    "PP-MONEY-M03"
   ]
  },
  {
   "id": "replica_projection_service",
   "kind": "component",
   "layer": "service",
   "parent": "booking_service",
   "name": "Replica Projection Service",
   "tech": "Spring Boot",
   "desc": "Applies provider, room and listing replicas",
   "covers": [
    "BE-U02",
    "BE-U03"
   ]
  },
  {
   "id": "reservation_model",
   "kind": "component",
   "layer": "domain",
   "parent": "booking_service",
   "name": "Reservation",
   "tech": "Domain Model",
   "desc": "SM-08 lifecycle, guests, quotes, archive, location",
   "covers": [
    "PP-BOOK-S02",
    "PP-MONEY-S01",
    "PP-ROOM-M02"
   ]
  },
  {
   "id": "inventory_model",
   "kind": "component",
   "layer": "domain",
   "parent": "booking_service",
   "name": "Room Night Inventory",
   "tech": "Domain Model",
   "desc": "SM-07 held and confirmed nights, room replicas",
   "covers": [
    "PP-BOOK-S02",
    "PP-ROOM-S04"
   ]
  },
  {
   "id": "escrow_model",
   "kind": "component",
   "layer": "domain",
   "parent": "booking_service",
   "name": "Escrow Transaction",
   "tech": "Domain Model",
   "desc": "SM-09 lifecycle, payee, SM-11 funds status",
   "covers": [
    "PP-MONEY-U01",
    "PP-MONEY-M03"
   ]
  },
  {
   "id": "payment_model",
   "kind": "component",
   "layer": "domain",
   "parent": "booking_service",
   "name": "Payment Operation",
   "tech": "Domain Model",
   "desc": "SM-10 PayPal operation with idempotency key",
   "covers": [
    "PP-MONEY-U01"
   ]
  },
  {
   "id": "shard_repository",
   "kind": "component",
   "layer": "repository",
   "parent": "booking_service",
   "name": "Shard Booking Repository",
   "tech": "Spring Data JDBC",
   "desc": "Maps domain to vn and th shard tables",
   "covers": [
    "BE-U03",
    "PP-BOOK-S02"
   ]
  },
  {
   "id": "directory_repository",
   "kind": "component",
   "layer": "repository",
   "parent": "booking_service",
   "name": "Booking Directory Repository",
   "tech": "Spring Data JDBC",
   "desc": "Maps booking and room locations in global",
   "covers": [
    "BE-U03",
    "BE-M07"
   ]
  },
  {
   "id": "routing_cache_client",
   "kind": "component",
   "layer": "repository",
   "parent": "booking_service",
   "name": "Shard Routing Cache Client",
   "tech": "Lettuce",
   "desc": "Caches booking and room shard routes",
   "covers": [
    "BE-M07",
    "BE-M08"
   ]
  },
  {
   "id": "outbox_relay",
   "kind": "component",
   "layer": "infra",
   "parent": "booking_service",
   "name": "Outbox Relay & Applier",
   "tech": "Spring Boot",
   "desc": "Publishes outbox to Kafka; applies global room directory",
   "covers": [
    "BE-U02",
    "INT-U02",
    "PP-MONEY-M03"
   ]
  },
  {
   "id": "paypal_client",
   "kind": "component",
   "layer": "infra",
   "parent": "booking_service",
   "name": "PayPal Client",
   "tech": "Resilience4j + HTTP",
   "desc": "Calls PayPal with breaker and idempotency key",
   "covers": [
    "PP-MONEY-U01"
   ]
  },
  {
   "id": "api_gateway",
   "kind": "container",
   "name": "API Gateway",
   "tech": "Spring Cloud Gateway",
   "desc": "Routes /bookings and partner status to Booking",
   "covers": [
    "BE-U05",
    "BE-U07"
   ]
  },
  {
   "id": "discovery_service",
   "kind": "container",
   "name": "Discovery Service x 2",
   "tech": "Eureka",
   "desc": "One credential per service",
   "covers": [
    "BE-U06"
   ]
  },
  {
   "id": "kafka_broker",
   "kind": "container",
   "name": "Kafka Broker",
   "tech": "Kafka KRaft",
   "desc": "Shared with CP; topic ACLs and quotas",
   "covers": [
    "BE-U02",
    "BE-U09",
    "INT-U01"
   ]
  },
  {
   "id": "booking_vn",
   "kind": "container",
   "name": "booking_vn",
   "tech": "PostgreSQL",
   "desc": "VN booking and escrow",
   "covers": [
    "BE-U03",
    "PP-BOOK-S02"
   ]
  },
  {
   "id": "booking_th",
   "kind": "container",
   "name": "booking_th",
   "tech": "PostgreSQL",
   "desc": "TH booking and escrow",
   "covers": [
    "BE-U03",
    "PP-BOOK-S02"
   ]
  },
  {
   "id": "booking_global",
   "kind": "container",
   "name": "booking_global",
   "tech": "PostgreSQL",
   "desc": "Booking and room directories",
   "covers": [
    "BE-U03",
    "BE-M07"
   ]
  },
  {
   "id": "booking_routing_cache",
   "kind": "container",
   "name": "Booking Routing Cache",
   "tech": "Redis",
   "desc": "Maps bookings and rooms to shards",
   "covers": [
    "BE-M07",
    "BE-M08"
   ]
  },
  {
   "id": "payment_gateway",
   "kind": "system",
   "name": "PayPal Sandbox",
   "tech": "Payment gateway",
   "desc": "Holds escrow, releases and refunds",
   "covers": [
    "PP-MONEY-U01",
    "ARCH-D02"
   ]
  },
  {
   "id": "customer_portal",
   "kind": "system",
   "name": "Customer Portal",
   "tech": "RoomScanner partner",
   "desc": "Books rooms, pays and reads booking status",
   "covers": [
    "INT-U01",
    "PP-BOOK-S01",
    "ARCH-D02"
   ]
  }
 ],
 "rels": [
  {
   "id": "gateway_filter",
   "from": "api_gateway",
   "to": "security_filter",
   "label": "Routes /bookings and partner status",
   "tech": "HTTPS",
   "async": false,
   "covers": [
    "BE-U05",
    "PP-BOOK-S02",
    "PP-API-09"
   ]
  },
  {
   "id": "filter_rest",
   "from": "security_filter",
   "to": "booking_rest_controller",
   "label": "Delegates verified receptionist calls",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-LOGIN-M01",
    "BE-S03"
   ]
  },
  {
   "id": "filter_partner",
   "from": "security_filter",
   "to": "partner_booking_controller",
   "label": "Delegates verified partner calls",
   "tech": "in-process",
   "async": false,
   "covers": [
    "INT-M03",
    "PP-API-09"
   ]
  },
  {
   "id": "rest_reservation",
   "from": "booking_rest_controller",
   "to": "reservation_service",
   "label": "Calls list, approve, cancel, archive",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-BOOK-S02",
    "PP-MONEY-S01",
    "PP-ROOM-M02"
   ]
  },
  {
   "id": "rest_escrow",
   "from": "booking_rest_controller",
   "to": "escrow_service",
   "label": "Calls funds retry",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-MONEY-U01"
   ]
  },
  {
   "id": "partner_reservation",
   "from": "partner_booking_controller",
   "to": "reservation_service",
   "label": "Gets booking and funds status",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-API-09",
    "PP-MONEY-M03"
   ]
  },
  {
   "id": "listener_reservation",
   "from": "booking_request_listener",
   "to": "reservation_service",
   "label": "Delegates quote, create, cancel, eligibility",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-BOOK-S01",
    "PP-BOOK-U01",
    "PP-API-06",
    "BE-U09"
   ]
  },
  {
   "id": "replica_projection",
   "from": "replica_event_listener",
   "to": "replica_projection_service",
   "label": "Delegates replica changes",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U02"
   ]
  },
  {
   "id": "scheduler_escrow",
   "from": "booking_scheduler",
   "to": "escrow_service",
   "label": "Triggers check-in release and PayPal reconciliation",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-MONEY-U01",
    "PP-MONEY-M03"
   ]
  },
  {
   "id": "scheduler_reservation",
   "from": "booking_scheduler",
   "to": "reservation_service",
   "label": "Triggers reconciliation",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-BOOK-U01"
   ]
  },
  {
   "id": "reservation_escrow",
   "from": "reservation_service",
   "to": "escrow_service",
   "label": "Delegates escrow hold, release, refund",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-MONEY-U01",
    "PP-MONEY-S01"
   ]
  },
  {
   "id": "reservation_uses_model",
   "from": "reservation_service",
   "to": "reservation_model",
   "label": "Uses reservation rules",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-BOOK-S02"
   ]
  },
  {
   "id": "reservation_uses_inventory",
   "from": "reservation_service",
   "to": "inventory_model",
   "label": "Uses night holds",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-BOOK-S02",
    "PP-ROOM-S04"
   ]
  },
  {
   "id": "escrow_uses_model",
   "from": "escrow_service",
   "to": "escrow_model",
   "label": "Uses escrow rules",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-MONEY-U01"
   ]
  },
  {
   "id": "escrow_uses_payment",
   "from": "escrow_service",
   "to": "payment_model",
   "label": "Uses payment operations",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-MONEY-U01"
   ]
  },
  {
   "id": "projection_uses_inventory",
   "from": "replica_projection_service",
   "to": "inventory_model",
   "label": "Uses room replicas",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U02"
   ]
  },
  {
   "id": "projection_uses_escrow",
   "from": "replica_projection_service",
   "to": "escrow_model",
   "label": "Uses provider payee",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-MONEY-U01"
   ]
  },
  {
   "id": "reservation_shard",
   "from": "reservation_service",
   "to": "shard_repository",
   "label": "Writes one shard transaction",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U03",
    "PP-BOOK-S02"
   ]
  },
  {
   "id": "reservation_directory",
   "from": "reservation_service",
   "to": "directory_repository",
   "label": "Writes booking location first",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U03",
    "BE-M07"
   ]
  },
  {
   "id": "reservation_cache",
   "from": "reservation_service",
   "to": "routing_cache_client",
   "label": "Reads shard routes",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-M07",
    "BE-M08"
   ]
  },
  {
   "id": "escrow_shard",
   "from": "escrow_service",
   "to": "shard_repository",
   "label": "Writes escrow and payment state",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-MONEY-U01"
   ]
  },
  {
   "id": "escrow_paypal",
   "from": "escrow_service",
   "to": "paypal_client",
   "label": "Calls release and refund",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-MONEY-U01"
   ]
  },
  {
   "id": "projection_shard",
   "from": "replica_projection_service",
   "to": "shard_repository",
   "label": "Writes replicas",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U02",
    "BE-U03"
   ]
  },
  {
   "id": "shard_maps_reservation",
   "from": "shard_repository",
   "to": "reservation_model",
   "label": "Maps reservations and results",
   "tech": "JDBC rows",
   "async": false,
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "shard_maps_inventory",
   "from": "shard_repository",
   "to": "inventory_model",
   "label": "Maps nights and room replicas",
   "tech": "JDBC rows",
   "async": false,
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "shard_maps_escrow",
   "from": "shard_repository",
   "to": "escrow_model",
   "label": "Maps escrow and payees",
   "tech": "JDBC rows",
   "async": false,
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "shard_maps_payment",
   "from": "shard_repository",
   "to": "payment_model",
   "label": "Maps payment operations",
   "tech": "JDBC rows",
   "async": false,
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "directory_maps_reservation",
   "from": "directory_repository",
   "to": "reservation_model",
   "label": "Maps booking locations",
   "tech": "JDBC rows",
   "async": false,
   "covers": [
    "BE-M07"
   ]
  },
  {
   "id": "directory_maps_inventory",
   "from": "directory_repository",
   "to": "inventory_model",
   "label": "Maps room locations",
   "tech": "JDBC rows",
   "async": false,
   "covers": [
    "BE-M07"
   ]
  },
  {
   "id": "cache_maps_reservation",
   "from": "routing_cache_client",
   "to": "reservation_model",
   "label": "Maps cached routes",
   "tech": "RESP values",
   "async": false,
   "covers": [
    "BE-M08"
   ]
  },
  {
   "id": "shard_vn",
   "from": "shard_repository",
   "to": "booking_vn",
   "label": "Reads and writes VN data",
   "tech": "JDBC",
   "async": false,
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "shard_th",
   "from": "shard_repository",
   "to": "booking_th",
   "label": "Reads and writes TH data",
   "tech": "JDBC",
   "async": false,
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "directory_global",
   "from": "directory_repository",
   "to": "booking_global",
   "label": "Reads and writes directories",
   "tech": "JDBC",
   "async": false,
   "covers": [
    "BE-U03",
    "BE-M07"
   ]
  },
  {
   "id": "cache_redis",
   "from": "routing_cache_client",
   "to": "booking_routing_cache",
   "label": "Caches routes",
   "tech": "RESP",
   "async": false,
   "covers": [
    "BE-M08"
   ]
  },
  {
   "id": "relay_shard",
   "from": "outbox_relay",
   "to": "shard_repository",
   "label": "Reads pending outbox",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U02"
   ]
  },
  {
   "id": "relay_directory",
   "from": "outbox_relay",
   "to": "directory_repository",
   "label": "Applies room directory",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-M07"
   ]
  },
  {
   "id": "relay_kafka",
   "from": "outbox_relay",
   "to": "kafka_broker",
   "label": "Publishes outcome, inventory and status events",
   "tech": "Kafka",
   "async": true,
   "covers": [
    "BE-U02",
    "PP-MONEY-M03",
    "PP-ROOM-S04"
   ]
  },
  {
   "id": "kafka_requests",
   "from": "kafka_broker",
   "to": "booking_request_listener",
   "label": "Sends CP and PMS Integration requests",
   "tech": "Kafka, group pp-booking-requests",
   "async": true,
   "covers": [
    "PP-BOOK-S01",
    "PP-BOOK-U01",
    "BE-U09"
   ]
  },
  {
   "id": "listener_responses",
   "from": "booking_request_listener",
   "to": "kafka_broker",
   "label": "Publishes responses after commit",
   "tech": "Kafka",
   "async": true,
   "covers": [
    "INT-U02",
    "PP-BOOK-S01"
   ]
  },
  {
   "id": "kafka_replicas",
   "from": "kafka_broker",
   "to": "replica_event_listener",
   "label": "Sends Account and Catalogue changes",
   "tech": "Kafka, group pp-booking-{vn,th}",
   "async": true,
   "covers": [
    "BE-U02"
   ]
  },
  {
   "id": "paypal_call",
   "from": "paypal_client",
   "to": "payment_gateway",
   "label": "Releases or refunds escrow",
   "tech": "HTTPS",
   "async": false,
   "covers": [
    "PP-MONEY-U01",
    "ARCH-D02"
   ]
  },
  {
   "id": "cp_kafka",
   "from": "customer_portal",
   "to": "kafka_broker",
   "label": "Exchanges rs.booking.* messages",
   "tech": "Kafka",
   "async": true,
   "covers": [
    "INT-U01",
    "INT-U02",
    "PP-BOOK-S01"
   ]
  },
  {
   "id": "cp_gateway",
   "from": "customer_portal",
   "to": "api_gateway",
   "label": "Gets booking status with partner key",
   "tech": "HTTPS",
   "async": false,
   "covers": [
    "PP-API-09",
    "INT-M03"
   ]
  },
  {
   "id": "booking_discovery",
   "from": "booking_service",
   "to": "discovery_service",
   "label": "Registers / sends heartbeat",
   "tech": "HTTPS",
   "async": false,
   "covers": [
    "BE-U06"
   ]
  }
 ]
}
```

## 6. Design discussion

### 1. Cloud data migration

Ba PostgreSQL và Redis của Booking đặt ở Máy 6 theo D05 và PQ-119 (✅), cùng vùng GCP với các service, nên lời gọi JDBC và RESP không đi ra internet. PayPal Sandbox là dịch vụ bên ngoài: Booking chỉ gửi mã booking, số tiền, tiền tệ và payee, không gửi thông tin thẻ, vì CP làm Authorize và Capture (Q-03). Escrow phụ thuộc vào kết nối ra ngoài tới PayPal, nên lỗi mạng được xử lý bằng breaker và trạng thái `PENDING` thay vì chặn thao tác của lễ tân.

### 2. Deployment strategy

Booking Service chạy 2 instance ở Máy 1 và Máy 2 theo D03 và PLAN-M2-01; mọi component trong sơ đồ nằm trong cùng một process Spring Boot nên được triển khai cùng nhau. Booking Scheduler chạy ở cả hai instance, nên job release và reconciler phải an toàn khi chạy song song: mỗi lần chạy khóa theo bản ghi và dùng khóa idempotency của PayPal (📝 R13a). Môi trường, pipeline và cách phát hành theo D15.

### 3. Resilience

**Kafka.** Booking Request Listener nhận `rs.booking.*.request` và `pp.pms.*.request` trong một group `pp-booking-requests`; khi một instance chết, partition chuyển sang instance kia (PP-BOOK-U01). Kết quả cuối, thay đổi tồn kho và outbox ghi trong **một giao dịch shard**, nên gửi lại cùng `orderId` hoặc `cancel-{bookingId}` nhận đúng kết quả đã lưu; offset chỉ commit sau khi Kafka xác nhận (📝 D06 §4, PQ-52). Replica Event Listener dùng group theo shard `pp-booking-{vn,th}`. Retry và DLT theo D06 §5.

**Circuit breaker.** PayPal Client bọc mọi lời gọi PayPal bằng Resilience4j: timeout 5 s, cửa sổ 10 lời gọi, mở khi lỗi từ 50%, chờ 30 s, 2 lời gọi thử; lỗi `4xx` không tính (📝 R13a). Khi breaker mở, lễ tân vẫn duyệt hoặc hủy được, Escrow Service ghi thao tác tiền `REQUESTED` và CP thấy `funds.status = PENDING`. Breaker theo từng instance và gửi lại một lần ở Gateway thuộc D07 (✅ PQ-61).

**Rate limiting.** Thực hiện ở API Gateway theo IP, partner key và `providerId` (✅ D07 §5); Booking không đếm lại. Chiều Kafka dùng quota byte theo principal `pp-booking` (✅ CP K75).

**Replication.** Service có 2 instance; PostgreSQL không có standby (✅ PQ-44). Readiness của Booking không gồm trạng thái từng shard, nên `booking_vn` chết không làm Gateway loại cả hai instance; request cho shard đó nhận `503 DATA_SHARD_UNAVAILABLE` (✅ D07 §4.3).

### 4. Observability

Theo dõi consumer lag của `pp-booking-requests` và `pp-booking-{vn,th}`, số bản ghi outbox `PENDING` và tuổi bản ghi cũ nhất, số thao tác tiền `FAILED`, trạng thái breaker `paypal` và số booking reconciler phải đối soát (📝 D06 §5, D05 §9). `X-Request-Id` từ Gateway được ghi vào log của Booking để nối log.

Công cụ giám sát là Cloud Monitoring, Cloud Logging và Ops Agent (✅ [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09]]):

- **Số đo và dashboard.** Booking xuất số đo ứng dụng qua OpenTelemetry; Ops Agent trên Máy 1 và 2 gửi vào Cloud Monitoring. Consumer lag lấy từ phép đo offset Kafka theo group và partition.
- **Cảnh báo và SLO.** SLO **đề xuất**, chưa đo ([[technical-documents/c4/01-context-provider-portal#5.4. Observability|C4 Context §5.4]]): giao kết quả booking cho CP trong 30 s và không mất message `rs.booking.outcome`, lấy tuổi outbox làm tín hiệu sớm. Message mới vào DLT của Booking phát log có cấu trúc để tạo cảnh báo theo log; cảnh báo outbox dựa trên tuổi bản ghi chưa publish lâu nhất. Ngưỡng đo ở GĐ2.
- **Tra log.** Trong Cloud Logging, lọc theo `X-Request-Id` cho HTTP và `correlationId` cho Kafka.
- **Giới hạn trace.** M2 lần theo luồng giữa các service bằng log tương quan, chưa có distributed tracing.

### 5. Multi-tenancy

Not needed: Provider Portal phục vụ các provider trong cùng một sản phẩm, không bán cho nhiều tổ chức có dữ liệu cô lập. Quyền sở hữu booking theo provider được kiểm ở tầng Service (Reservation Service), và shard theo quốc gia của chỗ ở là phân vùng dữ liệu, không phải tenant.

### 6. Security service

Danh tính do Account Service phát dưới dạng JWE (✅ D07 E2 về nơi giữ token). Gateway kiểm token và tra Token Revocation Store; Security Filter của Booking **kiểm lại** JWE (chữ ký bên trong, `aud`, `exp`, role) và kiểm secret `X-Gateway-Auth` cho đường partner (✅ D07 E3, E12, PQ-61). Security Filter **không** đọc Token Revocation Store: theo D07 §3 chỉ Gateway làm việc đó, nên sơ đồ không có container này. Quyền sở hữu bản ghi kiểm ở Reservation Service. Booking dùng user PostgreSQL riêng cho từng kho, user Redis `pp-booking` chỉ trên `booking:*`, `room:*`, và principal Kafka `pp-booking` (✅ SDD Edge §7; 📝 D06 §8). Secret PayPal và secret Gateway là biến môi trường, khai báo ở DevOps registry trước GĐ3.

### 7. Instances and scaling

Container Booking Service chạy **2 instance** cố định (D03, D08); hai instance dùng chung ba PostgreSQL và một Redis. Component không có số instance riêng (MI-8). Các container ngoài ranh giới giữ số instance của D08: API Gateway x 1, Discovery Service x 2, Kafka Broker x 1, mỗi kho x 1. Trên sơ đồ, `Discovery Service x 2` vẽ hai box chồng lệch (MI-1 → MI-3, MI-9); các container ngoài ranh giới khác có 1 instance.

## 7. Checklist C4

| Kiểm | Kết quả |
|---|---|
| Đúng level | Component diagram của một container; container khác chỉ là box trừu tượng, không mở bên trong (ARCH-D04) |
| L1 | Mọi điểm vào (trừ Security Filter) gọi ít nhất một Service; Security Filter chỉ chuyển cho hai REST controller; mọi Service dùng Domain Model và gọi Repository; mọi Repository ánh xạ Domain Model và đọc ghi một kho; không điểm vào nào gọi thẳng Repository; Domain Model không gọi ra ngoài |
| Lệch L1 chấp nhận | Outbox Relay & Applier là poller chủ động, gọi thẳng Repository và Kafka mà không qua Service, theo mẫu relay của [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]] (relay và applier là component BE). PayPal Client chỉ được Escrow Service gọi |
| L2 | Booking Service → Discovery Service "Registers / sends heartbeat [HTTPS]". Mũi tên Gateway → Discovery "Resolves service instances" là quan hệ giữa hai container, đã có ở D08 nên không vẽ lại ở đây |
| Multi-instance | `Discovery Service x 2` hai box chồng lệch; boundary Booking Service x 2 và component không vẽ chồng (MI-8) |
| ARCH-D02 | Component nói chuyện với nhau, với đối tác Customer Portal (Kafka, PP-API-09) và với hệ thống ngoài PayPal Sandbox |
| ARCH-D05 | Mỗi box có tên, `[Kind: Technology]` và trách nhiệm. Mũi tên có nhãn động từ ngắn. Công nghệ của từng quan hệ ghi ở §5. |
| Kết nối | Đồ thị liên thông khi tính quan hệ chứa component. Cả 44 mũi tên bind đúng hai đầu theo spec ở §5. |
| Trình bày | Bốn khung có khoảng đệm quanh các component theo tầng trong spec. Bản Excalidraw và SVG khớp đủ 44 mũi tên nét liền và nhãn phía trên đường nối. |
| API frontend | Đã đối chiếu với D12 §5; PQ-60 đóng (§4) |

## 🔗 Liên kết kiến thức

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Walkthrough]]
- [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale|Rationale 08 - Booking Service Component]]
- [[technical-documents/c4/02-container-provider-portal|D08 Backend Container]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.3. Tạo booking và gửi lại|D05 §5.3]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4. Request/response, thời gian và idempotency|D06 §4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#8. Booking failover|D07 §8]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]] · [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka Catalog]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#R13a - Circuit breaker cho lời gọi PayPal (release / refund)|Rationale R13a]]
- [[technical-documents/c4/06-component-booking-components|D12 Booking Components (frontend)]]
- [[c4-rules/01-c4-modeling-rules|C4 Modeling Rules]] · [[c4-rules/03-excalidraw-c4-drawing|Excalidraw C4 Drawing]]
