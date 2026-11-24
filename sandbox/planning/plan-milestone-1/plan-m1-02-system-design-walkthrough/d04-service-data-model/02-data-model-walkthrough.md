---
id: PLAN-M1-02
design: D04
tags: [planning, milestone-1, design-walkthrough, data-model, erd, pps]
aliases: [D04 Data Model Walkthrough, Walkthrough data model Provider Portal]
status: Draft
created: 2026-11-24
---
# 🗄️ D04 - Walkthrough Data Model per Service

> [!abstract] Tóm tắt
> Data model Provider Portal **v0.1** theo database-per-service (BE-U03) cho 7 service của [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03]], vẽ bằng crow's foot trên Excalidraw: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw|Provider Portal ERD per Service]]. Mọi kiểu enum ghi `ENUM(...)` đủ giá trị và khớp API contract. Áp dụng các mẫu nâng cao: soft delete, archive table, chỉ lưu object key (URL lấy từ R2 khi đọc), outbox/inbox, directory cho shard, bảng tham chiếu nhân bản, local replica (CQRS), JSONB snapshot, optimistic lock. Quy ước và state machine ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index|HO-M1-03]]. Trạng thái: **đề xuất, chờ team review và CP đồng ý ký hiệu**.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/00-index|D04 Index]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Service Decomposition]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/03-pending-decisions|D04 Pending Decisions]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Đầu vào]] |
| 2 | [[#2. Sơ đồ ERD]] |
| 3 | [[#3. Danh mục bảng theo service]] |
| 4 | [[#4. Tham chiếu liên service]] |
| 5 | [[#5. Mẫu thiết kế đã áp dụng]] |
| 6 | [[#6. Độ phủ requirement]] |
| 7 | [[#7. Kiểm tra sơ đồ]] |
| 8 | [[#8. Câu hỏi mở]] |

## 1. Đầu vào

| Đầu vào | Dùng cho | Nguồn |
|---|---|---|
| 7 service, quyền sở hữu dữ liệu, topic `pp.*` | Boundary, bảng replica, outbox | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#4. Quyền sở hữu dữ liệu\|D03 §4]] |
| Entity ứng viên | Danh sách bảng | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix#2.2. Entity / kho ứng viên (chờ D04, D05)\|D01 §2.2]] |
| A05 (7 tiện nghi), A06 (`provider_category` ≠ `room_type`), A07 (`country_of_residence`), A11, A13 (một role), G06, G08 | Enum, cột | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling\|D01 Anomalies]] |
| `Country`, `City`, `BranchAddress`, `country_shard_map`, shard `vn` / `th` | Catalogue, Account | [[design-rationales/geography-design-rationales/03-administrative-division-model#2. Mô hình dữ liệu đề xuất\|Geo Model §2]] |
| Enum và object của contract (`BookingStatus`, `PaymentMode`, `FundsStatus`, `Amenity`...) | Kiểu `ENUM(...)` | Repo contract `01-shared-types.md`, `pp-provided/02-booking-payment.md` |
| Ký hiệu: crow's foot, tham chiếu nhất quán, chia boundary, bản gộp | Notation | [[assignment-requirements/forum-qna/discussion-01/03-interpretation\|Forum D01]]; CP K39 |

## 2. Sơ đồ ERD

Mỗi service một file Excalidraw, có legend ở trên cùng. Bảng của service khác (stub) nằm **ngoài** boundary; mỗi service được tham chiếu có **đúng một** khung đại diện, gom mọi stub của service đó. Danh sách và kết quả kiểm tra: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]].

| # | File |
|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-v02.excalidraw\|Legend + Common tables]] |
| 02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/02-account-service-erd-v02.excalidraw\|Account Service]] |
| 03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-erd-v02.excalidraw\|Catalogue Service]] |
| 04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/04-search-service-erd-v02.excalidraw\|Search Service]] |
| 05 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-erd-v02.excalidraw\|PMS Integration Service]] |
| 06 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-erd-v02.excalidraw\|Booking Service]] |
| 07 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/07-rating-service-erd-v02.excalidraw\|Rating Service]] |
| 08 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/08-event-notification-service-erd-v02.excalidraw\|Event Notification Service]] |
| Tổng | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw\|ERD all services]] - chỉ đặt 7 service cạnh nhau để nhìn tổng thể (hàng 1 Account, Catalogue; hàng 2 Booking, Search; hàng 3 Rating, Event; hàng 4 PMS) |

Ví dụ - Booking Service (service có nhiều tham chiếu ra ngoài nhất):

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-erd-v02.excalidraw]]

## 3. Danh mục bảng theo service

| Service | Bảng (vị trí) | Store ngoài DB |
|---|---|---|
| Account | `provider_account`, `provider_profile`, `sso_identity`, `activation_token`, `login_attempt`, `account_lock`, `refresh_token` (shard) · `account_directory`, `country_shard_map`, `shard_migration` (global) | R2 `pp-provider-logos`, Redis Token Revocation Store, Redis Login Routing Cache |
| Catalogue | `branch`, `room_listing`, `room_image`, `room_amenity`, `archived_room_listing` (shard) · `country`, `city` (copy mọi shard) · `discount_package`, `room_directory` (global) | R2 `pp-room-images` |
| Search | `provider_search_doc`, `rating_summary_snapshot`, `branch_search_doc`, `room_search_doc`, `room_night_availability` (shard) · `provider_shard_directory` (global) | Redis Search Cache |
| Booking | `room_replica`, `provider_replica`, `room_night_inventory`, `booking_quote`, `reservation`, `reservation_guest`, `workflow_archive`, `escrow_transaction`, `payment_operation` (shard) · `booking_directory` (global) | Redis Booking Routing Cache |
| Rating | `rating_request`, `rating_stats_result`, `rating_subcategory_stat`, `predefined_option_stat`, `review_snapshot`, `provider_rating_summary` | - |
| Event Notification | `event_favorite_schedule`, `event_suggestion`, `suggested_provider` | - |
| PMS Integration | `pms_subscription`, `pms_subscription_payment`, `shared_room_publication`, `pms_forwarded_booking`, `partner_rating_snapshot` | - |
| Mọi service | `outbox_message`, `processed_message` | - |

Điểm thay đổi so với D01 §2.2: `Amenity` là enum cố định (không có bảng), `RoomDiscountPolicy` thành cột `room_listing.discount_package_id` (một phòng một chính sách, contract "policies never stack"), `AppliedDiscountSnapshot` thành `booking_quote.applied_discount JSONB`, `PmsSubscriptionView` bỏ (FE đọc `/pms`, D03 R3), `PaymentOperation` gắn với `escrow_transaction`.

## 4. Tham chiếu liên service

Mọi tham chiếu sang service khác là cột `RF` + nét đứt tới **stub** (bảng xám "ref only"), không FK. Stub nằm **ngoài** boundary của service; mỗi service được tham chiếu có đúng một khung viền đứt mang tên nó, chứa mọi stub của nó.

| Từ (service.bảng.cột) | Tới (service sở hữu) | Cập nhật bản sao qua |
|---|---|---|
| Catalogue `branch.provider_id`, `discount_package.provider_id` | Account `provider_account` | - (chỉ ID) |
| Search `*_search_doc` | Account, Catalogue | `pp.account.provider-changed`, `pp.catalogue.*` |
| Booking `room_replica`, `provider_replica` | Catalogue, Account | `pp.catalogue.listing-changed`, `pp.account.provider-changed` |
| Booking `reservation.order_id`, `reservation_guest.customer_id` | Customer Portal | `rs.booking.create.request` |
| Booking `reservation.pms_booking_id` ↔ PMS `pms_forwarded_booking.booking_id` | Hai chiều | `pp.pms.booking-forwarded`, `pp.booking.status-changed` |
| Rating `rating_request.provider_id`, `review_snapshot.review_id` | Account, CP | `rs.rating.*` |
| Event `event_favorite_schedule.favorite_id`, `suggested_provider.provider_id` | CP, Account | `rs.event.favorite` |
| PMS `pms_subscription.provider_id`, `shared_room_publication.room_id` | Account, Catalogue | `pp.catalogue.listing-changed` |

## 5. Mẫu thiết kế đã áp dụng

| Mẫu | Ở đâu | Giải quyết | Trade-off |
|---|---|---|---|
| Soft delete (`deleted_at`) | `branch`, `room_image`, `provider_account` | Xóa mà vẫn giữ tham chiếu và lịch sử; khôi phục được | Mọi truy vấn phải lọc `deleted_at IS NULL`; unique index cần điều kiện |
| Archive table | `archived_room_listing` | PP-ROOM-S04 bắt chuyển sang bảng riêng; truy vấn active không bao giờ đọc archive | Hai bảng cùng schema; chuyển phải trong một transaction |
| Chỉ lưu object key | `logo_object_key`, `room_image.object_key`, `logo_object_key` ở Search/Event | DB nhỏ, ảnh tải thẳng từ R2 bằng URL có chữ ký 1 h; đổi CDN/bucket không phải sửa dữ liệu | URL phải sinh khi đọc; phụ thuộc R2 khi demo |
| Transactional outbox + idempotent consumer | Mọi service | Không mất event khi Kafka sập (D03 R13); xử lý message trùng đúng một lần | Thêm relay và bảng dọn dẹp |
| Directory cho shard + Redis cache | `account_directory`, `booking_directory`, `room_directory`, `provider_shard_directory` | Route đúng shard khi chỉ có ID, không quét shard (PP-LOGIN-U03, PP-SEARCH-U01, BE-M07); email duy nhất toàn subsystem (G08) | Một bảng global nhỏ là điểm phụ thuộc chung |
| Bảng tham chiếu nhân bản | `country`, `city` | FK nét liền trong từng shard | Đổi danh sách city phải ghi mọi shard |
| Local replica (CQRS) có `source_version` | `room_replica`, `provider_replica`, `*_search_doc` | Booking giữ phòng trong một transaction cục bộ (D03 R5); bỏ event đến trễ | Eventual consistency vài giây |
| JSONB snapshot | `applied_discount`, `branch_ref`, `listing_snapshot`, `event_snapshot`, `guest_snapshot` | Giữ giá trị tại thời điểm quyết định (G06: đổi chính sách không ảnh hưởng booking cũ) | Không truy vấn/join theo trường bên trong |
| Optimistic lock (`version`) | Aggregate root | Hai instance Booking không ghi đè (PP-BOOK-U01) | Client nhận `409` và phải thử lại |
| Idempotency key | `payment_operation`, `pms_subscription_payment`, UK `order_id`, `pms_booking_id`, `correlation_id` | Gọi PayPal / nhận Kafka lặp lại không làm hai lần (D03 R14) | Phải sinh và lưu khóa |
| State machine | Mọi cột `status` | Chuyển trạng thái hợp lệ, liên kết giữa service | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines\|SM-01 → SM-18]] |

## 6. Độ phủ requirement

| Nhóm | ID | Bảng / cột chính |
|---|---|---|
| Đăng ký | PP-REG-S01 → S04, M03, U01 → U03 | `provider_account` (đủ 7 trường form), `account_directory` (UK email/phone), `activation_token`, `sso_identity`, `password_hash NULL`, `shard_id` |
| Đăng nhập | PP-LOGIN-S01, M01 → M04, U01 → U04 | `login_attempt` (một bộ đếm cho email + phone), `account_lock`, `refresh_token`, Redis revocation, Redis routing |
| Hồ sơ | PP-PROFILE-S01, M01, U01, U02 | `provider_profile`, `logo_object_key`, `shard_migration` |
| Phòng | PP-ROOM-S01 → S06, M01, M02 | `branch` + `city`, `room_listing`, `room_image`, `room_amenity` (`ENUM` 7 giá trị), `archived_room_listing`, `workflow_archive` |
| Tìm kiếm | PP-SEARCH-S01 → S03, M01, M02, U01 | `*_search_doc` + `TSVECTOR`, `room_night_availability`, `rating_summary_snapshot`, `provider_shard_directory` |
| Booking, tiền | PP-BOOK-S01, S02, U01, PP-MONEY-S01, M03, U01 | `reservation`, `reservation_guest`, `room_night_inventory`, `booking_quote`, `escrow_transaction`, `payment_operation`, `booking_directory` |
| Rating | PP-RATING-S01, M01, U01, U02 | `rating_request` (`correlation_id`, `retry_count`), `rating_stats_result`, `rating_subcategory_stat`, `predefined_option_stat`, `review_snapshot` |
| Giảm giá | PP-DISCOUNT-S01, S02 | `discount_package`, `room_listing.discount_package_id`, `booking_quote.applied_discount` |
| PMS | PP-PMS-S01, S02, BE-U09 | `pms_subscription`, `pms_subscription_payment`, `shared_room_publication`, `pms_forwarded_booking`, `partner_rating_snapshot` |
| Sự kiện | PP-EVENT-S01, S02, U01, U02 | `event_favorite_schedule` (`due_at`, `notify_rule`), `event_suggestion` (UK `favorite_id`), `suggested_provider` |

Ghi chú cấp độ (AGENTS §3b.1): `payment_operation.operation_type` chỉ có `ESCROW_RELEASE`, `ESCROW_REFUND` vì escrow Ultimo **thay thế** payout hoàn trả của Medium; `reservation.payment_mode` vẫn giữ enum đủ 3 giá trị của contract để tương thích CP.

## 7. Kiểm tra sơ đồ

| Kiểm tra | Kết quả |
|---|---|
| Đường cắt qua bảng | 0 ở cả 8 file service và bản tổng (script kiểm tra hình học) |
| Stub nằm ngoài boundary | Mỗi service được tham chiếu đúng một khung; khung cách boundary ≥ 20 px, không chồng nhau; không đường nào cắt khung của service khác hay chữ tiêu đề |
| Đường chồng lên nhau ngoài trunk chung | 0; còn 1 giao cắt giữa hai đường (Booking) |
| Id text 8 ký tự, regex `\s\^(.{8})[
]+` của plugin | Khớp `originalText` ở mọi file (bản tổng 389/389) |
| Emoji | Không có |
| File bị Obsidian ghi đè | Không (hash không đổi sau 21 s); mọi file là tên mới, chưa từng mở |
| Đã thấy plugin render thật | **Chưa** - cần mở trong Obsidian để xác nhận |

## 8. Câu hỏi mở

Chi tiết phương án, ưu nhược và chỗ bị ảnh hưởng của Q-D04-1 đến Q-D04-4: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/03-pending-decisions|D04 Pending Decisions]].

| # | Câu hỏi | Đề xuất |
|---|---|---|
| Q-D04-1 | CP có đồng ý stub + cột `RF` + `ENUM(...)` không (S1-14) | Gửi [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions\|ERD Conventions]] |
| Q-D04-2 | Thời gian khóa tài khoản và chính sách khôi phục (PP-LOGIN-M02 bắt ghi lại) | Đề xuất 15 phút tự mở + reset mật khẩu |
| Q-D04-3 | Khách hủy booking đã `CONFIRMED` sau khi escrow đã release | Đề xuất: release khi tới `check_in` thay vì ngay lúc duyệt, hoặc cấm hủy sau release - cần chốt với CP trong contract |
| Q-D04-4 | Booking từ squad đối tác qua PMS thanh toán ở đâu (`payment_mode`) | Chờ PMS contract hai squad (S1-16) |
| Q-D04-5 | `country_of_residence` dùng `RF` tới `country_shard_map` (global) - hay copy map vào mỗi shard | Giữ global, map rất nhỏ và đọc qua cache |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw|Provider Portal ERD per Service]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index|HO-M1-03]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Data Model per Service Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix|Dependency Matrix]]
