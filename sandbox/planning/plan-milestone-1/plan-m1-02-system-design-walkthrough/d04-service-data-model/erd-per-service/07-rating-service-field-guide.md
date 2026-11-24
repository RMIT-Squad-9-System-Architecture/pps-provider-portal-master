---
id: PLAN-M1-02
design: D04
tags: [planning, milestone-1, design-walkthrough, data-model, erd, field-guide, pps]
aliases: [D04 Field Guide Rating Service, Giải thích trường Rating Service]
status: Draft
created: 2026-11-24
---
# 📖 D04 - Field Guide 07 - Rating Service

> [!abstract] Tóm tắt
> Giải thích **mục đích từng trường** của view [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/07-rating-service-erd-v02.excalidraw|Rating Service ERD]]. Rating Service **hỏi CP** số liệu rating qua Kafka request/response có `correlation_id` và gửi lại khi thất bại, rồi lưu **bản sao** thống kê (Overall, hạng mục con, lựa chọn soạn sẵn, review). PP không tự tính rating. Một database, không shard. Khóa và kiểu dữ liệu sinh từ cùng nguồn với file Excalidraw (draft v0.2) nên khớp từng cột; phần "Mục đích" và "Requirement / ghi chú" là diễn giải của nhóm, **đề xuất, chờ team review**.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]] · View: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/07-rating-service-erd-v02.excalidraw|Rating Service ERD]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-field-guide|Booking Service fields]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/08-event-notification-service-field-guide|Event Notification Service fields]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Tổng quan bảng trong view]] |
| 2 | [[#2. Sơ đồ]] |
| 3 | [[#3. Giải thích từng bảng]] |
| 4 | [[#4. Quan hệ]] |
| 5 | [[#5. Stub và store ngoài database]] |

## 1. Tổng quan bảng trong view

Rating DB: PostgreSQL (not sharded). Copies of statistics computed by Customer Portal; PP never recalculates them.

| # | Bảng | Vị trí | Vai trò | Requirement chính | State machine |
|---|---|---|---|---|---|
| 3.1 | [[#3.1. rating_request\|`rating_request`]] | single database | Mỗi lần PP **chủ động hỏi** CP số liệu rating (khi lễ tân mở trang rating). | PP-RATING-U01, U02, INT-U02, INT-U03 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-12 Rating request\|SM-12]] |
| 3.2 | [[#3.2. provider_rating_summary\|`provider_rating_summary`]] | single database | Rating tổng **mới nhất** của mỗi provider, giữ để đẩy sang Search (`pp.rating.summary-updated`) cho kết quả tìm kiếm và top 2 provider của sự kiện. | PP-RATING-S01, PP-SEARCH-S02, PP-EVENT-S02 | - |
| 3.3 | [[#3.3. rating_stats_result\|`rating_stats_result`]] | single database | Kết quả thống kê CP trả cho một request (Overall + số lượng). | PP-RATING-S01, M01 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-12 Rating request\|SM-12]] T2 |
| 3.4 | [[#3.4. review_snapshot\|`review_snapshot`]] | single database | Bản sao review (bình luận) CP gửi về để lễ tân đọc. | PP-RATING-S01 | - |
| 3.5 | [[#3.5. rating_subcategory_stat\|`rating_subcategory_stat`]] | single database | Thống kê theo từng hạng mục con (Service, Friendliness, Room) của một kết quả. | PP-RATING-M01 | - |
| 3.6 | [[#3.6. predefined_option_stat\|`predefined_option_stat`]] | single database | Số lượng và phần trăm khách chọn từng **lựa chọn feedback soạn sẵn**, theo hạng mục và nhóm sao. | PP-RATING-M01, CP-RATING-M02, M03 | - |

Cột **Khóa**: `PK` khóa chính · `FK` khóa ngoại cùng database (nét liền) · `UK` unique · `SK` shard key · `RF` tham chiếu theo ID sang nơi khác (nét đứt, không có ràng buộc DB). Kiểu có `NULL` là cột cho phép rỗng; mọi cột khác `NOT NULL`. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-field-guide|Legend field guide]].

## 2. Sơ đồ

Sơ đồ chính thức (Excalidraw):

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/07-rating-service-erd-v02.excalidraw]]

Bản đồ rút gọn để đọc nhanh quan hệ (nhãn cạnh = bản số phía cha : phía con; nét đứt = `RF`, không có ràng buộc DB):

```mermaid
flowchart TB
    subgraph OWN["Rating Service"]
        n_req["rating_request"]
        n_summary["provider_rating_summary"]
        n_result["rating_stats_result"]
        n_review["review_snapshot"]
        n_subcat["rating_subcategory_stat"]
        n_option["predefined_option_stat"]
    end
    subgraph EXT0["Account Service - ref only"]
        n_stub_pa["provider_account"]
    end
    subgraph EXT1["Customer Portal - ref only"]
        n_stub_rv["review"]
    end
    n_stub_pa -.->|"1 : 0..N"| n_req
    n_stub_pa -.->|"1 : 0..1"| n_summary
    n_req -->|"1 : 0..1"| n_result
    n_req -->|"1 : 0..N"| n_review
    n_result -->|"1 : 1..N"| n_subcat
    n_subcat -->|"1 : 0..N"| n_option
    n_stub_rv -.->|"1 : 0..1"| n_review
    classDef tbl fill:#d6eaf8,stroke:#1F618D,color:#1a1a1a
    classDef stub fill:#eaecee,stroke:#5D6D7E,color:#1a1a1a,stroke-dasharray: 5 5
    classDef store fill:#fef9e7,stroke:#9A7D0A,color:#1a1a1a
    class n_req,n_summary,n_result,n_review,n_subcat,n_option tbl
    class n_stub_pa,n_stub_rv stub
    style OWN fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style EXT0 fill:#f8f9f9,stroke:#5D6D7E,color:#1a1a1a
    style EXT1 fill:#f8f9f9,stroke:#5D6D7E,color:#1a1a1a
```

## 3. Giải thích từng bảng

### 3.1. rating_request

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Mỗi lần PP **chủ động hỏi** CP số liệu rating (khi lễ tân mở trang rating). Giữ `correlation_id` để ghép response trên kênh khác, và bộ đếm gửi lại khi không có trả lời. |
| Requirement | PP-RATING-U01, U02, INT-U02, INT-U03 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-12 Rating request\|SM-12]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `request_id` | `UUID` | Khóa chính | - |
| UK | `correlation_id` | `UUID` | ID gửi kèm Kafka request; response mang cùng ID → ghép đúng request | `UK`, INT-U02 |
| RF | `provider_id` | `UUID` | Provider cần số liệu | `RF` tới Account |
| - | `request_type` | `ENUM(STATISTICS, SUMMARIES, REVIEWS)` | Loại request: thống kê, bản tóm tắt, danh sách review (ba cặp topic `rs.rating.*`) | PP-RATING-S01, M01 |
| - | `status` | `ENUM(PENDING, RETRYING, ANSWERED, FAILED)` | Đang chờ, đang gửi lại, đã trả lời, thất bại | SM-12 |
| - | `retry_count` | `SMALLINT` | Số lần đã gửi lại | PP-RATING-U02 |
| - | `next_retry_at` | `TIMESTAMPTZ NULL` | Thời điểm gửi lại kế tiếp (2, 4, 8 s) | SM-12 T3 |
| - | `sent_at` | `TIMESTAMPTZ` | Thời điểm gửi lần đầu | - |
| - | `answered_at` | `TIMESTAMPTZ NULL` | Thời điểm nhận response | - |

### 3.2. provider_rating_summary

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Rating tổng **mới nhất** của mỗi provider, giữ để đẩy sang Search (`pp.rating.summary-updated`) cho kết quả tìm kiếm và top 2 provider của sự kiện. |
| Requirement | PP-RATING-S01, PP-SEARCH-S02, PP-EVENT-S02 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `provider_id` | `UUID` | Provider | PK + `RF` |
| - | `overall_average` | `NUMERIC(2,1) NULL` | Overall trung bình; `NULL` khi chưa có review | PP-RATING-S01 |
| - | `review_count` | `INT` | Số review | - |
| - | `as_of` | `TIMESTAMPTZ` | Thời điểm CP tính | - |
| - | `published_at` | `TIMESTAMPTZ NULL` | Thời điểm đã đẩy sang Search; `NULL` = chưa đẩy | - |

### 3.3. rating_stats_result

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Kết quả thống kê CP trả cho một request (Overall + số lượng). PP **không** tự tính lại. |
| Requirement | PP-RATING-S01, M01 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-12 Rating request\|SM-12]] T2 |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `result_id` | `UUID` | Khóa chính | - |
| FK,UK | `request_id` | `UUID` | Request được trả lời; `UK` → một request một kết quả, message trùng bị bỏ | Quan hệ 1 - 0..1 |
| - | `overall_average` | `NUMERIC(2,1) NULL` | Overall trung bình | PP-RATING-S01 |
| - | `review_count` | `INT` | Số rating | PP-RATING-M01 |
| - | `as_of` | `TIMESTAMPTZ` | Thời điểm CP tính | - |
| - | `received_at` | `TIMESTAMPTZ` | Thời điểm PP nhận | - |

### 3.4. review_snapshot

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Bản sao review (bình luận) CP gửi về để lễ tân đọc. |
| Requirement | PP-RATING-S01 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `review_id` | `UUID` | Review bên CP | PK + `RF` |
| FK | `request_id` | `UUID` | Request mang review về | FK |
| - | `overall_rating` | `SMALLINT` | Điểm Overall 1 - 5 khách nhập | CP-RATING-S02 |
| - | `comment` | `VARCHAR(2000) NULL` | Bình luận | PP-RATING-S01 |
| - | `reviewed_at` | `TIMESTAMPTZ` | Thời điểm khách viết | - |

### 3.5. rating_subcategory_stat

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Thống kê theo từng hạng mục con (Service, Friendliness, Room) của một kết quả. |
| Requirement | PP-RATING-M01 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,FK | `result_id` | `UUID` | Kết quả chứa thống kê | PK + FK |
| PK | `subcategory` | `ENUM(SERVICE, FRIENDLINESS, ROOM)` | Hạng mục con | PK ghép |
| - | `average` | `NUMERIC(2,1) NULL` | Điểm trung bình hạng mục | PP-RATING-M01 |
| - | `rating_count` | `INT` | Số rating của hạng mục | PP-RATING-M01 |

### 3.6. predefined_option_stat

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Số lượng và phần trăm khách chọn từng **lựa chọn feedback soạn sẵn**, theo hạng mục và nhóm sao. |
| Requirement | PP-RATING-M01, CP-RATING-M02, M03 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `option_stat_id` | `UUID` | Khóa chính | - |
| FK | `result_id` | `UUID` | Kết quả chứa thống kê | FK (cùng `subcategory` trỏ tới `rating_subcategory_stat`) |
| FK | `subcategory` | `ENUM(SERVICE, FRIENDLINESS, ROOM)` | Hạng mục của lựa chọn | FK ghép |
| - | `star_group` | `ENUM(STARS_1_2, STARS_3, STARS_4_5)` | Nhóm sao CP dùng để hiện lựa chọn: 1 - 2, 3, 4 - 5 sao | CP-RATING-M02 |
| - | `option_code` | `VARCHAR(50)` | Mã lựa chọn do CP định nghĩa | - |
| - | `option_label` | `VARCHAR(120)` | Nội dung lựa chọn, ví dụ "The food is delicious" | - |
| - | `selected_count` | `INT` | Số khách chọn | PP-RATING-M01 |
| - | `selected_percent` | `NUMERIC(5,2)` | Phần trăm khách chọn | PP-RATING-M01, CP-RATING-M03 |

## 4. Quan hệ

| # | Cha | Con | Bản số (cha : con) | Nét | Cột nối | Ý nghĩa |
|---|---|---|---|---|---|---|
| r1 | `provider_account` (stub) | `rating_request` | 1 : 0..N | Nét đứt (`RF`) | `provider_id` | Provider có nhiều lần hỏi rating |
| r2 | `provider_account` (stub) | `provider_rating_summary` | 1 : 0..1 | Nét đứt (`RF`) | `provider_id` | Provider có tối đa một rating tổng mới nhất |
| r3 | `rating_request` | `rating_stats_result` | 1 : 0..1 | Nét liền (FK) | `request_id` | Mỗi request có tối đa một kết quả thống kê |
| r4 | `rating_request` | `review_snapshot` | 1 : 0..N | Nét liền (FK) | `request_id` | Request review mang về nhiều review |
| r5 | `rating_stats_result` | `rating_subcategory_stat` | 1 : 1..N | Nét liền (FK) | `result_id` | Kết quả gồm thống kê của các hạng mục con |
| r6 | `rating_subcategory_stat` | `predefined_option_stat` | 1 : 0..N | Nét liền (FK) | `result_id`, `subcategory` | Hạng mục con gồm các lựa chọn soạn sẵn |
| r7 | `review` (stub) | `review_snapshot` | 1 : 0..1 | Nét đứt (`RF`) | `review_id` | Mỗi review CP có tối đa một bản sao |

## 5. Stub và store ngoài database

Stub là bảng xám "ref only": chỉ một dòng khóa của bảng thuộc service khác, nằm **ngoài** boundary. Service này không đọc/ghi bảng đó, chỉ giữ ID (cột `RF`).

| Stub | Service sở hữu | Khóa | Cột `RF` trỏ tới |
|---|---|---|---|
| `provider_account` | Account Service | `provider_id` | `provider_id` ở `provider_rating_summary`, `provider_id` ở `rating_request` |
| `review` | Customer Portal | `review_id` | `review_id` ở `review_snapshot` |

Không có store ngoài database.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/07-rating-service-erd-v02.excalidraw|Rating Service ERD (Excalidraw)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State machines SM-01 → SM-18]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions|ERD Design Conventions]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline|D01 Requirement Baseline]]
