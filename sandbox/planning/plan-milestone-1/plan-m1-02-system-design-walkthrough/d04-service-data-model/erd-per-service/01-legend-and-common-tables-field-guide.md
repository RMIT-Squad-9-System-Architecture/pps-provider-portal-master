---
id: PLAN-M1-02
design: D04
tags: [planning, milestone-1, design-walkthrough, data-model, erd, field-guide, pps]
aliases: [D04 Field Guide Legend, Giải thích legend và bảng chung]
status: Draft
created: 2026-11-24
---
# 📖 D04 - Field Guide 01 - Legend + Common Tables

> [!abstract] Tóm tắt
> Cách đọc mọi view ERD của Provider Portal (ký hiệu crow's foot, nét liền/đứt, cột khóa, kiểu dữ liệu, tag vị trí, mẫu thiết kế) và giải thích từng trường của hai bảng chung có trong database của **mọi** service: `outbox_message` (transactional outbox) và `processed_message` (idempotent consumer). Nên đọc trước 7 field guide còn lại.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]] · View: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-v02.excalidraw|Legend + Common Tables ERD]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/02-account-service-field-guide|Account Service fields]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Ký hiệu trên sơ đồ]] |
| 2 | [[#2. Cột khóa và kiểu dữ liệu]] |
| 3 | [[#3. Tag vị trí và mẫu thiết kế]] |
| 4 | [[#4. Bảng chung outbox và inbox]] |

## 1. Ký hiệu trên sơ đồ

Sơ đồ chính thức:

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-v02.excalidraw]]

| Ký hiệu | Nghĩa | Ví dụ đọc |
|---|---|---|
| Hai gạch dọc | Đúng một | `reservation` 1 - 1 `reservation_guest` |
| Vòng tròn + gạch | Không hoặc một | `reservation` 1 - 0..1 `escrow_transaction` |
| Gạch + chân chim | Một hoặc nhiều | `rating_stats_result` 1 - 1..N `rating_subcategory_stat` |
| Vòng tròn + chân chim | Không hoặc nhiều | `branch` 1 - 0..N `room_listing` |
| Nét liền | FK trong **cùng một database**, DB kiểm tra được | `room_listing.branch_id` → `branch` |
| Nét đứt | Tham chiếu theo ID, không có ràng buộc DB: service khác, schema khác của cùng service (global vs shard) hoặc object storage | `branch.provider_id` → stub `provider_account` |
| Bảng xám viền đứt (stub) | Bản "ref only" chỉ có khóa của bảng thuộc service khác; nằm ngoài boundary, mỗi service được tham chiếu một khung | Stub `order` của Customer Portal trong view Booking |

Ký hiệu đặt cạnh bảng nào thì nói **bao nhiêu dòng của bảng đó** liên quan tới một dòng ở đầu kia của đường nối.

## 2. Cột khóa và kiểu dữ liệu

| Mã | Nghĩa | Vì sao cần |
|---|---|---|
| `PK` | Khóa chính; nhiều dòng `PK` = khóa ghép | Định danh dòng; khóa ghép chặn trùng (ví dụ `room_amenity`) |
| `FK` | Khóa ngoại cùng database | DB bảo đảm toàn vẹn tham chiếu |
| `UK` | Unique index | Chặn trùng nghiệp vụ (email) và làm khóa idempotency (`order_id`, `correlation_id`) |
| `SK` | Shard key: cột quyết định dòng nằm ở shard nào | PP-REG-U03, BE-M07, PP-SEARCH-U01 |
| `RF` | Tham chiếu theo ID, luôn có đúng một nét đứt | Database-per-service (BE-U03) không cho FK vượt service |
| Ghép (`PK,FK`, `FK,UK`, `PK,RF`, `RF,UK`) | Mang cả hai nghĩa | Ví dụ `PK,FK` = quan hệ 1 - 1 dùng chung khóa |

| Kiểu | Quy ước |
|---|---|
| `ENUM(A, B, C)` | Liệt kê đủ giá trị cho phép, khớp enum của API contract |
| `X NULL` | Cột cho phép rỗng; không ghi `NULL` = `NOT NULL` |
| `JSONB` | Snapshot nhúng (value object) giữ giá trị tại một thời điểm; không join theo trường bên trong |
| `TIMESTAMPTZ` | Lưu theo UTC; hiển thị theo `time_zone` của city khi cần |
| `NUMERIC(10,2)` | Tiền, không dùng số thực để tránh sai số |
| `UUID` | ID sinh ở ứng dụng, biết trước khi ghi nên định tuyến shard và idempotency dễ |

## 3. Tag vị trí và mẫu thiết kế

| Tag (dòng thứ hai của bảng) | Nghĩa |
|---|---|
| `shard: vn \| th` | Mỗi shard quốc gia có một bản bảng này |
| `global (not sharded)` | Một schema không shard của cùng service (directory, bảng tra) |
| `reference data, copied to every shard` | Bảng nhỏ cố định copy vào mọi shard để FK vẫn là nét liền |
| `single database` | Service không shard |

| Dấu hiệu trên tên cột/bảng | Mẫu | Ví dụ |
|---|---|---|
| `deleted_at` | Soft delete | `branch`, `room_image`, `provider_account` |
| `archived_*` | Archive table | `archived_room_listing` (PP-ROOM-S04) |
| `*_object_key` | Chỉ lưu key object storage; URL công khai (base URL bucket + key, không hết hạn - CP P1) ghép khi đọc | `room_image.object_key` |
| `version` | Optimistic lock | Aggregate root |
| `*_replica`, `*_doc`, `source_version` | Bản sao nạp từ Kafka (CQRS); bỏ event có version cũ | `room_replica`, `room_search_doc` |
| `*_directory` | Bảng tra ID/email → shard | `account_directory`, `booking_directory` |

## 4. Bảng chung outbox và inbox

Hai bảng này có trong **mọi instance PostgreSQL** của mọi service (BE-U03): service có shard có 3 bản (`vn`, `th`, `global`), vẽ một lần ở view 01. Transaction không vượt instance, nên outbox / inbox luôn nằm cùng instance với dữ liệu nó đi kèm ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#6. Outbox và inbox|D05 §6]]).

```mermaid
flowchart LR
    A["Thay đổi nghiệp vụ<br/>ví dụ duyệt booking"] --> TX["Một transaction:<br/>ghi bảng nghiệp vụ<br/>+ outbox_message PENDING"]
    TX --> R["Relay đọc PENDING"] --> K["Kafka topic"]
    R -. "broker ack" .-> P["outbox_message PUBLISHED"]
    K --> C["Consumer service khác"] --> CHK{"message_id đã có<br/>trong processed_message?"}
    CHK -- "Có" --> SKIP["Bỏ qua"]
    CHK -- "Chưa" --> DO["Một transaction:<br/>xử lý + ghi processed_message"]
    style TX fill:#1F618D,stroke:#154360,color:#ffffff
    style DO fill:#1F618D,stroke:#154360,color:#ffffff
    style SKIP fill:#eaecee,stroke:#5D6D7E,color:#1a1a1a
    style P fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

### 4.1. outbox_message

| Hạng mục | Nội dung |
|---|---|
| Vị trí | in every service DB that publishes to Kafka (D05: mỗi instance một bảng; `global` dùng cho applier, email) |
| Mục đích | **Transactional outbox**: event cần gửi Kafka được ghi vào bảng này **cùng transaction** với thay đổi nghiệp vụ; relay đọc và gửi sau. Kafka sập thì event vẫn nằm trong DB, không mất. Mỗi outbox chỉ một relay chạy (advisory lock); đích có thể là Kafka, applier của `global` hoặc indexer Elasticsearch (D05 §6.1). |
| Requirement | BE-U02, D03 R13 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-18 Outbox message\|SM-18]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `message_id` | `UUID` | ID message, cũng là ID consumer dùng để bỏ trùng | - |
| - | `aggregate_type` | `VARCHAR(40)` | Loại đối tượng phát event (`reservation`, `room_listing`...) | - |
| - | `aggregate_id` | `UUID` | ID đối tượng | - |
| - | `topic` | `VARCHAR(120)` | Topic Kafka đích | D06 |
| - | `message_key` | `VARCHAR(80)` | Key Kafka; cùng key vào cùng partition → giữ thứ tự theo đối tượng | D06 |
| - | `payload` | `JSONB` | Nội dung message | Contract |
| - | `status` | `ENUM(PENDING, PUBLISHED, FAILED)` | Chờ gửi, đã gửi, lỗi không thể thử lại | SM-18 |
| - | `attempt_count` | `SMALLINT` | Số lần relay thử gửi | SM-18 T3 |
| - | `created_at` | `TIMESTAMPTZ` | Thời điểm ghi | - |
| - | `published_at` | `TIMESTAMPTZ NULL` | Thời điểm broker ack | - |

### 4.2. processed_message

| Hạng mục | Nội dung |
|---|---|
| Vị trí | in every service DB that consumes from Kafka (D05: mỗi shard một bảng, consumer group riêng mỗi shard) |
| Mục đích | **Idempotent consumer**: consumer ghi ID message đã xử lý cùng transaction với tác dụng của nó; message đến lần hai thấy ID đã có thì bỏ qua. Search: message trùng vẫn tăng phiên bản cache trước khi ack (D05 §6.2). Event đến trước bản ghi cha ghi vào `parked_event` - **Đề xuất D05, chưa có trên ERD v0.2.1** (PQ-46). |
| Requirement | BE-U02, INT-U03 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `message_id` | `UUID` | ID message đã xử lý | PK ghép |
| PK | `consumer_group` | `VARCHAR(80)` | Consumer group xử lý; hai group khác nhau cùng đọc một message là hợp lệ | PK ghép |
| - | `topic` | `VARCHAR(120)` | Topic nguồn | - |
| - | `processed_at` | `TIMESTAMPTZ` | Thời điểm xử lý | - |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-v02.excalidraw|Legend + Common Tables (Excalidraw)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions|ERD Design Conventions]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State machines SM-01 → SM-18]]
