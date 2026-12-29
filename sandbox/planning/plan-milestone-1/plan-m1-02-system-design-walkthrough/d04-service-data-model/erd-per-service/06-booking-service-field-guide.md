---
id: PLAN-M1-02
design: D04
tags: [planning, milestone-1, design-walkthrough, data-model, erd, field-guide, pps]
aliases: [D04 Field Guide Booking Service, Giải thích trường Booking Service]
status: Draft
created: 2026-11-24
---
# 📖 D04 - Field Guide 06 - Booking Service

> [!abstract] Tóm tắt
> Giải thích **mục đích từng trường** của view [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-erd-v02.excalidraw|Booking Service ERD]]. Booking Service giữ **Primary Resource `reservation`**: quote, giữ phòng theo đêm (không tự hết hạn), duyệt/hủy và **escrow** 🎁 (giữ tiền, release cho provider, refund cho khách). Shard theo quốc gia của branch; bản sao phòng/provider nhận qua Kafka để xử lý trong một transaction cục bộ. Khóa và kiểu dữ liệu sinh từ cùng nguồn với file Excalidraw (draft v0.2) nên khớp từng cột; phần "Mục đích" và "Requirement / ghi chú" là diễn giải của nhóm, **đề xuất, chờ team review**. Nhãn 🎁 = phục vụ bonus feature theo [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]] · View: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-erd-v02.excalidraw|Booking Service ERD]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-field-guide|PMS Integration Service fields]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/07-rating-service-field-guide|Rating Service fields]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Tổng quan bảng trong view]] |
| 2 | [[#2. Sơ đồ]] |
| 3 | [[#3. Giải thích từng bảng]] |
| 4 | [[#4. Quan hệ]] |
| 5 | [[#5. Stub và store ngoài database]] |

## 1. Tổng quan bảng trong view

Booking DB: PostgreSQL. Shards vn, th by country of the branch + global booking_directory, room_directory_replica. Reservations, rooms held, escrow with PayPal.

**Sửa 2026-11-25 (PQ-44):** `booking_vn`, `booking_th`, `booking_global` là **ba instance** PostgreSQL, không standby. Theo đề xuất [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.3. Tạo booking và gửi lại|D05 §5.3]], ghi `booking_directory` **trước** để cố định shard và giữ dòng khi cần đối soát. `request_response` tại shard lưu kết quả terminal theo khóa nguồn, thao tác và ID nghiệp vụ ít nhất 24 h; retry khớp fingerprint trả lại kết quả theo correlation hiện tại. **Đề xuất, vẽ vào ERD khi duyệt**, xem PQ-46/54.

| #    | Bảng                                                   | Vị trí                                  | Vai trò                                                                                                                                                                                                       | Requirement chính                                                     | State machine                                                                                                                                                                                                                                                             |
| ---- | ------------------------------------------------------ | --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 3.1  | [[#3.1. room_replica\|`room_replica`]]                 | shard: vn \| th (local copy from Kafka) | Bản sao cục bộ của listing phòng (nạp từ `pp.catalogue.listing-changed`).                                                                                                                                     | PP-BOOK-S01, S02, PP-DISCOUNT-S02                                     | -                                                                                                                                                                                                                                                                         |
| 3.2  | [[#3.2. provider_replica\|`provider_replica`]]         | shard: vn \| th (local copy from Kafka) | Bản sao cục bộ của provider: tên và **nơi nhận tiền** để release escrow mà không gọi Account.                                                                                                                 | PP-MONEY-U01 🎁                                                       | -                                                                                                                                                                                                                                                                         |
| 3.3  | [[#3.3. room_night_inventory\|`room_night_inventory`]] | shard: vn \| th                         | **Tồn kho authoritative** theo từng phòng và từng đêm.                                                                                                                                                        | PP-BOOK-S02, PP-BOOK-U01                                              | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-07 Room night inventory\|SM-07]]                                                                                                                                     |
| 3.4  | [[#3.4. booking_quote\|`booking_quote`]]               | shard: vn \| th                         | Báo giá CP xin trước khi khách trả tiền: chốt giá/đêm, giảm giá đã áp và tổng tiền tại một thời điểm, kèm hạn dùng.                                                                                           | PP-DISCOUNT-S02, G06, contract PP-API-06                              | -                                                                                                                                                                                                                                                                         |
| 3.5  | [[#3.5. reservation\|`reservation`]]                   | shard: vn \| th                         | **Primary Resource** của Provider Portal: một booking authoritative.                                                                                                                                          | PP-BOOK-S01, S02, U01, PP-MONEY-S01, M03, U01 🎁, PP-ROOM-M02, BE-M07 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-08 Reservation status\|SM-08]]                                                                                                                                       |
| 3.6  | [[#3.6. booking_directory\|`booking_directory`]]       | global (not sharded)                    | Bảng tra **global**: `booking_id` → shard.                                                                                                                                                                    | BE-M07                                                                | -                                                                                                                                                                                                                                                                         |
| 3.7  | [[#3.7. reservation_guest\|`reservation_guest`]]       | shard: vn \| th                         | Thông tin khách đặt phòng tại thời điểm đặt (snapshot).                                                                                                                                                       | PP-BOOK-S01, PP-DISCOUNT-S02                                          | -                                                                                                                                                                                                                                                                         |
| 3.8  | [[#3.8. workflow_archive\|`workflow_archive`]]         | shard: vn \| th (PP-ROOM-M02)           | Archive **quy trình** của booking (ẩn khỏi danh sách đang xử lý).                                                                                                                                             | PP-ROOM-M02, A11                                                      | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-08 Reservation status\|SM-08]] (trục độc lập)                                                                                                                        |
| 3.9  | [[#3.9. escrow_transaction\|`escrow_transaction`]]     | shard: vn \| th                         | Khoản tiền **đang được giữ** cho một booking theo mô hình escrow: CP authorize + capture vào tài khoản platform; PP giữ tới khi lễ tân duyệt **và** tới ngày check-in, rồi **release** cho provider (job đầu ngày `check_in`, giờ branch); khách hủy trước check-in thì **refund** (Rationale R13 phương án A, theo CP C4). | PP-MONEY-U01 🎁, PP-MONEY-M03                                         | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-09 Escrow transaction\|SM-09]], [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-11 Funds status gửi CP\|SM-11]] |
| 3.10 | [[#3.10. payment_operation\|`payment_operation`]]      | shard: vn \| th                         | Mỗi lần gọi PayPal để release hay refund là một dòng.                                                                                                                                                         | PP-MONEY-U01 🎁, PP-MONEY-M03, D03 R14                                | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-10 Payment operation\|SM-10]]                                                                                                                                        |
| 3.11 | [[#3.11. room_directory_replica\|`room_directory_replica`]] | global (not sharded) | Bản sao `room_id` → shard để báo giá và giữ phòng chỉ từ `roomId` (PQ-43; hình ERD v0.2.1). | BE-M07, BE-U03 | - |

Cột **Khóa**: `PK` khóa chính · `FK` khóa ngoại cùng database (nét liền) · `UK` unique · `SK` shard key · `RF` tham chiếu theo ID sang nơi khác (nét đứt, không có ràng buộc DB). Kiểu có `NULL` là cột cho phép rỗng; mọi cột khác `NOT NULL`. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-field-guide|Legend field guide]].

## 2. Sơ đồ

Sơ đồ chính thức (Excalidraw):

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-erd-v02.excalidraw]]

Bản đồ rút gọn để đọc nhanh quan hệ (nhãn cạnh = bản số phía cha : phía con; nét đứt = `RF`, không có ràng buộc DB):

```mermaid
flowchart TB
    subgraph OWN["Booking Service"]
        n_rrep["room_replica"]
        n_prep["provider_replica"]
        n_inv["room_night_inventory"]
        n_quote["booking_quote"]
        n_res["reservation"]
        n_dir["booking_directory"]
        n_guest["reservation_guest"]
        n_wfa["workflow_archive"]
        n_escrow["escrow_transaction"]
        n_payop["payment_operation"]
    end
    subgraph EXT0["Catalogue Service - ref only"]
        n_stub_rm["room_listing"]
    end
    subgraph EXT1["Account Service - ref only"]
        n_stub_pa["provider_account"]
    end
    subgraph EXT2["Customer Portal - ref only"]
        n_stub_or["customer_order"]
        n_stub_cu["customer_account"]
    end
    subgraph EXT3["PMS Integration Service - ref only"]
        n_stub_pf["pms_forwarded_booking"]
    end
    n_stub_rm -.->|"1 : 0..1"| n_rrep
    n_stub_pa -.->|"1 : 0..1"| n_prep
    n_prep -->|"1 : 0..N"| n_rrep
    n_rrep -->|"1 : 0..N"| n_inv
    n_rrep -->|"1 : 0..N"| n_res
    n_prep -->|"1 : 0..N"| n_res
    n_rrep -->|"1 : 0..N"| n_quote
    n_quote -->|"0..1 : 0..1"| n_res
    n_res -.->|"1 : 1"| n_dir
    n_stub_or -.->|"1 : 0..1"| n_res
    n_stub_pf -.->|"1 : 0..1"| n_res
    n_res -->|"1 : 1"| n_guest
    n_res -->|"1 : 0..1"| n_wfa
    n_res -->|"1 : 0..1"| n_escrow
    n_escrow -->|"1 : 0..N"| n_payop
    n_stub_cu -.->|"1 : 0..N"| n_guest
    classDef tbl fill:#d6eaf8,stroke:#1F618D,color:#1a1a1a
    classDef stub fill:#eaecee,stroke:#5D6D7E,color:#1a1a1a,stroke-dasharray: 5 5
    classDef store fill:#fef9e7,stroke:#9A7D0A,color:#1a1a1a
    class n_rrep,n_prep,n_inv,n_quote,n_res,n_dir,n_guest,n_wfa,n_escrow,n_payop tbl
    class n_stub_rm,n_stub_pa,n_stub_or,n_stub_pf,n_stub_cu stub
    style OWN fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style EXT0 fill:#f8f9f9,stroke:#5D6D7E,color:#1a1a1a
    style EXT1 fill:#f8f9f9,stroke:#5D6D7E,color:#1a1a1a
    style EXT2 fill:#f8f9f9,stroke:#5D6D7E,color:#1a1a1a
    style EXT3 fill:#f8f9f9,stroke:#5D6D7E,color:#1a1a1a
```

## 3. Giải thích từng bảng

### 3.1. room_replica

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th (local copy from Kafka) |
| Mục đích | Bản sao cục bộ của listing phòng (nạp từ `pp.catalogue.listing-changed`). Nhờ bản sao này Booking kiểm tra phòng còn bán, tổng số lượng, giá và giảm giá **trong một transaction cục bộ**, không gọi đồng bộ sang Catalogue. |
| Requirement | PP-BOOK-S01, S02, PP-DISCOUNT-S02 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `room_id` | `UUID` | Phòng | PK + `RF` tới Catalogue |
| FK | `provider_id` | `UUID` | Provider sở hữu phòng → dùng kiểm tra quyền duyệt | FK tới `provider_replica` |
| SK | `country_code` | `CHAR(2)` | Shard key | `SK` |
| - | `room_name` | `VARCHAR(120)` | Tên phòng để hiển thị trong booking | - |
| - | `branch_ref` | `JSONB` | Snapshot branch (ID, tên, city) chỉ để hiển thị; không phải `RF` | Quy ước: ID chỉ để hiển thị nằm trong JSONB |
| - | `quantity` | `SMALLINT` | Tổng số phòng → giới hạn khi giữ phòng | SM-07 guard |
| - | `max_guests` | `SMALLINT` | Số khách tối đa mỗi phòng | - |
| - | `price_per_night` | `NUMERIC(10,2)` | Giá/đêm hiện hành để lập quote | - |
| - | `currency` | `CHAR(3)` | Tiền tệ | - |
| - | `discount_policy` | `JSONB NULL` | Gói giảm giá đang gán (ID, phần trăm); `NULL` = không giảm | PP-DISCOUNT-S02 |
| - | `listing_status` | `ENUM(ACTIVE, ARCHIVED)` | `ARCHIVED` → từ chối booking mới cho phòng | PP-ROOM-S04 |
| - | `source_version` | `BIGINT` | Version event nguồn; bỏ event cũ | - |

### 3.2. provider_replica

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th (local copy from Kafka) |
| Mục đích | Bản sao cục bộ của provider: tên và **nơi nhận tiền** để release escrow mà không gọi Account. |
| Requirement | PP-MONEY-U01 🎁 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `provider_id` | `UUID` | Provider | PK + `RF` tới Account |
| - | `display_name` | `VARCHAR(150)` | Tên hiển thị trong booking | - |
| - | `payee_type` | `ENUM(PAYPAL_EMAIL, PAYPAL_MERCHANT_ID) NULL` | Loại định danh nhận tiền PayPal | PP-MONEY-U01 🎁 |
| - | `payee_value` | `VARCHAR(254) NULL` | Định danh nhận tiền; release escrow chuyển tới đây | PP-MONEY-U01 🎁 |
| - | `source_version` | `BIGINT` | Version event nguồn | - |

### 3.3. room_night_inventory

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | **Tồn kho authoritative** theo từng phòng và từng đêm. Hai bộ đếm `held` / `confirmed` thay cho cột status; khóa hàng (`SELECT ... FOR UPDATE`) theo từng đêm để hai instance Booking không bán quá số phòng. |
| Requirement | PP-BOOK-S02, PP-BOOK-U01 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-07 Room night inventory\|SM-07]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,FK | `room_id` | `UUID` | Phòng | PK + FK tới `room_replica` |
| PK | `stay_date` | `DATE` | Một đêm lưu trú (check-in tới trước check-out) | PK ghép |
| - | `held_quantity` | `SMALLINT` | Số phòng đang giữ chờ lễ tân duyệt; **không tự hết hạn** | PP-BOOK-S02 |
| - | `confirmed_quantity` | `SMALLINT` | Số phòng đã duyệt | SM-07 T2 |
| - | `version` | `INT` | Optimistic lock | PP-BOOK-U01 |

### 3.4. booking_quote

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Báo giá CP xin trước khi khách trả tiền, và báo giá cho khách squad đối tác qua PMS (D18-8): chốt giá/đêm, giảm giá đã áp và tổng tiền tại một thời điểm, kèm hạn dùng. Booking tạo sau đó dựa trên quote, nên đổi giá/gói sau này không làm sai booking cũ. |
| Requirement | PP-DISCOUNT-S02, G06, contract PP-API-06 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `quote_id` | `UUID` | Khóa chính | - |
| FK | `room_id` | `UUID` | Phòng được báo giá | FK |
| - | `check_in` | `DATE` | Ngày nhận phòng | - |
| - | `check_out` | `DATE` | Ngày trả phòng (không tính đêm này) | - |
| - | `nights` | `SMALLINT` | Số đêm = `check_out - check_in` | - |
| - | `quantity` | `SMALLINT` | Số phòng | - |
| - | `source` | `ENUM(CUSTOMER_PORTAL, PMS_PARTNER)` | Báo giá cho khách CP hay cho khách squad đối tác qua PMS | D18-8 |
| - | `membership_tier` | `ENUM(STANDARD, PREMIUM) NULL` | Hạng thành viên của khách do CP gửi; chỉ `PREMIUM` được giảm. `NULL` với báo giá đối tác, vì PMS không chở Premium | PP-DISCOUNT-S01, S02, D18-8; ràng buộc `CHECK` bên dưới |
| - | `membership_valid_until` | `DATE NULL` | Hạn Premium tại lúc quote → ghi lại **thời điểm xét điều kiện** | PP-DISCOUNT-S02 |
| - | `price_per_night` | `NUMERIC(10,2)` | Giá/đêm tại lúc quote | - |
| - | `subtotal` | `NUMERIC(10,2)` | Tổng trước giảm giá | - |
| - | `applied_discount` | `JSONB NULL` | Snapshot gói đã áp (ID, tên, phần trăm, số tiền giảm); `NULL` = không giảm | PP-DISCOUNT-S02, G06 |
| - | `total` | `NUMERIC(10,2)` | Số tiền khách phải trả; escrow phải giữ đúng số này | SM-09 T1 guard |
| - | `currency` | `CHAR(3)` | Tiền tệ | - |
| - | `expires_at` | `TIMESTAMPTZ` | Hạn dùng quote; booking hợp lệ khi còn hạn hoặc `captured_at <= expires_at` | SM-08 T1 |
| - | `created_at` | `TIMESTAMPTZ` | Thời điểm báo giá | - |

**Báo giá cho khách squad đối tác (D18-8).** Contract PMS yêu cầu chủ phòng tạo booking theo giá đã lưu của `quoteId`, nên Booking lưu cả báo giá đối tác ở bảng này: `source = PMS_PARTNER`, `membership_tier` và `membership_valid_until` `NULL`, `applied_discount` `NULL`, `total` = `subtotal`. Ràng buộc: `CHECK (source = 'PMS_PARTNER' OR membership_tier IS NOT NULL)`. Một báo giá chỉ dùng cho một booking (`reservation.quote_id` `UK`). Đã loại: bảng `partner_quote` riêng; tính lại giá lúc đặt. Hình ERD không vẽ `CHECK`.

### 3.5. reservation

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | **Primary Resource** của Provider Portal: một booking authoritative. Nhận từ CP (`rs.booking.create.request`) hoặc từ squad đối tác qua PMS; lễ tân duyệt hoặc hủy; mang thông tin thanh toán để PP release/refund escrow. |
| Requirement | PP-BOOK-S01, S02, U01, PP-MONEY-S01, M03, U01 🎁, PP-ROOM-M02, BE-M07 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-08 Reservation status\|SM-08]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `booking_id` | `UUID` | Khóa chính, contract `bookingId` | - |
| FK,UK | `quote_id` | `UUID NULL` | Quote làm căn cứ giá; `UK` → một quote chỉ dùng một lần. Booking từ PMS **có** `quote_id` (D18-8) | Quan hệ 0..1 - 0..1 |
| FK | `room_id` | `UUID` | Phòng được đặt | FK tới `room_replica` |
| FK | `provider_id` | `UUID` | Provider sở hữu → chỉ tài khoản này được duyệt | PP-MONEY-S01 (chỉ lễ tân duyệt), A13 |
| RF,UK | `order_id` | `UUID NULL` | Order bên CP; `UK` giúp nhận lại cùng request không tạo hai booking; `NULL` khi nguồn PMS | `RF` tới CP, idempotent |
| SK | `country_code` | `CHAR(2)` | Shard key (quốc gia của branch) | `SK`, BE-M07 |
| - | `source` | `ENUM(CUSTOMER_PORTAL, PMS_PARTNER)` | Booking đến từ CP hay squad đối tác qua PMS | PP-PMS-S02 |
| RF,UK | `pms_booking_id` | `VARCHAR(64) NULL` | ID booking bên PMS; `UK`; `NULL` khi nguồn CP; **proposed, waiting for Squad 10** | `RF` tới PMS Integration |
| - | `check_in` | `DATE` | Ngày nhận phòng | - |
| - | `check_out` | `DATE` | Ngày trả phòng | - |
| - | `quantity` | `SMALLINT` | Số phòng giữ | PP-BOOK-S02 |
| - | `adults` | `SMALLINT` | Số người lớn | PP-BOOK-S02: `quantity <= adults + children` |
| - | `children` | `SMALLINT` | Số trẻ em | PP-BOOK-S02 |
| - | `status` | `ENUM(PENDING_APPROVAL, CONFIRMED, CANCELLED)` | Chờ duyệt, đã xác nhận, đã hủy | SM-08 |
| - | `cancelled_by` | `ENUM(CUSTOMER, RECEPTIONIST) NULL` | Ai hủy: khách hay lễ tân | PP-MONEY-S01 (cả hai đều hủy được) |
| - | `cancellation_reason` | `VARCHAR(500) NULL` | Lý do hủy | - |
| - | `total_amount` | `NUMERIC(10,2)` | Tổng tiền booking | - |
| - | `currency` | `CHAR(3)` | Tiền tệ | - |
| - | `payment_mode` | `ENUM(SIMULATED, DIRECT, ESCROW, OWNER_COLLECTED)` | Cách thanh toán; giữ đủ 3 giá trị của contract để tương thích CP, team dùng `ESCROW`; `OWNER_COLLECTED` cho booking `source = PMS_PARTNER`: Provider Portal tự thu tiền, chi tiết ở bảng `owner_payment` (contract PMS phần 4 (bản 18/12); hình ERD v0.2.1 còn ghi tên cũ `PARTNER_COLLECTED`) | PP-MONEY-U01 🎁; nếu bỏ bonus thì dùng `DIRECT` |
| - | `payment_gateway` | `ENUM(NONE, STRIPE, PAYPAL)` | Cổng thanh toán (PayPal sandbox); `NONE` khi `OWNER_COLLECTED` | G02 |
| - | `payment_reference` | `VARCHAR(64) NULL` | Tham chiếu thanh toán gốc do CP gửi; giữ để báo kết quả và đối soát; `NULL` chỉ khi `OWNER_COLLECTED`; mã thu tiền khi đó ở `owner_payment.capture_reference` | PP-MONEY-M03 (giữ tham chiếu) |
| - | `payment_status` | `ENUM(SIMULATED_ISSUED, CAPTURED, CAPTURED_HELD) NULL` | Trạng thái tiền lúc CP gửi booking; với escrow là `CAPTURED_HELD` (đã thu, đang giữ); `NULL` chỉ khi `OWNER_COLLECTED` | PP-MONEY-U01 🎁 |
| - | `captured_at` | `TIMESTAMPTZ NULL` | Thời điểm CP capture tiền | SM-08 T1 guard |
| - | `decided_at` | `TIMESTAMPTZ NULL` | Thời điểm lễ tân duyệt/hủy | - |
| - | `created_at` | `TIMESTAMPTZ` | Thời điểm tạo | - |
| - | `updated_at` | `TIMESTAMPTZ` | Thời điểm sửa | - |
| - | `version` | `INT` | Optimistic lock: hai instance Booking không ghi đè quyết định của nhau | PP-BOOK-U01 |

### 3.6. booking_directory

| Hạng mục | Nội dung |
|---|---|
| Vị trí | global (not sharded) |
| Mục đích | Bảng tra **global** từ `booking_id` tới shard. Luồng tạo ghi trước để cố định shard, kể cả khi chưa có reservation. Reconciler đối soát tại shard đã ghi và giữ dòng trong khi kết quả chưa rõ (D05 §5.3). Redis chỉ là cache cho tra cứu. |
| Requirement | BE-M07 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `booking_id` | `UUID` | Booking; đề xuất UUIDv5 từ ID nghiệp vụ với namespace theo nguồn và thao tác để retry giữ nguyên khóa | PK + `RF` |
| - | `shard_id` | `VARCHAR(8)` | Shard được TX-G đầu tiên cố định cho booking | D05 §5.3 |
| - | `request_fingerprint` | Dấu băm của payload nghiệp vụ chuẩn hóa | Kiểm retry giữ nguyên nội dung, bỏ metadata của từng lần gửi. **Đề xuất, vẽ vào ERD khi duyệt** (PQ-46/54) | D05 §5.3 |
| - | `touched_at` | `TIMESTAMPTZ` | Lần cuối nhận request tạo booking khớp binding, dùng để theo dõi và đối soát. **Đề xuất, vẽ vào ERD khi duyệt** (PQ-46) | D05 §5.3 |
| - | `created_at` | `TIMESTAMPTZ` | Thời điểm ghi | - |

### 3.7. reservation_guest

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Thông tin khách đặt phòng tại thời điểm đặt (snapshot). Tách khỏi `reservation` vì là dữ liệu cá nhân, quan hệ 1 - 1. |
| Requirement | PP-BOOK-S01, PP-DISCOUNT-S02 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,FK | `booking_id` | `UUID` | Booking | PK + FK, quan hệ 1 - 1 |
| RF | `customer_id` | `UUID NULL` | Khách bên CP; `NULL` khi khách đến từ squad đối tác | `RF` tới CP |
| - | `full_name` | `VARCHAR(120)` | Họ tên khách | PP-BOOK-S01 |
| - | `email` | `VARCHAR(254)` | Email khách | PP-BOOK-S01 |
| - | `phone_e164` | `VARCHAR(16)` | Phone khách | PP-BOOK-S01 |
| - | `country_code` | `CHAR(2)` | Quốc gia của khách | - |
| - | `membership_tier` | `ENUM(STANDARD, PREMIUM) NULL` | Hạng thành viên lúc đặt | PP-BOOK-S01 (thông tin thành viên), PP-DISCOUNT-S02 |
| - | `membership_valid_until` | `DATE NULL` | Hạn Premium lúc đặt | PP-DISCOUNT-S02 |

### 3.8. workflow_archive

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th (PP-ROOM-M02) |
| Mục đích | Archive **quy trình** của booking (ẩn khỏi danh sách đang xử lý). Có dòng = đã archive, xóa dòng = khôi phục. Khác hủy booking và khác xóa phòng: không đổi `status`, không nhả phòng. |
| Requirement | PP-ROOM-M02, A11 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-08 Reservation status\|SM-08]] (trục độc lập) |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,FK | `booking_id` | `UUID` | Booking được archive | PK + FK, quan hệ 1 - 0..1 |
| - | `archived_at` | `TIMESTAMPTZ` | Thời điểm archive | - |
| - | `note` | `VARCHAR(255) NULL` | Ghi chú của lễ tân | - |

### 3.9. escrow_transaction

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Khoản tiền **đang được giữ** cho một booking theo mô hình escrow: CP authorize + capture vào tài khoản platform; PP giữ tới khi lễ tân duyệt **và** tới ngày check-in, rồi **release** cho provider (job đầu ngày `check_in`, giờ branch); khách hủy trước check-in thì **refund** (Rationale R13 phương án A, theo CP C4). |
| Requirement | PP-MONEY-U01 🎁, PP-MONEY-M03 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-09 Escrow transaction\|SM-09]], [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-11 Funds status gửi CP\|SM-11]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `escrow_id` | `UUID` | Khóa chính | - |
| FK,UK | `booking_id` | `UUID` | Booking; `UK` → mỗi booking tối đa một escrow | Quan hệ 1 - 0..1 |
| - | `capture_reference` | `VARCHAR(64)` | ID capture PayPal do CP tạo; cần để refund đúng giao dịch | PP-MONEY-U01 🎁 |
| - | `amount` | `NUMERIC(10,2)` | Số tiền đang giữ = `total` của quote | SM-09 T1 |
| - | `currency` | `CHAR(3)` | Tiền tệ | - |
| - | `status` | `ENUM(HELD, RELEASE_PENDING, RELEASED, REFUND_PENDING, REFUNDED, FAILED)` | Guard cho hủy booking: chỉ refund khi `HELD` hoặc `FAILED` (tiền còn giữ). Trước check-in escrow luôn `HELD`; từ check-in khách nhận `CHECK_IN_REACHED`, lễ tân theo PQ-37 (Rationale R13, phương án A 2026-11-24). Job release đọc cùng cột này. Đang giữ, chờ release/refund, đã release, đã refund, lỗi | SM-09 |
| - | `held_at` | `TIMESTAMPTZ` | Thời điểm bắt đầu giữ | - |
| - | `settled_at` | `TIMESTAMPTZ NULL` | Thời điểm release/refund xong | - |

### 3.10. payment_operation

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Mỗi lần gọi PayPal để release hay refund là một dòng. Gọi qua mạng không cùng transaction với DB nên cần bảng này để **idempotent**, thử lại và đối soát khi timeout. Lời gọi đi qua **circuit breaker `paypal`**; breaker `OPEN` thì dòng giữ `REQUESTED` và job đối soát gửi lại cùng `idempotency_key` (Rationale R13a, SM-10 T6). |
| Requirement | PP-MONEY-U01 🎁, PP-MONEY-M03, D03 R14 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-10 Payment operation\|SM-10]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `operation_id` | `UUID` | Khóa chính | - |
| FK | `escrow_id` | `UUID` | Escrow được xử lý; một escrow có thể có nhiều lần thử | Quan hệ 1 - 0..N |
| - | `operation_type` | `ENUM(ESCROW_RELEASE, ESCROW_REFUND)` | Release cho provider hay refund cho khách. Không có payout riêng vì escrow **thay thế** luồng Medium | AGENTS §3b.1 |
| UK | `idempotency_key` | `VARCHAR(80)` | `{bookingId}-{type}-{attempt}`, gửi làm header `PayPal-Request-Id` → gọi lại không chuyển tiền hai lần | `UK` |
| - | `amount` | `NUMERIC(10,2)` | Số tiền thao tác | - |
| - | `currency` | `CHAR(3)` | Tiền tệ | - |
| - | `status` | `ENUM(REQUESTED, SUCCEEDED, FAILED, UNKNOWN)` | Đã gửi, thành công, lỗi, chưa rõ (timeout) | SM-10 |
| - | `gateway_reference` | `VARCHAR(64) NULL` | ID giao dịch PayPal trả về | PP-MONEY-M03 (giữ tham chiếu khoản trả lại) |
| - | `failure_reason` | `VARCHAR(255) NULL` | Lý do lỗi của payment provider, báo lại CP | PP-MONEY-M03 |
| - | `attempt_count` | `SMALLINT` | Số lần đã gọi | SM-10 T4 |
| - | `requested_at` | `TIMESTAMPTZ` | Thời điểm tạo yêu cầu | - |
| - | `completed_at` | `TIMESTAMPTZ NULL` | Thời điểm có kết quả cuối | - |

### 3.11. room_directory_replica

| Hạng mục | Nội dung |
|---|---|
| Vị trí | global (not sharded) |
| Mục đích | Bản sao `room_directory` của Catalogue: `rs.booking.quote.request`, `rs.booking.create.request` chỉ có `roomId` nên Booking cần bảng này để chọn shard mà **không** đọc DB của Catalogue (BE-U03) và không dò mọi shard (BE-M07). Nạp từ `pp.catalogue.listing-changed` qua outbox của shard (D05 §5.4: global không có consumer group riêng); Redis `room:{roomId}:shard` đứng trước. |
| Requirement | BE-M07, BE-U03 (PQ-23, PQ-43) |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `room_id` | `UUID` | Phòng | `RF` tới Catalogue |
| - | `shard_id` | `VARCHAR(8)` | Shard chứa `room_replica` và booking của phòng | Suy từ `countryCode` của branch trong event |
| - | `source_version` | `BIGINT` | Version event nguồn; bỏ event cũ | - |
| - | `updated_at` | `TIMESTAMPTZ` | Thời điểm cập nhật | - |

Phòng vừa tạo mà event chưa tới thì trả lỗi thử lại được; không tự dò shard.

## 4. Quan hệ

| # | Cha | Con | Bản số (cha : con) | Nét | Cột nối | Ý nghĩa |
|---|---|---|---|---|---|---|
| b1 | `room_listing` (stub) | `room_replica` | 1 : 0..1 | Nét đứt (`RF`) | `room_id` | Mỗi listing tối đa một bản sao trong Booking |
| b2 | `provider_account` (stub) | `provider_replica` | 1 : 0..1 | Nét đứt (`RF`) | `provider_id` | Mỗi provider tối đa một bản sao |
| b3 | `provider_replica` | `room_replica` | 1 : 0..N | Nét liền (FK) | `provider_id` | Provider sở hữu nhiều phòng |
| b4 | `room_replica` | `room_night_inventory` | 1 : 0..N | Nét liền (FK) | `room_id` | Phòng có tồn kho theo từng đêm |
| b5 | `room_replica` | `reservation` | 1 : 0..N | Nét liền (FK) | `room_id` | Phòng có nhiều booking |
| b6 | `provider_replica` | `reservation` | 1 : 0..N | Nét liền (FK) | `provider_id` | Provider có nhiều booking |
| b7 | `room_replica` | `booking_quote` | 1 : 0..N | Nét liền (FK) | `room_id` | Phòng có nhiều quote |
| b8 | `booking_quote` | `reservation` | 0..1 : 0..1 | Nét liền (FK) | `quote_id` | Booking từ CP hoặc PMS dùng một quote; quote dùng tối đa một lần |
| b9 | `reservation` | `booking_directory` | 1 : 1 | Nét đứt (`RF`) | `booking_id` | Mỗi booking có đúng một dòng tra cứu global |
| b10 | `customer_order` (stub) | `reservation` | 1 : 0..1 | Nét đứt (`RF`) | `order_id` | Mỗi order của CP tạo tối đa một booking |
| b11 | `pms_forwarded_booking` (stub) | `reservation` | 1 : 0..1 | Nét đứt (`RF`) | `pms_booking_id` | Mỗi booking PMS chuyển tới tạo tối đa một booking |
| b12 | `reservation` | `reservation_guest` | 1 : 1 | Nét liền (FK) | `booking_id` | Mỗi booking có đúng một bản ghi khách |
| b13 | `reservation` | `workflow_archive` | 1 : 0..1 | Nét liền (FK) | `booking_id` | Booking có thể được archive quy trình |
| b14 | `reservation` | `escrow_transaction` | 1 : 0..1 | Nét liền (FK) | `booking_id` | Booking escrow có một khoản giữ tiền |
| b15 | `escrow_transaction` | `payment_operation` | 1 : 0..N | Nét liền (FK) | `escrow_id` | Mỗi escrow có các lần gọi release/refund |
| b16 | `customer_account` (stub) | `reservation_guest` | 1 : 0..N | Nét đứt (`RF`) | `customer_id` | Một khách CP có nhiều booking |
| b17 | `room_listing` (stub) | `room_directory_replica` | 1 : 0..1 | Nét đứt (`RF`) | `room_id` | Mỗi phòng tối đa một dòng tra shard (PQ-43, hình ERD v0.2.1; nối từ stub `room_listing` có sẵn, bảng nằm giữa `room_replica` và `provider_replica`) |

## 5. Stub và store ngoài database

Stub là bảng xám "ref only": chỉ một dòng khóa của bảng thuộc service khác, nằm **ngoài** boundary. Service này không đọc/ghi bảng đó, chỉ giữ ID (cột `RF`).

| Stub | Service sở hữu | Khóa | Cột `RF` trỏ tới |
|---|---|---|---|
| `room_listing` | Catalogue Service | `room_id` | `room_id` ở `room_replica`, `room_directory_replica` |
| `provider_account` | Account Service | `provider_id` | `provider_id` ở `provider_replica` |
| `customer_order` | Customer Portal | `order_id` | `order_id` ở `reservation` |
| `pms_forwarded_booking` | PMS Integration Service | `pms_booking_id` | `pms_booking_id` ở `reservation` |
| `customer_account` | Customer Portal | `customer_id` | `customer_id` ở `reservation_guest` |

| Store | Nội dung | Requirement |
|---|---|---|
| Redis: Booking Routing Cache | Redis cache của `booking_directory`: `booking:{bookingId}:shard`, và của `room_directory_replica`: `room:{roomId}:shard` (PQ-43). Ánh xạ bất biến, TTL 24 h, Redis lỗi thì đọc `booking_global` (D05 §8.1) | BE-M07 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-erd-v02.excalidraw|Booking Service ERD (Excalidraw)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State machines SM-01 → SM-18]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions|ERD Design Conventions]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline|D01 Requirement Baseline]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01 Bonus Feature]]
