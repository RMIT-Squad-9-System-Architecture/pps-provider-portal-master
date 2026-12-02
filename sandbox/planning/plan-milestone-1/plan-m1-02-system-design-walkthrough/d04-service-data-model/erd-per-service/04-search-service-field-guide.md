---
id: PLAN-M1-02
design: D04
tags: [planning, milestone-1, design-walkthrough, data-model, erd, field-guide, pps]
aliases: [D04 Field Guide Search Service, Giải thích trường Search Service]
status: Draft
created: 2026-11-24
---
# 📖 D04 - Field Guide 04 - Search Service

> [!abstract] Tóm tắt
> Giải thích **mục đích từng trường** của view [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/04-search-service-erd-v02.excalidraw|Search Service ERD]]. Search Service là **read model (CQRS)** nạp từ Kafka để trả kết quả tìm kiếm cho CP: document provider/branch/phòng, tồn kho theo đêm và rating snapshot. `ALL` tìm chuỗi con bằng `pg_trgm`; `ANY` 🎁 dùng **Elasticsearch** khớp chữ, `search_vector` là **đường lùi** khi Elasticsearch lỗi ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7. Tìm kiếm|D05 §7]]). Shard theo quốc gia của branch; `provider_shard_directory` giúp chỉ truy vấn shard liên quan (PP-SEARCH-U01). Khóa và kiểu dữ liệu sinh từ cùng nguồn với file Excalidraw (draft v0.2) nên khớp từng cột; phần "Mục đích" và "Requirement / ghi chú" là diễn giải của nhóm, **đề xuất, chờ team review**. Nhãn 🎁 = phục vụ bonus feature theo [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]] · View: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/04-search-service-erd-v02.excalidraw|Search Service ERD]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide|Catalogue Service fields]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-field-guide|PMS Integration Service fields]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Tổng quan bảng trong view]] |
| 2 | [[#2. Sơ đồ]] |
| 3 | [[#3. Giải thích từng bảng]] |
| 4 | [[#4. Quan hệ]] |
| 5 | [[#5. Stub và store ngoài database]] |

## 1. Tổng quan bảng trong view

Search DB: PostgreSQL full-text search. Read model (CQRS) fed by Kafka events; shards vn, th by country of the branch + global directory.

**Sửa 2026-11-25 (D05):** `search_vn`, `search_th`, `search_global` là **ba instance** PostgreSQL (PQ-44); thêm Elasticsearch 1 node (§5). Đề xuất thêm, vẽ vào ERD khi PQ-46 duyệt: `name_normalized` ở `provider_search_doc` và `room_search_doc` (index `gin_trgm_ops` cho `ALL` và cho term tiếng Thái của B1; giữ chữ Thái, D05 §7.1), `doc_version BIGINT` ở `room_search_doc` (đồng bộ Elasticsearch), bảng global `room_directory_replica` (`room_id` → `shard_id`, cùng mẫu với Booking) cho PP-API-05.

| # | Bảng | Vị trí | Vai trò | Requirement chính | State machine |
|---|---|---|---|---|---|
| 3.1 | [[#3.1. provider_search_doc\|`provider_search_doc`]] | shard: vn \| th | Document tìm kiếm của provider - bản **read model (CQRS)** nạp từ `pp.account.provider-changed`. | PP-SEARCH-S01, S02, M01 🎁, U01 | - |
| 3.2 | [[#3.2. rating_summary_snapshot\|`rating_summary_snapshot`]] | shard: vn \| th | Bản sao rating tổng của provider để trả trong kết quả tìm kiếm. | PP-SEARCH-S02, PP-RATING-S01 | - |
| 3.3 | [[#3.3. branch_search_doc\|`branch_search_doc`]] | shard: vn \| th | Document của branch: city và địa chỉ để lọc theo city và hiển thị kết quả. | PP-SEARCH-S01, U01 | - |
| 3.4 | [[#3.4. provider_shard_directory\|`provider_shard_directory`]] | global (not sharded) | Bảng tra **global**: provider có document ở những shard nào. | PP-SEARCH-U01 | - |
| 3.5 | [[#3.5. room_search_doc\|`room_search_doc`]] | shard: vn \| th | Document của listing phòng: mọi trường cần để lọc (loại phòng, tiện nghi, số khách, giá) và trả kết quả (ảnh, giảm giá Premium). | PP-SEARCH-S01, S03, M01 🎁, M02 | - |
| 3.6 | [[#3.6. room_night_availability\|`room_night_availability`]] | shard: vn \| th | Bản sao tồn kho theo từng đêm (từ `pp.booking.inventory-changed`) để Search trả **số phòng trống** cho khoảng ngày khách hỏi mà không phải gọi Booking. | PP-SEARCH-S03 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-07 Room night inventory\|SM-07]] |

Cột **Khóa**: `PK` khóa chính · `FK` khóa ngoại cùng database (nét liền) · `UK` unique · `SK` shard key · `RF` tham chiếu theo ID sang nơi khác (nét đứt, không có ràng buộc DB). Kiểu có `NULL` là cột cho phép rỗng; mọi cột khác `NOT NULL`. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-field-guide|Legend field guide]].

## 2. Sơ đồ

Sơ đồ chính thức (Excalidraw):

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/04-search-service-erd-v02.excalidraw]]

Bản đồ rút gọn để đọc nhanh quan hệ (nhãn cạnh = bản số phía cha : phía con; nét đứt = `RF`, không có ràng buộc DB):

```mermaid
flowchart TB
    subgraph OWN["Search Service"]
        n_pdoc["provider_search_doc"]
        n_rating["rating_summary_snapshot"]
        n_bdoc["branch_search_doc"]
        n_pdir["provider_shard_directory"]
        n_rdoc["room_search_doc"]
        n_avail["room_night_availability"]
    end
    subgraph EXT0["Account Service - ref only"]
        n_stub_pa["provider_account"]
    end
    subgraph EXT1["Catalogue Service - ref only"]
        n_stub_br["branch"]
        n_stub_rm["room_listing"]
    end
    n_stub_pa -.->|"1 : 0..N"| n_pdoc
    n_stub_br -.->|"1 : 0..1"| n_bdoc
    n_stub_rm -.->|"1 : 0..1"| n_rdoc
    n_pdoc -->|"1 : 1..N"| n_bdoc
    n_bdoc -->|"1 : 0..N"| n_rdoc
    n_pdoc -->|"1 : 0..1"| n_rating
    n_pdoc -.->|"1 : 1"| n_pdir
    n_rdoc -->|"1 : 0..N"| n_avail
    classDef tbl fill:#d6eaf8,stroke:#1F618D,color:#1a1a1a
    classDef stub fill:#eaecee,stroke:#5D6D7E,color:#1a1a1a,stroke-dasharray: 5 5
    classDef store fill:#fef9e7,stroke:#9A7D0A,color:#1a1a1a
    class n_pdoc,n_rating,n_bdoc,n_pdir,n_rdoc,n_avail tbl
    class n_stub_pa,n_stub_br,n_stub_rm stub
    style OWN fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style EXT0 fill:#f8f9f9,stroke:#5D6D7E,color:#1a1a1a
    style EXT1 fill:#f8f9f9,stroke:#5D6D7E,color:#1a1a1a
```

## 3. Giải thích từng bảng

### 3.1. provider_search_doc

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Document tìm kiếm của provider - bản **read model (CQRS)** nạp từ `pp.account.provider-changed`. Mỗi shard có một document cho provider có branch ở shard đó, nên search theo city chỉ đụng một shard. D05 §6.2 đề xuất upsert vào **mọi** shard để branch đến sau không kẹt FK; chỉ provider có branch ở shard mới ra kết quả. |
| Requirement | PP-SEARCH-S01, S02, M01 🎁, U01 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `provider_id` | `UUID` | Provider của document | `RF` tới Account |
| - | `display_name` | `VARCHAR(150)` | Tên hiển thị, chữ Latin hoặc Thái (PQ-51); tìm "tên chứa từ khóa, không phân biệt hoa thường" | PP-SEARCH-S01 |
| - | `provider_category` | `ENUM(RESORT, HOTEL, MOTEL_HOSTEL, HOMESTAY)` | Loại provider để lọc | PP-SEARCH-S01, A06 |
| - | `logo_object_key` | `VARCHAR(255) NULL` | Key logo R2 để trả icon | PP-SEARCH-S02 |
| - | `description` | `VARCHAR(2000) NULL` | Mô tả, chỉ để trả về. **Không** đưa vào FTS vì không thuộc trường tìm của PP-API-02 (đề xuất D05 §7.4, sửa so với ERD v0.2) | PP-SEARCH-S02 |
| - | `public_website` | `VARCHAR(255) NULL` | Website công khai trả trong chi tiết | PP-SEARCH-S02 |
| - | `public_phone_e164` | `VARCHAR(16) NULL` | Phone công khai trả trong chi tiết | PP-SEARCH-S02 |
| - | `search_vector` | `TSVECTOR` | Vector Full Text Search của PostgreSQL (tên, loại; trên `fts_text` nên chỉ phần Latin, chữ Thái khớp chuỗi con trên `name_normalized` - D05 §7.1), có GIN index. Đường chính của `ANY` là Elasticsearch; cột này phục vụ **B1** khi Elasticsearch lỗi và cho cùng điểm (D05 §7.4) | PP-SEARCH-M01 🎁 |
| - | `source_version` | `BIGINT` | Version của event nguồn; event đến trễ có version nhỏ hơn thì bỏ qua | Mẫu local replica |
| - | `updated_at` | `TIMESTAMPTZ` | Thời điểm cập nhật document | - |

### 3.2. rating_summary_snapshot

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Bản sao rating tổng của provider để trả trong kết quả tìm kiếm. PP không tự tính rating; số liệu do CP tính và Rating Service đẩy sang qua `pp.rating.summary-updated`. Từ 2026-12-01 dùng cho cả kết quả provider tìm phòng (CL-04); bình luận **không** lưu ở Search, provider xem qua Rating. Không đổi bảng |
| Requirement | PP-SEARCH-S02, PP-RATING-S01 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,FK | `provider_id` | `UUID` | Provider | PK + FK tới `provider_search_doc` |
| - | `overall_average` | `NUMERIC(2,1) NULL` | Điểm Overall trung bình 0.0 - 5.0; `NULL` khi chưa có review | PP-SEARCH-S02 |
| - | `review_count` | `INT` | Số review | PP-SEARCH-S02 |
| - | `as_of` | `TIMESTAMPTZ` | Thời điểm CP tính số liệu | - |
| - | `received_at` | `TIMESTAMPTZ` | Thời điểm Search nhận bản sao | - |

### 3.3. branch_search_doc

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Document của branch: city và địa chỉ để lọc theo city và hiển thị kết quả. |
| Requirement | PP-SEARCH-S01, U01 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `branch_id` | `UUID` | Branch của document | `RF` tới Catalogue |
| FK | `provider_id` | `UUID` | Provider sở hữu | FK tới `provider_search_doc` |
| - | `name` | `VARCHAR(150)` | Tên branch | - |
| - | `address` | `VARCHAR(255)` | Địa chỉ đã ghép sẵn để hiển thị | - |
| - | `city_code` | `VARCHAR(6)` | City để lọc | PP-SEARCH-S01 |
| SK | `country_code` | `CHAR(2)` | Shard key | `SK`, PP-SEARCH-U01 |
| - | `time_zone` | `VARCHAR(40)` | Múi giờ của branch, để tính ngày trống theo giờ địa phương | - |
| - | `source_version` | `BIGINT` | Version event nguồn | - |

### 3.4. provider_shard_directory

| Hạng mục | Nội dung |
|---|---|
| Vị trí | global (not sharded) |
| Mục đích | Bảng tra **global**: provider có document ở những shard nào. Dùng khi request mang `providerId` (chi tiết provider, phòng của provider): Search chỉ truy vấn các shard trong bảng này; Search Cache giữ bản sao `provider:{providerId}:shards`. Tìm **chỉ theo tên** provider (không city, không `providerId`) thì truy vấn song song cả 2 shard `vn`, `th` theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#R11 - Search không có city thì truy vấn shard nào (PP-SEARCH-U01)\|D03 R11]] (sửa 2026-11-24, PQ-25); với CP trường hợp này không xảy ra vì `cityCode` bắt buộc (D05 §4.2). Nạp qua outbox của shard (D05 §5.4). |
| Requirement | PP-SEARCH-U01 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `provider_id` | `UUID` | Provider | PK + `RF` |
| PK | `shard_id` | `VARCHAR(8)` | Một shard có branch của provider | PK ghép |
| - | `branch_count` | `INT` | Số branch của provider ở shard đó, **đặt theo giá trị shard tính được** (không cộng trừ); về 0 thì xóa dòng | D05 §6.2 |
| - | `updated_at` | `TIMESTAMPTZ` | Thời điểm cập nhật | - |

### 3.5. room_search_doc

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Document của listing phòng: mọi trường cần để lọc (loại phòng, tiện nghi, số khách, giá) và trả kết quả (ảnh, giảm giá Premium). Search chỉ trả phòng có ít nhất 1 ảnh; phòng chưa có ảnh không hiện cho khách (R16). |
| Requirement | PP-SEARCH-S01, S03, M01 🎁, M02 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `room_id` | `UUID` | Phòng | `RF` tới Catalogue |
| FK | `branch_id` | `UUID` | Branch chứa phòng | FK |
| - | `name` | `VARCHAR(120)` | Tên phòng, chữ Latin hoặc Thái (PQ-51) | PP-SEARCH-S03 |
| - | `room_type` | `ENUM(BUNK_BED, SINGLE_TWIN_BED, DOUBLE_BED)` | Loại phòng để lọc và đưa vào FTS ("Single Bed") | PP-SEARCH-M01 🎁 |
| - | `amenities` | `ENUM(FREE_WIFI, PRIVATE_BATHROOM, AIR_CONDITIONING, DISABLED_FACILITIES, KITCHEN, WASHING_MACHINE, PETS_ALLOWED)[]` | Mảng tiện nghi, không `NULL`, mặc định `{}`. Chế độ `ALL`: lọc theo **AND** bằng toán tử chứa mảng `@>`, tức listing phải có **đủ mọi** tiện nghi được chọn, và loại phòng cũng kiểm trên chính listing đó (contract 1.0.0, commit 7fe521c; phần 1 của PMS contract). Chế độ `ANY` vẫn ghép kiểu OR. Sửa 2026-12-01 (trước là OR bằng `&&`), Tran Dinh Hai sửa, Luong Chi Bach và Tran Nhat Minh đồng ý | PP-SEARCH-S01, M01 🎁 |
| - | `max_guests` | `SMALLINT` | Số khách tối đa mỗi phòng | - |
| - | `quantity` | `SMALLINT` | Tổng số phòng; số trống = `quantity - held - confirmed` | PP-SEARCH-S03 |
| - | `price_per_night` | `NUMERIC(10,2)` | Giá/đêm | PP-SEARCH-S03 |
| - | `premium_discount` | `JSONB NULL` | Gói giảm giá đang áp cho khách Premium (tên, phần trăm) để CP hiển thị; `NULL` = không có | PP-DISCOUNT-S01 |
| - | `cover_thumbnail_key` | `VARCHAR(255) NULL` | Key thumbnail ảnh bìa cho danh sách | PP-SEARCH-S03 |
| - | `image_object_keys` | `VARCHAR(255)[]` | Mảng key ảnh cho trang chi tiết | PP-SEARCH-S03 |
| - | `search_vector` | `TSVECTOR` | Vector FTS của tên (phần Latin), loại phòng, tiện nghi; đường lùi B1 (D05 §7.4) | PP-SEARCH-M01 🎁 |
| - | `source_version` | `BIGINT` | Version event nguồn | - |

### 3.6. room_night_availability

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Bản sao tồn kho theo từng đêm (từ `pp.booking.inventory-changed`) để Search trả **số phòng trống** cho khoảng ngày khách hỏi mà không phải gọi Booking. |
| Requirement | PP-SEARCH-S03 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-07 Room night inventory\|SM-07]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,FK | `room_id` | `UUID` | Phòng | PK + FK |
| PK | `stay_date` | `DATE` | Một đêm lưu trú | PK ghép |
| - | `held_quantity` | `SMALLINT` | Số phòng đang giữ chờ duyệt | SM-07 |
| - | `confirmed_quantity` | `SMALLINT` | Số phòng đã xác nhận | SM-07 |
| - | `source_version` | `BIGINT` | Version event nguồn | - |

## 4. Quan hệ

| # | Cha | Con | Bản số (cha : con) | Nét | Cột nối | Ý nghĩa |
|---|---|---|---|---|---|---|
| s1 | `provider_account` (stub) | `provider_search_doc` | 1 : 0..N | Nét đứt (`RF`) | `provider_id` | Một provider có document ở mỗi shard có branch của nó (đề xuất D05 §6.2: ở **mọi** shard) |
| s2 | `branch` (stub) | `branch_search_doc` | 1 : 0..1 | Nét đứt (`RF`) | `branch_id` | Mỗi branch tối đa một document |
| s3 | `room_listing` (stub) | `room_search_doc` | 1 : 0..1 | Nét đứt (`RF`) | `room_id` | Mỗi phòng active tối đa một document |
| s4 | `provider_search_doc` | `branch_search_doc` | 1 : 1..N (đề xuất D05: 1 : 0..N) | Nét liền (FK) | `provider_id` | Document provider gồm các document branch |
| s5 | `branch_search_doc` | `room_search_doc` | 1 : 0..N | Nét liền (FK) | `branch_id` | Branch gồm các document phòng |
| s6 | `provider_search_doc` | `rating_summary_snapshot` | 1 : 0..1 | Nét liền (FK) | `provider_id` | Provider có tối đa một rating snapshot |
| s7 | `provider_search_doc` | `provider_shard_directory` | 1 : 1 (đề xuất D05: 1 : 0..1 mỗi shard) | Nét đứt (`RF`) | `provider_id` | Document provider ứng với dòng directory global, chỉ khi có branch ở shard đó |
| s8 | `room_search_doc` | `room_night_availability` | 1 : 0..N | Nét liền (FK) | `room_id` | Phòng có tồn kho theo từng đêm |

## 5. Stub và store ngoài database

Stub là bảng xám "ref only": chỉ một dòng khóa của bảng thuộc service khác, nằm **ngoài** boundary. Service này không đọc/ghi bảng đó, chỉ giữ ID (cột `RF`).

| Stub | Service sở hữu | Khóa | Cột `RF` trỏ tới |
|---|---|---|---|
| `provider_account` | Account Service | `provider_id` | `provider_id` ở `provider_search_doc` |
| `branch` | Catalogue Service | `branch_id` | `branch_id` ở `branch_search_doc` |
| `room_listing` | Catalogue Service | `room_id` | `room_id` ở `room_search_doc` |

| Store | Nội dung | Requirement |
|---|---|---|
| Redis: Search Cache | Trang kết quả `search:{cityCode}:{ver}:{hash}` (TTL 60 s); dữ liệu đổi thì tăng `ver:{cityCode}` nên trang cũ không ai đọc (D05 §8.2); tập shard của provider, phòng → shard, response đã trả | BE-M08, PP-SEARCH-M02, U01, INT-U03 |
| Elasticsearch: `pp-rooms-vn`, `pp-rooms-th` 🎁 | Document theo phòng cho FTS `ANY`; dẫn xuất từ PostgreSQL, dựng lại được; chỉ Search Service dùng (D05 §7, chưa có trên ERD v0.2.1) | PP-SEARCH-M01 🎁 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/04-search-service-erd-v02.excalidraw|Search Service ERD (Excalidraw)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State machines SM-01 → SM-18]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions|ERD Design Conventions]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline|D01 Requirement Baseline]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01 Bonus Feature]]
