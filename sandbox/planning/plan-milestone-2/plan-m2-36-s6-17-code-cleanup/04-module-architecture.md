---
id: PLAN-M2-36
tags: [planning, milestone-2, sprint-6, backend, architecture, refactor, pps]
aliases: [Module architecture backend, Kiến trúc thư mục backend]
status: proposed
created: 2026-12-28
updated: 2026-12-28
---
# 🏛️ S6-17 - Module architecture của service backend

> [!abstract] TL;DR
> Giữ bốn tầng L1 đúng như D10, D11 và D20. Bỏ hai thư mục khó hiểu `worker` và `helper`, thay bằng thư mục **mang tên component trong spec**: `listener`, `scheduler`, `messaging`. Không thêm, bớt component nào của design. Code đã xong trên 6 draft PR (mục 7), **chưa merge, chưa deploy**.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/00-index|🏠 PLAN-M2-36]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/01-scope-and-rules|Phạm vi và quy tắc]]

## 0. Phạm vi áp dụng

**Áp dụng cho 6 service**, mỗi service một PR: 5 service đã có code thì **chuyển**, PMS Integration thì **init** (dựng khung từ đầu).

| Service | Domain | Cách làm | Có component diagram |
|---|---|---|---|
| Booking | I05 Bookings | Chuyển | D10 |
| Catalogue | I03 Properties, I04 Discounts | Chuyển | D20 |
| Search | I03 Search | Chuyển | Không, theo luật L1 |
| Rating | I06 Ratings | Chuyển | Không, theo luật L1 |
| Event Notification | I06 Event | Chuyển | Không, theo luật L1 |
| PMS Integration | PMS | **Init module architecture** (mục 6) | D11 |

**Không áp dụng trong đợt này:**

| Repo | Vì sao |
|---|---|
| Account | Lớn hơn, đang chia thêm theo nghiệp vụ trong từng tầng (`service/auth`, `service/profile`); đổi là một việc riêng |
| Gateway, Discovery | Hạ tầng, không có bốn tầng nghiệp vụ |

## 1. Cấu trúc

Ví dụ lấy từ Booking.

```text
booking/
│
│  ── ĐIỂM VÀO: ai đánh thức service? ──────────────────────────────
├── controller/     Web gọi. Đọc request, gọi service, trả JSON
│   │                 vd: BookingController (POST /bookings/{id}/approval)
│   └── http/       Class phụ cho controller, không có URL
│                     vd: CurrentProvider (provider nào đang gọi)
│                         ApiExceptionHandler (lỗi Java → 409 + JSON)
├── listener/       Kafka gọi. Đọc tin, gọi service
│                     vd: CpRequestListener (CP gửi yêu cầu đặt phòng)
├── scheduler/      Đồng hồ gọi. Tới giờ thì gọi service
│                     vd: BookingScheduler (gửi các khoản hoàn tiền đang chờ)
│
│  ── NGHIỆP VỤ: làm gì, có được phép không? ───────────────────────
├── service/        Các bước phải làm, trong một transaction
│                     vd: FrontDeskService.approve()
├── domain/         Dữ liệu và luật nghiệp vụ, không biết SQL hay HTTP
│                     vd: Booking.allowedActions() (đã hủy thì không duyệt được)
│
│  ── RA NGOÀI: lưu ở đâu, báo cho ai? ─────────────────────────────
├── repository/     Đọc, ghi database; chọn shard VN hay TH
│                     vd: BookingRepository, ShardRegistry
├── messaging/      Gửi tin Kafka qua outbox; giữ lại tin hỏng
│                     vd: BookingEvents, OutboxRelay, MessageQuarantine
├── client/         Gọi hệ thống ngoài
│                     vd: paypal/PayPalGateway (hoàn tiền cho khách)
│
│  ── PHỤ TRỢ ──────────────────────────────────────────────────────
├── dto/            Hình dạng dữ liệu vào ra, không có luật nghiệp vụ
│                     vd: request/CancelInput, response/BookingView,
│                         message/CpRequests (tin Kafka của CP)
├── config/         Cấu hình Spring lúc khởi động
│                     vd: KafkaConsumerConfig, BookingConfig
└── seed/           Tạo dữ liệu mẫu cho demo, chỉ chạy khi bật pps.seed.enabled
                      vd: BookingSeeder
```

**Một request đi qua các thư mục: lễ tân duyệt booking**

| Bước | Thư mục | Class | Làm gì |
|---|---|---|---|
| 1 | `controller` | `BookingController` | Nhận `POST /api/v1/bookings/{id}/approval` |
| 2 | `controller/http` | `CurrentProvider` | Lấy mã provider từ token |
| 3 | `service` | `FrontDeskService` | Mở transaction, chạy các bước 4 tới 6 |
| 4 | `domain` | `Booking` | Trả lời: trạng thái này có được duyệt không |
| 5 | `repository` | `InventoryRepository`, `BookingRepository` | Đổi đêm đang giữ thành đã xác nhận, lưu `CONFIRMED` |
| 6 | `messaging` | `BookingEvents` | Ghi tin báo CP vào outbox, cùng transaction |
| 7 | `dto/response` | `BookingView` | Thành JSON trả cho web |
| 8 | `messaging` | `OutboxRelay` | Chạy riêng sau đó: gửi tin trong outbox lên Kafka |

**Class mới đặt ở đâu?** Hỏi lần lượt, gặp câu đúng thì dừng.

| Câu hỏi | Thư mục | Dấu hiệu trong code |
|---|---|---|
| Có URL? | `controller` | `@RestController` |
| Chạy khi có tin Kafka? | `listener` | `@KafkaListener` |
| Chạy theo giờ? | `scheduler`; riêng Outbox Relay ở `messaging` | `@Scheduled` |
| Có câu SQL? | `repository` | `@Repository` |
| Gửi tin Kafka hoặc ghi outbox? | `messaging` | Dùng `KafkaTemplate` hoặc `OutboxRepository` |
| Gọi API bên ngoài? | `client` | Gọi HTTP |
| Là luật hoặc dữ liệu nghiệp vụ? | `domain` | Java thuần, không có annotation của Spring |
| Chỉ là hình dạng JSON vào ra? | `dto` | `record`, không có luật nghiệp vụ |
| Nối nhiều bước lại với nhau? | `service` | `@Service` |

Service không có loại nào thì không tạo thư mục đó. Riêng Catalogue có thêm `imaging/` (Image Processor của D20), Search có thêm `indexing/` (đưa phòng lên Elasticsearch).

## 2. Đọc luồng

![[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/05-module-architecture-flow.png]]

*Bản chỉnh sửa được: [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/05-module-architecture-flow.excalidraw|Sơ đồ Excalidraw]]. Mũi tên đi từ bên gọi sang bên được gọi.*

| Luật | Căn cứ |
|---|---|
| Điểm vào chỉ gọi `service`, không gọi `repository` | L1: Controller → Service → Domain Model |
| `domain` không phụ thuộc thư mục nào khác, và không thay bằng `dto` | L1 |
| `listener` được dùng `messaging` để trả lời, sau khi `service` đã commit | D10-7 |
| `scheduler` được dùng `messaging` để gửi yêu cầu đã lưu sẵn trong database | D06 §4: lưu yêu cầu trước khi gửi |
| Outbox Relay trong `messaging` được gọi thẳng `repository` | Ngoại lệ đã ghi trong [[technical-documents/c4/04-component-booking-service\|C4 04]] §7 |
| `messaging` không gọi ngược lên `service` | Để luồng chỉ đi một chiều |

## 3. Đối chiếu với spec

Nguồn: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough|D20 Catalogue]], [[c4-rules/01-c4-modeling-rules|luật L1]]. PMS Integration theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough|D11]], xem mục 6. Rating, Search, Event Notification không có, nên áp cùng luật L1.

| Nhóm trong spec | Component của Booking (D10) | Component của Catalogue (D20) | Thư mục |
|---|---|---|---|
| Điểm vào | Booking REST Controller, Partner Booking Controller | Branch, Room, Room Image, Discount, Location Controller | `controller` |
| Điểm vào | Booking Request Listener, Replica Event Listener | Inventory Event Listener | `listener` |
| Điểm vào | Booking Scheduler | Catalogue Scheduler | `scheduler` |
| Điểm vào | Security Filter | Security Filter | Không có thư mục: nằm ở `pps-security-lib` |
| Service | Reservation, Escrow, Replica Projection | Room Listing, Room Image, Discount, Branch, Location | `service` |
| Domain Model | Reservation, Room Night Inventory, Escrow Transaction, Payment Operation | Room Listing, Discount Package, Branch, City, Room Image | `domain` |
| Repository | Shard Booking, Booking Directory, Shard Routing Cache Client | Catalogue Repository | `repository` |
| Hạ tầng | Outbox Relay & Applier | Outbox Relay | `messaging` |
| Hạ tầng | PayPal Client | Object Storage Client | `client` |
| Hạ tầng | Không có | Image Processor | `imaging` |

Tên class được phép khác tên component. Ví dụ Reservation Service trong code là `FrontDeskService`, `CpBookingService` và `BookingCancellation`.

## 4. Chuyển class nào

| Service | `listener` | `scheduler` | `messaging` | Nơi khác |
|---|---|---|---|---|
| Booking | `CpRequestListener`, `ReplicaListener` | `BookingScheduler`, `InventoryCalendar` | `OutboxRelay`, `BookingEvents`, `FencedSender`, `KafkaSender`, `KafkaSendException`, `MessageQuarantine` | `BookingKey`, `BookingCursor` → `service`; `BookingSeeder` → `seed` |
| Catalogue | `InventoryListener` | `DiscountApplier` | `OutboxRelay`, `CatalogueEvents`, `FencedSender` | `RoomCursor` → `service`; `ImageProcessor`, `WebpEncoder` → `imaging`; `CatalogueSeeder`, `SamplePhotos` → `seed` |
| Rating | `AnswerListener` | `RatingScheduler`, `RequestSender` | `OutboxRelay`, `Envelope`, `FencedSender`, `KafkaSender`, `KafkaSendException`, `MessageQuarantine` | `RatingSeeder` → `seed` |
| Search | `CpRequestListener`, `ProjectionListener` | Không có | `KafkaSender`, `KafkaSendException`, `MessageQuarantine` | `Cursor`, `SearchView` → `service`; `RoomIndexer`, `RoomIndex` → `indexing` |
| Event Notification | `FavoriteListener`, `TopProvidersListener` | `SuggestionJob` | `OutboxRelay`, `Envelope`, `Fields`, `KafkaSender`, `KafkaSendException`, `RejectedFavorites` | Không có |

Record cũng chuyển theo đúng vai trò:

| Record | Từ | Sang | Vì sao |
|---|---|---|---|
| `CpRequests`, `CpAnswer`, `TopProvidersRequest` | `dto/request`, `dto/response` | `dto/message` | Là tin Kafka, không phải REST |
| Catalogue: `Night`, `Usage`, `PolicyFilter`, `PolicyPage` | `dto` | `domain/model` | Chỉ dùng trong backend |
| Booking: `InventoryRepository.Night`, `ReplicaRepository.BranchName` | `repository` | `domain/model` | Record nghiệp vụ không nằm trong Repository |
| Rating: `ReviewRepository.Query`, `ReviewRepository.Sort` | `repository` | `domain/model/ReviewQuery`, `ReviewSort` | Controller đang phải import từ `repository`; tên cột SQL vẫn ở `repository` |

## 5. Code đang lệch L1, phải sửa kèm

Kiểm trên code ngày 28/12. Chuyển thư mục không tự sửa được năm chỗ này. Hành vi giữ nguyên.

| # | Chỗ lệch | Cách sửa |
|---|---|---|
| 1 | Booking: `InventoryCalendar` gọi thẳng `InventoryRepository`, `ReplicaRepository` | Phần xử lý chuyển sang `EndedStayService`, thuộc Reservation Service của D10; lịch chỉ còn gọi |
| 2 | Search: `ProjectionListener` tự ghi `ProjectionRepository`, `DirectoryRepository`, `IndexOutboxRepository` | Tách phần xử lý vào `SearchProjectionService`, giống Replica Projection Service của Booking |
| 3 | Rating: `OutboxRelay` gọi `SummaryService` để đọc version và dựng nội dung tin | Chuyển cả hai sang `messaging/SummaryEvents` |
| 4 | Event Notification: `OutboxRelay`, `RejectedFavorites` lấy tên topic từ `SuggestionService`, `FavoriteService` | Chuyển hai hằng số tên topic sang `messaging/Topics` |
| 5 | Rating: `RequestSender` (lịch) import record `RequestRepository.Request` | Chuyển sang `domain/model/CpRequest` |

> [!warning] Hai component của D10 chưa thấy class trong code Booking
> Partner Booking Controller (PP-API-09) và Shard Routing Cache Client (Redis). Đây là phần chưa có chức năng, không phải việc của S6-17. Khi làm thì đặt ở `controller` và `repository`.

## 6. Init module architecture cho PMS Integration

Repo mới có khung: class khởi động, `FeignConfig` và các thư mục trống. Init nghĩa là dựng sẵn thư mục, **chưa viết nghiệp vụ**. Component lấy từ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough|D11]] và [[technical-documents/c4/05-component-pms-integration-service|C4 05]].

| Thư mục | Component của D11 sẽ nằm ở đây | Lúc init |
|---|---|---|
| `controller` | PMS Subscription Controller | Đã có |
| `listener` | Listing Event, Partner Event, Partner Request, Booking Reply Listener | Tạo mới |
| `scheduler` | PMS Scheduler | Tạo mới |
| `service` | Subscription, Publication, Partner Booking Relay Service | Đã có |
| `domain` | PMS Subscription, Shared Room Publication, Listing Source Replica, Partner Rating Snapshot, Forwarded Booking | Đã có |
| `repository` | PMS Integration Repository | Đã có |
| `messaging` | Outbox Relay | Tạo mới |
| `client` | PayPal Client, đặt ở `client/paypal` | Đã có, sửa mô tả |
| `dto` | Không phải component: `request`, `response`, `message` | Tạo mới |

Security Filter nằm ở `pps-security-lib`, giống các service khác.

- Mỗi thư mục có một `package-info.java` ghi nó chứa gì và được gọi ai, để Git giữ được thư mục trống.
- Mô tả hiện tại của `client` chỉ nói về Feign, cần thêm hệ thống ngoài như PayPal.
- Thư mục con (`dto/request`, `domain/enums`, `client/paypal`) chỉ tạo khi có class đầu tiên.
- Cập nhật cây thư mục trong README.

## 7. Làm trong Sprint 6 theo thứ tự nào

Người dùng chốt ngày 28/12: push lên remote và chạy CI trước, **chưa merge, chưa rollout**. Cả 6 repo dùng nhánh `feature/bach/m2-36-module-architecture`. Draft PR là cần thiết vì CI chỉ chạy khi có PR vào `main`.

| Service | Draft PR | Phải merge trước | CI |
|---|---|---|---|
| Booking | [pps-booking-service#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/9) | #8, rồi #7 (PayPal) | ✅ 63/63 test |
| Catalogue | [pps-catalogue-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/8) | #7 | ✅ 58/58 test |
| Rating | [pps-rating-service#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/9) | #8 | ✅ 31/31 test |
| Search | [pps-search-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/8) | #7 | ✅ 31/31 test |
| Event Notification | [pps-event-notification-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/8) | #7 | ✅ 20/20 test |
| PMS Integration | [pps-pms-integration-service#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/6) | Không cần PR nào | ✅ 5/5 test |

Commit `folders named after...` chỉ chuyển thư mục, đọc lướt được. Reviewer đọc kỹ các commit còn lại: sửa lệch L1, gửi lại một lần khi Kafka mất transaction (Booking, Catalogue, Rating), và test kiểm luật tầng (5 repo, không có PMS Integration).

**Khi được rollout:** merge 5 PR refactor đang mở và Booking#7 trước, rồi merge 6 PR này từng cái một, vì mỗi lần merge là một lần deploy.

**Xong khi:**
- [x] Không còn thư mục `worker`, `helper` (28/12)
- [x] `controller`, `listener`, `scheduler` không import `repository`; `messaging` không import `service`; `domain` không import thư mục khác (28/12)
- [x] PMS Integration có đủ thư mục ở mục 6, build và test xanh (28/12)
- [x] JSON, tên topic, nội dung tin và database không đổi; toàn bộ test xanh trên CI (28/12)
- [ ] 6 PR được review, merge và deploy

## 8. Điểm để phản biện

| Câu hỏi | Trả lời | Cái giá |
|---|---|---|
| Sao không chia theo tính năng? | [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale\|Rationale 08]] §3 đã loại: lặp Repository giữa các cụm, khó đọc | Mở thư mục ra chưa thấy ngay service làm những việc gì |
| Sao không Hexagonal? | Team đã chốt giữ L1 (12/12) | `service` phụ thuộc thẳng vào `repository` và `client` |
| Sao `listener`, `scheduler` không nằm trong `controller`? | Spec xếp chung hàng điểm vào nhưng là component riêng, mỗi loại xử lý lỗi một kiểu | Thêm hai thư mục |
| `messaging` có phải `helper` đổi tên? | Không: chỉ chứa phần Kafka và outbox; con trỏ phân trang, xử lý ảnh đã ra chỗ khác | Booking có 6 class trong đó |
| Account thì sao? | Xem mục 0: chưa đổi trong đợt này | Account tạm khác 6 service còn lại |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]
- [[technical-documents/c4/04-component-booking-service|C4 L3 - Booking Service]] · [[technical-documents/c4/10-component-catalogue-service|C4 L3 - Catalogue Service]] · [[technical-documents/c4/05-component-pms-integration-service|C4 L3 - PMS Integration Service]]
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/01-merge-and-deploy|Merge và deploy 5 PR đang mở]]
