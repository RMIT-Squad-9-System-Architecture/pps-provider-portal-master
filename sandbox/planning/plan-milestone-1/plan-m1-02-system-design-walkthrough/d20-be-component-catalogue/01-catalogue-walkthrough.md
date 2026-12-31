---
id: PLAN-M1-02
design: D20
tags: [planning, milestone-1, design-walkthrough, c4, component, catalogue, pps]
aliases: [D20 Walkthrough, Catalogue Component Walkthrough]
status: approved
created: 2026-12-01
---
# 🗂️ D20 - Walkthrough Catalogue Service

> [!abstract] Tóm tắt
> Catalogue Service là nơi provider quản lý những gì họ cho thuê: chi nhánh, loại phòng, tiện nghi, ảnh và gói giảm giá. Nó cũng trả cho Customer Portal danh sách thành phố mà Provider Portal phục vụ. D20 phóng to service này thành 22 component theo bốn tầng: điểm vào, Service, Domain Model, Repository, cộng ba component hạ tầng. Note đi qua từng luồng bằng ngôn ngữ thường, nói rõ phần nào đã chốt trước D20 và phần nào người dùng duyệt cùng D20. **Người dùng duyệt D20 làm sơ đồ thứ hai của ARCH-D02 thay D11, và duyệt cả các phần từng ghi đề xuất (2026-12-02). Sơ đồ chưa qua team review. Các phần đó dựa trên D05, D06 (PQ-48, PQ-52, team PP duyệt 2026-11-30) và đề xuất của D19 (PQ-68 vẫn mở trong sổ PQ), nên sửa theo khi PQ-68 đổi.**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/00-index|D20 Index]] · [[technical-documents/c4/10-component-catalogue-service|Đặc tả C4]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image Flow]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 0 | [[#0. Đầu vào và cách đọc]] |
| 1 | [[#1. Danh sách thành phố cho Customer Portal]] |
| 2 | [[#2. Chi nhánh]] |
| 3 | [[#3. Phòng và tiện nghi]] |
| 4 | [[#4. Ảnh phòng]] |
| 5 | [[#5. Archive phòng]] |
| 6 | [[#6. Gói giảm giá]] |
| 7 | [[#7. Đồng bộ với service khác qua Kafka]] |
| 8 | [[#8. Khi từng thành phần hỏng]] |
| 9 | [[#9. Độ phủ requirement và thay đổi truy vết]] |

## 0. Đầu vào và cách đọc

Đầu vào liệt kê ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/00-index|D20 Index]]. ✅ là đã chốt trước D20 hoặc được người dùng duyệt cùng D20 (2026-12-02). Mã PQ đi kèm là PQ còn mở ở thiết kế gốc (D05, D06, D19); D20 sửa theo khi PQ đó đổi.

Ba khái niệm dùng trong note:

- **Shard** là database riêng cho một quốc gia. Catalogue có `catalogue_vn`, `catalogue_th` cho dữ liệu theo quốc gia của chi nhánh, và `catalogue_global` cho bảng tra cứu và gói giảm giá.
- **Outbox** là bảng ghi sẵn thông báo cần gửi, ghi cùng giao dịch với thay đổi dữ liệu. Outbox Relay đọc bảng đó rồi mới gửi lên Kafka, nên thay đổi đã lưu thì không mất thông báo.
- **Bản sao** là dữ liệu Search, Booking và PMS Integration tự giữ, cập nhật từ thông báo của Catalogue.

Mọi request của provider đi theo cùng một đường vào: API Gateway kiểm token, chuyển tới Catalogue, Security Filter kiểm lại token và quyền sở hữu (✅ D07).

## 1. Danh sách thành phố cho Customer Portal

CP cần biết Provider Portal phục vụ thành phố nào để khách chọn khi tìm phòng.

**Hình:** [View 1](../../../../../technical-documents/c4/10-catalogue-service-view-1-places.excalidraw.svg). **Component:** API Gateway → Security Filter → Location Controller → Location Service → City, Catalogue Repository.

| Bước | Việc | Nguồn |
|---|---|---|
| 1 | CP gọi `GET /api/v1/partner/locations/cities` kèm partner key | ✅ PP-API-01 |
| 2 | Gateway kiểm key, giới hạn 50 request mỗi giây, chuyển tới Catalogue kèm `X-Gateway-Auth` | ✅ SDD §2 → §4 |
| 3 | Security Filter từ chối request partner không có `X-Gateway-Auth` | ✅ SDD §3 |
| 4 | Location Service trả danh sách từ bộ nhớ; hết 24 giờ thì đọc lại bảng `city` | ✅ D03 R12 |
| 5 | CP giữ danh sách 24 giờ. Catalogue không phục vụ được thì Gateway trả `503 LOCATIONS_UNAVAILABLE` và CP dùng bản đã giữ | ✅ K74 |

Provider trên web cũng dùng danh sách này qua `/locations/**` khi tạo chi nhánh.

Đây là **đường duy nhất** Catalogue giao tiếp với CP, và là căn cứ cho điều kiện partner của ARCH-D02. Giảng viên đã xác nhận lời gọi qua API Gateway của Provider Portal được tính là trực tiếp vì Gateway chỉ forward request ([[assignment-requirements/forum-qna/discussion-10/03-interpretation|Forum D10]] (a), 2026-12-02; xem thêm [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Forum D07]] §1). Điều kiện này giữ đúng khi Gateway chỉ xác thực, giới hạn tốc độ và định tuyến, không thêm service nghiệp vụ.

## 2. Chi nhánh

**Component:** Security Filter → Branch Controller → Branch Service → Branch, Catalogue Repository.

| Việc | Cách làm | Nguồn |
|---|---|---|
| Tạo chi nhánh | Thành phố và quốc gia phải thuộc tiểu vùng của squad. Quốc gia quyết định shard của chi nhánh và mọi phòng bên trong | ✅ PP-ROOM-S01 |
| Ghi dữ liệu | Ghi bảng tra `branch_directory` ở global trước, rồi ghi chi nhánh và outbox ở shard | ✅ D05 §5.4 (PQ-48) |
| Xóa chi nhánh | Chỉ khi không còn phòng đang hoạt động; đánh dấu đã xóa, không xóa dòng | ✅ SM-05 T3 |
| Báo thay đổi | `pp.catalogue.branch-changed` | ✅ Kafka catalog |

## 3. Phòng và tiện nghi

**Hình:** [View 2](../../../../../technical-documents/c4/10-catalogue-service-view-2-rooms.excalidraw.svg). **Component:** Security Filter → Room Controller → Room Listing Service → Room Listing, Catalogue Repository.

| Việc | Cách làm | Nguồn |
|---|---|---|
| Tạo phòng | Một listing là một loại phòng kèm số lượng. Chi nhánh phải thuộc provider và chưa xóa | ✅ PP-ROOM-S02, Forum D05 |
| Ghi dữ liệu | Ghi `room_directory` ở global trước, rồi ghi phòng và outbox ở shard. Bảng tra thừa do lỗi giữa chừng được Catalogue Scheduler đối chiếu | ✅ SM-05 T1, D05 §5.4 |
| Xem và sửa | Provider xem danh sách, chi tiết và sửa thông tin phòng của mình | ✅ PP-ROOM-S03 |
| Tiện nghi | Gán và bỏ gán từ danh mục cố định, không cho tự tạo tag | ✅ PP-ROOM-S06, PP-ROOM-M01 |
| Báo thay đổi | `pp.catalogue.listing-changed` cho Search, Booking, PMS Integration | ✅ Kafka catalog |

Phòng mới chưa có ảnh thì Search chưa trả cho khách và PMS Integration chưa đăng phòng (✅ R16).

## 4. Ảnh phòng

**Hình:** [View 3](../../../../../technical-documents/c4/10-catalogue-service-view-3-images.excalidraw.svg). **Component:** Security Filter → Room Image Controller → Room Image Service → Image Processor, Object Storage Client, Room Image, Catalogue Repository. Chi tiết từng bước ở sequence S8 của [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19]].

| Bước | Việc | Nguồn |
|---|---|---|
| 1 | Kiểm trước khi xử lý: phòng của provider, đang hoạt động, không vượt 10 ảnh | ✅ SM-05 T5, R16 · kiểm sớm |
| 2 | Image Processor đổi cỡ, tạo thumbnail, nén WebP | ✅ D04 kích thước |
| 3 | Object Storage Client ghi file lên Cloudflare R2 | ✅ D03 SD11 |
| 4 | Một giao dịch: khóa dòng phòng, đếm lại, ghi `room_image` và outbox | ✅ SM-05 T5 |
| 5 | Lỗi database sau khi đã ghi R2: hoàn tác và xóa file vừa ghi | ✅ D19 §9 |

**Vì sao ghi R2 trước database.** Nếu ghi database trước thì có lúc database trỏ tới file chưa tồn tại. Ghi R2 trước thì trường hợp xấu nhất chỉ là một file thừa.

Xóa ảnh chỉ được khi còn ít nhất một ảnh khác; file trên R2 được giữ lại vì đơn đã lưu và bản archive vẫn trỏ tới (✅ R16 · SM-05 T4). Database chỉ giữ khóa của file, không giữ file. R2 nằm ngoài hạ tầng của nhóm nên là **hệ thống ngoài** của ARCH-D02.

## 5. Archive phòng

Provider "xóa" phòng nhưng đơn cũ vẫn phải đọc được, nên phòng được chuyển sang bảng archive riêng và giữ nguyên mã phòng (✅ PP-ROOM-S04).

| Bước | Việc | Nguồn |
|---|---|---|
| 1 | Provider bấm lưu trữ. Bản sao còn booking thì Catalogue từ chối ngay. Không còn thì Catalogue gửi `ListingChanged` có `status=ARCHIVED`, trả `202`, và giữ phòng ở bảng đang hoạt động. Phòng ở trạng thái "đang chờ": sửa phòng nhận `409 ROOM_ARCHIVING` | ✅ giao thức PQ-52, PQ-4201 (2026-12-30) |
| 2 | Booking nhận tin, ngừng nhận đơn mới cho phòng, đếm booking đang hoạt động trong database của mình rồi trả lời bằng `InventoryChanged` | ✅ PQ-52, PQ-4201 |
| 3a | Hết booking: Booking gửi `status=ARCHIVED`. Catalogue làm một giao dịch ở shard: ghi bản archive gồm ảnh và tiện nghi, xóa khỏi phòng đang hoạt động, ghi outbox | ✅ SM-05 T2 |
| 3b | Còn booking: Booking gửi `status=ACTIVE` và số booking. Catalogue mở lại phòng và gửi `ListingChanged` có `status=ACTIVE` | ✅ PQ-4201 |
| 4 | Sau 3a, `room_directory` chuyển sang `ARCHIVED` | ✅ D05 §5.4 |

Catalogue giữ bản sao số booking đang hoạt động để kiểm sớm, nhưng bản sao có độ trễ nên chưa đủ để bảo đảm (D03 R5). Vì vậy Booking là bên trả lời cuối cùng.

- Phòng đang chờ khi tín hiệu `ListingChanged` mới nhất của phòng trong `outbox_message` có dấu `archiving`. Dấu này không ra Kafka. Không thêm bảng, cột hay giá trị `status` nào.
- Đang chờ mà nhận `ACTIVE` với 0 booking thì Catalogue bỏ qua, vì Booking gửi tin đó trước khi đóng phòng.
- Không có câu trả lời thì phòng cứ chờ. Provider bấm lưu trữ lần nữa để hỏi lại.
- `ARCHIVED` có thể được rút lại bằng `ACTIVE`, nên service nhận tin (Search, Booking, PMS Integration) phải mở lại được phòng.

## 6. Gói giảm giá

**Component:** Security Filter → Discount Controller → Discount Service → Discount Package, Room Listing, Catalogue Repository; Catalogue Scheduler → Discount Service.

| Việc | Cách làm | Nguồn |
|---|---|---|
| Tạo gói | Phần trăm giảm lớn hơn 0 và không quá 100. Gói nằm ở global vì một provider có thể có chi nhánh ở cả hai shard | ✅ PP-DISCOUNT-S01 · SM-06 T1 |
| Gán cho phòng | Phòng cùng provider, gói còn hiệu lực; gán xong đọc lại gói để tránh đua với lệnh hủy | ✅ SM-06 T2 |
| Hủy chương trình | Đánh dấu hủy ở global, rồi gỡ khỏi từng phòng ở từng shard, chạy lại được | ✅ SM-06 T3 |
| Quét bù | Catalogue Scheduler tìm phòng còn gán gói đã hủy | ✅ D05 §5.4 (PQ-48) |

Catalogue chỉ cung cấp **chính sách giảm giá**. Việc xét khách có phải Premium và tính giá thuộc Booking (PP-DISCOUNT-S02). Booking nhận chính sách qua `listing-changed`, trễ vài giây.

## 7. Đồng bộ với service khác qua Kafka

| Chiều | Topic | Component | Ghi chú |
|---|---|---|---|
| Phát | `pp.catalogue.branch-changed` | Outbox Relay | Đọc bởi Search, Booking, PMS Integration |
| Phát | `pp.catalogue.listing-changed` | Outbox Relay | Mang khóa ảnh, tiện nghi, số lượng, chính sách giảm |
| Nhận | `pp.booking.inventory-changed` | Inventory Event Listener → Room Listing Service | Group `pp-catalogue-{vn,th}`; cập nhật số booking đang hoạt động |

Message có thể đến hai lần hoặc đến muộn, nên bên nhận phải xử lý lặp an toàn và bỏ bản cũ hơn theo phiên bản nguồn (✅ D06, PQ-52). Catalogue không gọi REST sang service nào.

## 8. Khi từng thành phần hỏng

| Hỏng | Ảnh hưởng | Vẫn chạy | Nguồn |
|---|---|---|---|
| Catalogue (một instance) | Không tạo, sửa phòng, không tải ảnh; CP không lấy được danh sách mới | Tìm kiếm và đặt phòng dùng bản sao; CP dùng bản thành phố đã giữ | ✅ D03, K74 |
| Một shard | Thao tác ghi và đọc của quốc gia đó lỗi | Quốc gia kia | ✅ D05 |
| `catalogue_global` | Không tạo chi nhánh, phòng, gói giảm giá | Đọc dữ liệu đã có trong shard khi biết shard | ✅ suy ra từ D05 §5.4, chưa kiểm |
| Kafka | Bản sao ở service khác cũ dần | Thao tác của provider; thông báo chờ trong outbox | ✅ D05, D06 |
| Cloudflare R2 | Không tải ảnh lên được, ảnh không hiển thị | Mọi dữ liệu còn lại | ✅ D03 R9 · mã `503` D19 |

Hai điểm yếu cần nói thẳng khi vấn đáp: Catalogue chỉ có một instance, và lời gọi tới R2 chưa có timeout hay circuit breaker riêng.

## 9. Độ phủ requirement và thay đổi truy vết

| Requirement | Mục | Component chính |
|---|---|---|
| PP-ROOM-S01 | §2 | Branch Controller, Branch Service, Branch |
| PP-ROOM-S02, S03 | §3 | Room Controller, Room Listing Service, Room Listing |
| PP-ROOM-S04 | §5 | Room Listing Service, Catalogue Repository, Inventory Event Listener |
| PP-ROOM-S05 | §4 | Room Image Controller, Room Image Service, Image Processor, Object Storage Client |
| PP-ROOM-S06, M01 | §3 | Room Listing Service |
| PP-DISCOUNT-S01 | §6 | Discount Controller, Discount Service, Catalogue Scheduler |
| PP-DISCOUNT-S02 | §6 | Catalogue cung cấp chính sách; phần tính giá ở Booking |
| PP-API-01 | §1 | Location Controller, Location Service |
| BE-U02, BE-U03 | §7, §0 | Outbox Relay, Inventory Event Listener, Catalogue Repository |
| ARCH-D02 | §1, §4 | Đường CP qua Gateway; đường tới R2 |

Không thuộc Catalogue: PP-ROOM-M02 (danh sách booking, ở Booking), PP-ROOM-U02 (tìm kiếm qua Kafka, ở Search).

### Thay đổi truy vết để dán vào PR

- Thêm D20 và `technical-documents/c4/10-component-catalogue-service` cho các ID ở bảng trên trong ma trận D01.
- ARCH-D02: hai sơ đồ nộp là D10 và D20 (người dùng duyệt 2026-12-02); D11 giữ làm tài liệu thiết kế.
- D19 §11 (I14) đang để ngỏ việc chọn Catalogue; báo Luong Chi Bach theo AGENTS §6.11.

## 🔗 Liên kết kiến thức
- [[technical-documents/c4/10-component-catalogue-service|C4 L3 - Catalogue Service]]
- [[design-rationales/architecture-design-rationales/15-catalogue-component-rationale|Rationale 15]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image Flow]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka Message Catalog]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]]
