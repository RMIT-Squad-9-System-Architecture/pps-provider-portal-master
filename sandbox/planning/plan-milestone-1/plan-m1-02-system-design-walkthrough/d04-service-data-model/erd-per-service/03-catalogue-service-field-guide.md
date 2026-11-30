---
id: PLAN-M1-02
design: D04
tags: [planning, milestone-1, design-walkthrough, data-model, erd, field-guide, pps]
aliases: [D04 Field Guide Catalogue Service, Giải thích trường Catalogue Service]
status: Draft
created: 2026-11-24
---
# 📖 D04 - Field Guide 03 - Catalogue Service

> [!abstract] Tóm tắt
> Giải thích **mục đích từng trường** của view [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-erd-v02.excalidraw|Catalogue Service ERD]]. Catalogue Service là **nguồn authoritative** của branch, phòng, ảnh, tiện nghi và gói giảm giá. Shard theo quốc gia của branch; `country`, `city` copy vào mọi shard; gói giảm giá và `room_directory` ở schema global. Xóa phòng = chuyển sang bảng archive riêng (PP-ROOM-S04). Khóa và kiểu dữ liệu sinh từ cùng nguồn với file Excalidraw (draft v0.2) nên khớp từng cột; phần "Mục đích" và "Requirement / ghi chú" là diễn giải của nhóm, **đề xuất, chờ team review**. Nhãn 🎁 = phục vụ bonus feature theo [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]] · View: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-erd-v02.excalidraw|Catalogue Service ERD]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/02-account-service-field-guide|Account Service fields]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/04-search-service-field-guide|Search Service fields]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Tổng quan bảng trong view]] |
| 2 | [[#2. Sơ đồ]] |
| 3 | [[#3. Giải thích từng bảng]] |
| 4 | [[#4. Quan hệ]] |
| 5 | [[#5. Stub và store ngoài database]] |

## 1. Tổng quan bảng trong view

Catalogue DB: PostgreSQL. Shards vn, th by country of the branch + global schema. Authoritative owner of branches, rooms, images, amenities, discounts.

**Sửa 2026-11-25 (PQ-44):** `catalogue_vn`, `catalogue_th`, `catalogue_global` là **ba instance** PostgreSQL; ghi `room_directory` trước, shard sau ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.4. Các luồng khác|D05 §5.4]]). Đề xuất thêm bảng global `branch_directory` (`branch_id` PK → `shard_id`) vì hiện chưa có đường tra `branchId` → shard - **Đề xuất D05, chưa có trên ERD v0.2.1** (PQ-46).

| #   | Bảng                                                     | Vị trí                                       | Vai trò                                                                                                                                                                                                                    | Requirement chính                                  | State machine                                                                                                                                       |
| --- | -------------------------------------------------------- | -------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| 3.1 | [[#3.1. discount_package\|`discount_package`]]           | global (not sharded)                         | Gói giảm giá do lễ tân định nghĩa (nhiều gói mỗi provider), áp cho khách **Premium**, hiệu lực tới khi hủy chương trình.                                                                                                   | PP-DISCOUNT-S01, PP-DISCOUNT-S02                   | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package\|SM-06]]                   |
| 3.2 | [[#3.2. country\|`country`]]                             | reference data, copied to every shard        | Danh mục quốc gia mà **chỗ ở** được phép đặt (VN, TH - S1-02).                                                                                                                                                             | PP-ROOM-S01, Forum D02 §1a (≥ 2 quốc gia)          | -                                                                                                                                                   |
| 3.3 | [[#3.3. city\|`city`]]                                   | reference data, copied to every shard        | Danh mục city (đơn vị hành chính cấp 1: tỉnh/thành của VN, changwat/Bangkok của TH) thuộc tiểu vùng của squad.                                                                                                             | PP-ROOM-S01, PP-SEARCH-S01, PP-EVENT-S01           | -                                                                                                                                                   |
| 3.4 | [[#3.4. branch\|`branch`]]                               | shard: vn \| th                              | Một **cơ sở lưu trú** (chi nhánh) của provider.                                                                                                                                                                            | PP-ROOM-S01                                        | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-05 Branch room image lifecycle\|SM-05]] T3     |
| 3.5 | [[#3.5. archived_room_listing\|`archived_room_listing`]] | shard: vn \| th (archive table, PP-ROOM-S04) | **Bảng archive riêng** cho phòng đã xóa: khi xóa, dòng chuyển từ `room_listing` sang đây trong một transaction, **giữ nguyên `room_id`** để booking cũ vẫn tham chiếu được, và truy vấn active không bao giờ đọc bảng này. | PP-ROOM-S04                                        | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-05 Branch room image lifecycle\|SM-05]] T2     |
| 3.6 | [[#3.6. room_listing\|`room_listing`]]                   | shard: vn \| th                              | Một **listing phòng** của branch: một loại phòng cùng số lượng phòng giống nhau.                                                                                                                                           | PP-ROOM-S02, S03, S06, PP-DISCOUNT-S01, PP-PMS-S02 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-05 Branch room image lifecycle\|SM-05]] T1, T2 |
| 3.7 | [[#3.7. room_directory\|`room_directory`]]               | global (not sharded)                         | Bảng tra **global**: `room_id` → shard, kể cả phòng đã archive.                                                                                                                                                            | PP-ROOM-S04, BE-M07                                | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-05 Branch room image lifecycle\|SM-05]]        |
| 3.8 | [[#3.8. room_image\|`room_image`]]                       | shard: vn \| th                              | Ảnh của phòng (nhiều ảnh mỗi phòng).                                                                                                                                                                                       | PP-ROOM-S05, PP-SEARCH-S03                         | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-05 Branch room image lifecycle\|SM-05]] T4     |
| 3.9 | [[#3.9. room_amenity\|`room_amenity`]]                   | shard: vn \| th                              | Tiện nghi gán cho phòng, theo **danh mục cố định** của domain (enum 7 giá trị), không phải tag tự do.                                                                                                                      | PP-ROOM-S06, PP-ROOM-M01, A05                      | -                                                                                                                                                   |

Cột **Khóa**: `PK` khóa chính · `FK` khóa ngoại cùng database (nét liền) · `UK` unique · `SK` shard key · `RF` tham chiếu theo ID sang nơi khác (nét đứt, không có ràng buộc DB). Kiểu có `NULL` là cột cho phép rỗng; mọi cột khác `NOT NULL`. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-field-guide|Legend field guide]].

## 2. Sơ đồ

Sơ đồ chính thức (Excalidraw):

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-erd-v02.excalidraw]]

Bản đồ rút gọn để đọc nhanh quan hệ (nhãn cạnh = bản số phía cha : phía con; nét đứt = `RF`, không có ràng buộc DB):

```mermaid
flowchart TB
    subgraph OWN["Catalogue Service"]
        n_package["discount_package"]
        n_country["country"]
        n_city["city"]
        n_branch["branch"]
        n_archived["archived_room_listing"]
        n_room["room_listing"]
        n_roomdir["room_directory"]
        n_image["room_image"]
        n_amenity["room_amenity"]
    end
    subgraph EXT0["Account Service - ref only"]
        n_stub_pa["provider_account"]
    end
    subgraph STORE["Store ngoài database"]
        n_r2rooms["Cloudflare R2 bucket: pp-room-images"]
    end
    n_stub_pa -.->|"1 : 0..N"| n_branch
    n_stub_pa -.->|"1 : 0..N"| n_package
    n_package -.->|"0..1 : 0..N"| n_room
    n_country -->|"1 : 0..N"| n_city
    n_city -->|"1 : 0..N"| n_branch
    n_branch -->|"1 : 0..N"| n_room
    n_branch -->|"1 : 0..N"| n_archived
    n_room -->|"1 : 0..N"| n_image
    n_room -->|"1 : 0..N"| n_amenity
    n_room -.->|"1 : 1"| n_roomdir
    n_image -.->|"1 : 1..N"| n_r2rooms
    classDef tbl fill:#d6eaf8,stroke:#1F618D,color:#1a1a1a
    classDef stub fill:#eaecee,stroke:#5D6D7E,color:#1a1a1a,stroke-dasharray: 5 5
    classDef store fill:#fef9e7,stroke:#9A7D0A,color:#1a1a1a
    class n_package,n_country,n_city,n_branch,n_archived,n_room,n_roomdir,n_image,n_amenity tbl
    class n_stub_pa stub
    class n_r2rooms store
    style OWN fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style EXT0 fill:#f8f9f9,stroke:#5D6D7E,color:#1a1a1a
    style STORE fill:#fffdf5,stroke:#9A7D0A,color:#1a1a1a
```

## 3. Giải thích từng bảng

### 3.1. discount_package

| Hạng mục | Nội dung |
|---|---|
| Vị trí | global (not sharded) |
| Mục đích | Gói giảm giá do lễ tân định nghĩa (nhiều gói mỗi provider), áp cho khách **Premium**, hiệu lực tới khi hủy chương trình. Đặt ở schema **global** vì một provider có thể có branch ở cả hai shard và cùng một gói gán được cho phòng ở shard nào cũng được. |
| Requirement | PP-DISCOUNT-S01, PP-DISCOUNT-S02 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package\|SM-06]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `package_id` | `UUID` | Khóa chính | - |
| RF | `provider_id` | `UUID` | Provider sở hữu gói | `RF` tới Account |
| - | `name` | `VARCHAR(100)` | Tên gói hiển thị cho lễ tân và khách | PP-DISCOUNT-S01 |
| - | `percent_off` | `NUMERIC(5,2)` | Phần trăm giảm, `0 < x <= 100`, hai chữ số thập phân | SM-06 T1 guard |
| - | `status` | `ENUM(ACTIVE, CANCELLED)` | Gói còn hiệu lực hay đã hủy chương trình | PP-DISCOUNT-S01 ("hiệu lực tới khi hủy") |
| - | `created_at` | `TIMESTAMPTZ` | Thời điểm tạo | - |
| - | `cancelled_at` | `TIMESTAMPTZ NULL` | Thời điểm hủy; quote/booking cũ giữ giá nhờ snapshot `applied_discount` | PP-DISCOUNT-S02, G06 |
| - | `version` | `INT` | Optimistic lock | - |

### 3.2. country

| Hạng mục | Nội dung |
|---|---|
| Vị trí | reference data, copied to every shard |
| Mục đích | Danh mục quốc gia mà **chỗ ở** được phép đặt (VN, TH - S1-02). Là dữ liệu tham chiếu nhỏ, ít đổi nên **copy vào mọi shard** để FK từ `city`/`branch` vẫn là nét liền trong từng shard. |
| Requirement | PP-ROOM-S01, Forum D02 §1a (≥ 2 quốc gia) |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `country_code` | `CHAR(2)` | Mã ISO alpha-2 (`VN`, `TH`) | Tiền tố của `city_code` |
| - | `name` | `VARCHAR(60)` | Tên quốc gia hiển thị | - |
| - | `shard_id` | `VARCHAR(8)` | Shard chứa branch/phòng của quốc gia này | Geo Model §5 |
| - | `address_levels` | `SMALLINT` | Số cấp hành chính dưới city: VN = 1 (xã/phường), TH = 2 (amphoe + tambon). FE dựa vào đây để đổi số ô nhập địa chỉ; BE kiểm tra lại | Geo Model, `CountryAddressPolicy` |

### 3.3. city

| Hạng mục | Nội dung |
|---|---|
| Vị trí | reference data, copied to every shard |
| Mục đích | Danh mục city (đơn vị hành chính cấp 1: tỉnh/thành của VN, changwat/Bangkok của TH) thuộc tiểu vùng của squad. `city_code` là khóa dùng chung với CP cho search và sự kiện. |
| Requirement | PP-ROOM-S01, PP-SEARCH-S01, PP-EVENT-S01 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `city_code` | `VARCHAR(6)` | Mã city dùng chung toàn squad, ví dụ `TH-BKK`; 2 ký tự đầu là quốc gia | Contract `cityCode`; S1-14 chốt với CP |
| FK | `country_code` | `CHAR(2)` | Quốc gia chứa city | FK nét liền (cùng shard) |
| - | `name` | `VARCHAR(80)` | Tên city tiếng Anh | - |
| - | `local_name` | `VARCHAR(80)` | Tên bản địa (tiếng Việt / tiếng Thái) | - |
| - | `admin_unit_name` | `VARCHAR(120)` | Loại đơn vị hành chính (tỉnh, thành phố trực thuộc TW, changwat...) | Geo Model |
| - | `time_zone` | `VARCHAR(40)` | Múi giờ IANA (`Asia/Bangkok`); dùng để tính ngày theo giờ địa phương (check-in, sự kiện đang diễn ra) | PP-EVENT-U02 🎁 |

### 3.4. branch

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Một **cơ sở lưu trú** (chi nhánh) của provider. Một provider có nhiều branch; mỗi branch nằm ở một city thuộc tiểu vùng squad và quyết định shard của mọi phòng bên trong. |
| Requirement | PP-ROOM-S01 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-05 Branch room image lifecycle\|SM-05]] T3 |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `branch_id` | `UUID` | Khóa chính | - |
| RF | `provider_id` | `UUID` | Provider sở hữu branch | `RF` tới Account |
| - | `name` | `VARCHAR(150)` | Tên branch; chữ Latin hoặc Thái, kiểm ở FE và BE (D05 §7.1) | PQ-51 |
| SK | `country_code` | `CHAR(2)` | Quốc gia của branch = **shard key** của Catalogue, Search, Booking. Phải bằng tiền tố của `city_code` | `SK`, Geo Model §5 |
| FK | `city_code` | `VARCHAR(6)` | City của branch; chỉ nhận city trong danh mục của squad | PP-ROOM-S01 |
| - | `subdivision_name` | `VARCHAR(100)` | Đơn vị dưới city cấp thứ nhất (xã/phường VN, amphoe TH), lưu dạng chuỗi chứ không lưu danh mục đầy đủ | Geo Model §2 |
| - | `subdivision_level2_name` | `VARCHAR(100) NULL` | Cấp thứ hai (tambon TH); `NULL` với VN | Geo Model |
| - | `address_line` | `VARCHAR(255)` | Số nhà, đường | - |
| - | `postal_code` | `VARCHAR(10) NULL` | Mã bưu chính, tùy chọn | - |
| - | `created_at` | `TIMESTAMPTZ` | Thời điểm tạo | - |
| - | `updated_at` | `TIMESTAMPTZ` | Thời điểm sửa | - |
| - | `deleted_at` | `TIMESTAMPTZ NULL` | Soft delete; chỉ xóa được khi không còn phòng active | SM-05 T3 |
| - | `version` | `INT` | Optimistic lock | - |

### 3.5. archived_room_listing

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th (archive table, PP-ROOM-S04) |
| Mục đích | **Bảng archive riêng** cho phòng đã xóa: khi xóa, dòng chuyển từ `room_listing` sang đây trong một transaction, **giữ nguyên `room_id`** để booking cũ vẫn tham chiếu được, và truy vấn active không bao giờ đọc bảng này. |
| Requirement | PP-ROOM-S04 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-05 Branch room image lifecycle\|SM-05]] T2 |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `room_id` | `UUID` | Giữ nguyên ID của phòng gốc | PP-ROOM-S04 (giữ ID và tham chiếu) |
| FK | `branch_id` | `UUID` | Branch chứa phòng | FK |
| SK | `country_code` | `CHAR(2)` | Shard key, như bảng gốc | `SK` |
| - | `name` | `VARCHAR(120)` | Tên phòng tại lúc archive | - |
| - | `room_type` | `ENUM(BUNK_BED, SINGLE_TWIN_BED, DOUBLE_BED)` | Loại phòng tại lúc archive | - |
| - | `quantity` | `SMALLINT` | Số phòng tại lúc archive | - |
| - | `price_per_night` | `NUMERIC(10,2)` | Giá/đêm tại lúc archive | - |
| - | `listing_snapshot` | `JSONB` | Toàn bộ phần còn lại của listing lúc archive (mô tả, ảnh, tiện nghi, gói giảm giá) dạng JSONB | SM-05 T2 |
| - | `archived_at` | `TIMESTAMPTZ` | Thời điểm archive | - |
| - | `archive_reason` | `VARCHAR(255) NULL` | Lý do lễ tân nhập, tùy chọn | - |

### 3.6. room_listing

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Một **listing phòng** của branch: một loại phòng cùng số lượng phòng giống nhau. Đây là bản authoritative; Search, Booking, PMS Integration giữ bản sao nhận qua `pp.catalogue.listing-changed`. |
| Requirement | PP-ROOM-S02, S03, S06, PP-DISCOUNT-S01, PP-PMS-S02 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-05 Branch room image lifecycle\|SM-05]] T1, T2 |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `room_id` | `UUID` | Khóa chính, giữ nguyên cả khi archive | Contract `roomId` |
| FK | `branch_id` | `UUID` | Branch chứa listing | FK |
| SK | `country_code` | `CHAR(2)` | Shard key, lặp từ branch để định tuyến mà không cần join | `SK` |
| RF | `discount_package_id` | `UUID NULL` | Gói giảm giá đang gán; `NULL` = không giảm. Một phòng tối đa một gói (contract: "policies never stack") | PP-DISCOUNT-S01; `RF` vì gói ở instance `global` |
| - | `name` | `VARCHAR(120)` | Tên listing; chữ Latin hoặc Thái, kiểm ở FE và BE (D05 §7.1) | PP-SEARCH-S03, PQ-51 |
| - | `description` | `VARCHAR(2000) NULL` | Mô tả phòng | - |
| - | `room_type` | `ENUM(BUNK_BED, SINGLE_TWIN_BED, DOUBLE_BED)` | Loại phòng: giường tầng, đơn/đôi riêng, giường đôi - tách khỏi loại provider | A06, PP-SEARCH-M01 🎁 |
| - | `max_guests` | `SMALLINT` | Số khách tối đa mỗi phòng; dùng lọc tìm kiếm theo số khách | PP-SEARCH-S01 |
| - | `quantity` | `SMALLINT` | Tổng số phòng cùng loại trong listing | PP-ROOM-S02 |
| - | `price_per_night` | `NUMERIC(10,2)` | Giá một phòng một đêm | PP-SEARCH-S03 |
| - | `currency` | `CHAR(3)` | Mã tiền tệ ISO 4217 | - |
| - | `shared_to_pms` | `BOOLEAN` | Provider chọn chia sẻ phòng này sang PMS; chỉ có tác dụng khi gói PMS còn hạn | PP-PMS-S02, Forum D02 |
| - | `active_booking_count` | `INT` | Bản sao số booking còn hiệu lực của phòng (Booking báo qua `pp.booking.inventory-changed`); `> 0` thì chặn archive | SM-05 T2 |
| - | `created_at` | `TIMESTAMPTZ` | Thời điểm tạo | - |
| - | `updated_at` | `TIMESTAMPTZ` | Thời điểm sửa | - |
| - | `version` | `INT` | Optimistic lock; cũng là `source_version` gửi kèm event cho bản sao | - |

### 3.7. room_directory

| Hạng mục | Nội dung |
|---|---|
| Vị trí | global (not sharded) |
| Mục đích | Bảng tra **global**: `room_id` → shard, kể cả phòng đã archive. Cho phép mở phòng theo ID (ví dụ từ booking cũ) mà không quét mọi shard. |
| Requirement | PP-ROOM-S04, BE-M07 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-05 Branch room image lifecycle\|SM-05]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `room_id` | `UUID` | Phòng được tra | `RF` tới `room_listing` / `archived_room_listing` ở shard |
| - | `shard_id` | `VARCHAR(8)` | Shard chứa phòng | - |
| - | `state` | `ENUM(ACTIVE, ARCHIVED)` | Phòng đang active hay đã archive → biết đọc bảng nào. Cập nhật sau qua outbox của shard nên chỉ là **gợi ý**; sai thì đọc bảng còn lại trong cùng shard (D05 §5.4) | SM-05 T2 |
| - | `updated_at` | `TIMESTAMPTZ` | Thời điểm cập nhật | - |

### 3.8. room_image

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Ảnh của phòng (nhiều ảnh mỗi phòng). File nằm ở R2; DB chỉ giữ object key của bản lớn và thumbnail cùng metadata. Mỗi phòng **tối đa 10 ảnh** chưa xóa, kiểm khi tải lên trong cùng transaction (SM-05 T5); phòng cần **ít nhất 1 ảnh** mới hiện cho khách (R16). |
| Requirement | PP-ROOM-S05, PP-SEARCH-S03 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-05 Branch room image lifecycle\|SM-05]] T4 |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `image_id` | `UUID` | Khóa chính | - |
| FK | `room_id` | `UUID` | Phòng chứa ảnh | FK |
| RF | `object_key` | `VARCHAR(255)` | Key bản 1600 px WebP trong bucket `pp-room-images` | `RF` tới store R2 |
| RF | `thumbnail_object_key` | `VARCHAR(255)` | Key bản 400 px cho danh sách kết quả | `RF` tới store R2 |
| - | `content_type` | `ENUM(IMAGE_WEBP)` | Định dạng sau khi chuẩn hóa; mọi ảnh đều chuyển sang WebP | - |
| - | `width_px` | `SMALLINT` | Chiều rộng bản lớn | - |
| - | `height_px` | `SMALLINT` | Chiều cao bản lớn | - |
| - | `size_bytes` | `INT` | Dung lượng bản lớn | - |
| - | `sort_order` | `SMALLINT` | Thứ tự hiển thị; ảnh đầu là ảnh bìa | - |
| - | `uploaded_at` | `TIMESTAMPTZ` | Thời điểm upload | - |
| - | `deleted_at` | `TIMESTAMPTZ NULL` | Soft delete; object R2 giữ lại để snapshot của archive vẫn trỏ được | SM-05 T4 |

### 3.9. room_amenity

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Tiện nghi gán cho phòng, theo **danh mục cố định** của domain (enum 7 giá trị), không phải tag tự do. Khóa ghép nên một tiện nghi không thể gán hai lần. |
| Requirement | PP-ROOM-S06, PP-ROOM-M01, A05 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,FK | `room_id` | `UUID` | Phòng được gán | PK + FK |
| PK | `amenity` | `ENUM(FREE_WIFI, PRIVATE_BATHROOM, AIR_CONDITIONING, DISABLED_FACILITIES, KITCHEN, WASHING_MACHINE, PETS_ALLOWED)` | Tiện nghi: hợp của 4 giá trị PP-ROOM-S06 và 4 giá trị bộ lọc search (Free WiFi trùng nhau) | A05, PP-SEARCH-S01 |
| - | `assigned_at` | `TIMESTAMPTZ` | Thời điểm gán | - |

## 4. Quan hệ

| # | Cha | Con | Bản số (cha : con) | Nét | Cột nối | Ý nghĩa |
|---|---|---|---|---|---|---|
| c1 | `provider_account` (stub) | `branch` | 1 : 0..N | Nét đứt (`RF`) | `provider_id` | Provider có nhiều branch |
| c2 | `provider_account` (stub) | `discount_package` | 1 : 0..N | Nét đứt (`RF`) | `provider_id` | Provider định nghĩa nhiều gói giảm giá |
| c3 | `discount_package` | `room_listing` | 0..1 : 0..N | Nét đứt (`RF`) | `package_id` → `discount_package_id` | Một gói gán cho nhiều phòng; phòng có tối đa một gói |
| c4 | `country` | `city` | 1 : 0..N | Nét liền (FK) | `country_code` | Quốc gia gồm nhiều city |
| c5 | `city` | `branch` | 1 : 0..N | Nét liền (FK) | `city_code` | City có nhiều branch |
| c6 | `branch` | `room_listing` | 1 : 0..N | Nét liền (FK) | `branch_id` | Branch có nhiều listing phòng |
| c7 | `branch` | `archived_room_listing` | 1 : 0..N | Nét liền (FK) | `branch_id` | Branch giữ các phòng đã archive |
| c8 | `room_listing` | `room_image` | 1 : 0..N | Nét liền (FK) | `room_id` | Phòng có nhiều ảnh, tối đa 10 (R16); 0 ảnh chỉ khi phòng chưa tải ảnh, và phòng đó chưa hiện cho khách |
| c9 | `room_listing` | `room_amenity` | 1 : 0..N | Nét liền (FK) | `room_id` | Phòng gán nhiều tiện nghi |
| c10 | `room_listing` | `room_directory` | 1 : 1 | Nét đứt (`RF`) | `room_id` | Mỗi phòng có đúng một dòng tra cứu global |
| c11 | `room_image` | Cloudflare R2 bucket: pp-room-images | 1 : 1..N | Nét đứt (`RF`) | `object_key` → object key | Mỗi ảnh ứng với object bản lớn và thumbnail trong R2 |

## 5. Stub và store ngoài database

Stub là bảng xám "ref only": chỉ một dòng khóa của bảng thuộc service khác, nằm **ngoài** boundary. Service này không đọc/ghi bảng đó, chỉ giữ ID (cột `RF`).

| Stub | Service sở hữu | Khóa | Cột `RF` trỏ tới |
|---|---|---|---|
| `provider_account` | Account Service | `provider_id` | `provider_id` ở `branch`, `provider_id` ở `discount_package` |

| Store | Nội dung | Requirement |
|---|---|---|
| Cloudflare R2 bucket: pp-room-images | Ảnh phòng: bản 1600 px và thumbnail 400 px WebP, đọc bằng URL công khai không hết hạn (CP P1) | PP-ROOM-S05 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-erd-v02.excalidraw|Catalogue Service ERD (Excalidraw)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State machines SM-01 → SM-18]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions|ERD Design Conventions]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline|D01 Requirement Baseline]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01 Bonus Feature]]
