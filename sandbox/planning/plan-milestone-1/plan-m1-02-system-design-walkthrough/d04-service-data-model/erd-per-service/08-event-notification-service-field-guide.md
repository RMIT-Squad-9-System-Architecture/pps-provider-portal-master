---
id: PLAN-M1-02
design: D04
tags: [planning, milestone-1, design-walkthrough, data-model, erd, field-guide, pps]
aliases: [D04 Field Guide Event Notification Service, Giải thích trường Event Notification Service]
status: Draft
created: 2026-11-24
---
# 📖 D04 - Field Guide 08 - Event Notification Service

> [!abstract] Tóm tắt
> Giải thích **mục đích từng trường** của view [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/08-event-notification-service-erd-v02.excalidraw|Event Notification Service ERD]]. Event Notification Service 🎁 nhận favorite sự kiện từ CP, **lên lịch bền vững** (báo ngay hoặc ở mốc 2 tháng), hỏi Search top 2 provider của city rồi publish thông báo **đúng một lần** lên topic của CP. Một database, không shard. Khóa và kiểu dữ liệu sinh từ cùng nguồn với file Excalidraw (draft v0.2) nên khớp từng cột; phần "Mục đích" và "Requirement / ghi chú" là diễn giải của nhóm, **đề xuất, chờ team review**. Nhãn 🎁 = phục vụ bonus feature theo [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]] · View: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/08-event-notification-service-erd-v02.excalidraw|Event Notification Service ERD]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/07-rating-service-field-guide|Rating Service fields]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Tổng quan bảng trong view]] |
| 2 | [[#2. Sơ đồ]] |
| 3 | [[#3. Giải thích từng bảng]] |
| 4 | [[#4. Quan hệ]] |
| 5 | [[#5. Stub và store ngoài database]] |

## 1. Tổng quan bảng trong view

Event DB: PostgreSQL (not sharded). Durable schedule: notify now or at the 60-day mark, publish exactly once per favorite.

| # | Bảng | Vị trí | Vai trò | Requirement chính | State machine |
|---|---|---|---|---|---|
| 3.1 | [[#3.1. event_favorite_schedule\|`event_favorite_schedule`]] | single database | Lịch gửi thông báo **bền vững** cho mỗi favorite CP gửi sang: báo ngay nếu sự kiện đang diễn ra hoặc bắt đầu trong ≤ 60 ngày, còn lại báo ở mốc 60 ngày trước sự kiện. | PP-EVENT-U01 🎁, PP-EVENT-U02 🎁, PP-EVENT-S01 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-13 Event favorite schedule\|SM-13]] |
| 3.2 | [[#3.2. event_suggestion\|`event_suggestion`]] | single database | Thông báo đã sinh cho một favorite - **đúng một lần** mỗi favorite (`UK favorite_id`). | PP-EVENT-U01 🎁 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-13 Event favorite schedule\|SM-13]] T4 |
| 3.3 | [[#3.3. suggested_provider\|`suggested_provider`]] | single database | Hai provider rating cao nhất của city được gợi ý trong thông báo, với đủ trường PP-EVENT-S02 yêu cầu. | PP-EVENT-S02 ◐, PP-EVENT-U01 🎁 | - |

Cột **Khóa**: `PK` khóa chính · `FK` khóa ngoại cùng database (nét liền) · `UK` unique · `SK` shard key · `RF` tham chiếu theo ID sang nơi khác (nét đứt, không có ràng buộc DB). Kiểu có `NULL` là cột cho phép rỗng; mọi cột khác `NOT NULL`. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-field-guide|Legend field guide]].

## 2. Sơ đồ

Sơ đồ chính thức (Excalidraw):

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/08-event-notification-service-erd-v02.excalidraw]]

Bản đồ rút gọn để đọc nhanh quan hệ (nhãn cạnh = bản số phía cha : phía con; nét đứt = `RF`, không có ràng buộc DB):

```mermaid
flowchart TB
    subgraph OWN["Event Notification Service"]
        n_sched["event_favorite_schedule"]
        n_sugg["event_suggestion"]
        n_sprov["suggested_provider"]
    end
    subgraph EXT0["Customer Portal - ref only"]
        n_stub_fv["event_favorite"]
    end
    subgraph EXT1["Account Service - ref only"]
        n_stub_pa["provider_account"]
    end
    n_stub_fv -.->|"1 : 0..1"| n_sched
    n_sched -->|"1 : 0..1"| n_sugg
    n_sugg -->|"1 : 0..N"| n_sprov
    n_stub_pa -.->|"1 : 0..N"| n_sprov
    classDef tbl fill:#d6eaf8,stroke:#1F618D,color:#1a1a1a
    classDef stub fill:#eaecee,stroke:#5D6D7E,color:#1a1a1a,stroke-dasharray: 5 5
    classDef store fill:#fef9e7,stroke:#9A7D0A,color:#1a1a1a
    class n_sched,n_sugg,n_sprov tbl
    class n_stub_fv,n_stub_pa stub
    style OWN fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style EXT0 fill:#f8f9f9,stroke:#5D6D7E,color:#1a1a1a
    style EXT1 fill:#f8f9f9,stroke:#5D6D7E,color:#1a1a1a
```

## 3. Giải thích từng bảng

### 3.1. event_favorite_schedule

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Lịch gửi thông báo **bền vững** cho mỗi favorite CP gửi sang: báo ngay nếu sự kiện đang diễn ra hoặc bắt đầu trong ≤ 60 ngày, còn lại báo ở mốc 60 ngày trước sự kiện. Lưu DB nên service khởi động lại vẫn không mất lịch. |
| Requirement | PP-EVENT-U01 🎁, PP-EVENT-U02 🎁, PP-EVENT-S01 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-13 Event favorite schedule\|SM-13]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `favorite_id` | `UUID` | Favorite bên CP; là khóa chính nên nhận trùng message không tạo hai lịch | PK + `RF` |
| - | `city_code` | `VARCHAR(6)` | City của sự kiện → lấy top 2 provider | PP-EVENT-S02 |
| - | `start_date` | `DATE` | Ngày bắt đầu sự kiện | PP-EVENT-U02 🎁 |
| - | `end_date` | `DATE` | Ngày kết thúc; quá ngày này thì bỏ qua | SM-13 T3 |
| - | `event_snapshot` | `JSONB` | Thông tin sự kiện như CP gửi (tên, mô tả); PP không quản trị sự kiện | PP-EVENT-S01 |
| - | `search_link` | `VARCHAR(500)` | Link trang tìm phòng của CP theo city, copy nguyên từ request vào message | Contract `searchLink` |
| - | `favorited_at` | `TIMESTAMPTZ` | Thời điểm khách favorite → quyết định `notify_rule` | PP-EVENT-U02 🎁 |
| - | `notify_rule` | `ENUM(IMMEDIATE, TWO_MONTHS_BEFORE)` | Báo ngay hay báo ở mốc 2 tháng | PP-EVENT-U02 🎁 |
| - | `due_at` | `TIMESTAMPTZ` | Thời điểm job phải xử lý | SM-13 T1 |
| - | `status` | `ENUM(SCHEDULED, AWAITING_TOP_PROVIDERS, PUBLISHED, SKIPPED_EVENT_ENDED, DEAD_LETTERED)` | Đã lên lịch, chờ top provider, đã publish, bỏ qua vì sự kiện đã qua, chuyển DLT | SM-13 |
| UK | `correlation_id` | `UUID NULL` | ID của request `pp.search.top-providers` đang chờ | `UK` |
| - | `attempt_count` | `SMALLINT` | Số lần hỏi Search; quá 3 thì DLT | SM-13 T5, T6 |
| - | `published_at` | `TIMESTAMPTZ NULL` | Thời điểm đã publish thông báo | - |
| - | `version` | `INT` | Optimistic lock: hai instance job không xử lý trùng | - |

**Favorite bị rút hoặc đổi ngày (SM-13 T8 → T10).** CP gửi `action = REMOVED` khi khách bỏ favorite, và gửi lại `ADDED` cùng `favorite_id` khi đổi ngày sự kiện. Lịch chưa publish: `REMOVED` hủy lịch, `ADDED` với ngày mới thay dữ liệu sự kiện và tính lại `due_at`, giữ `favorited_at`. Lịch đã `PUBLISHED`: bỏ qua cả hai. Hủy bằng cách **xóa dòng** (Tran Nhat Minh 2026-11-30 (PQ-66)), nên không thêm giá trị enum và ERD không đổi; xem [[design-rationales/integration-design-rationales/05-event-favorite-withdrawal-reschedule-rationale|Rationale tích hợp 05]].

### 3.2. event_suggestion

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Thông báo đã sinh cho một favorite - **đúng một lần** mỗi favorite (`UK favorite_id`). Giữ payload đã gửi để đối chiếu hoặc gửi lại. |
| Requirement | PP-EVENT-U01 🎁 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-13 Event favorite schedule\|SM-13]] T4 |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `suggestion_id` | `UUID` | Khóa chính | - |
| FK,UK | `favorite_id` | `UUID` | Favorite được báo; `UK` → đúng một lần | Quan hệ 1 - 0..1 |
| UK | `message_id` | `UUID` | ID message `rs.event.notification`; CP dùng để bỏ message trùng | `UK` |
| - | `generated_at` | `TIMESTAMPTZ` | Thời điểm sinh | Contract `generatedAt` |
| - | `payload` | `JSONB` | Nguyên message đã publish | - |

### 3.3. suggested_provider

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Hai provider rating cao nhất của city được gợi ý trong thông báo, với đủ trường PP-EVENT-S02 yêu cầu. |
| Requirement | PP-EVENT-S02 ◐, PP-EVENT-U01 🎁 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,FK | `suggestion_id` | `UUID` | Thông báo chứa gợi ý | PK + FK |
| PK | `rank` | `SMALLINT` | Thứ hạng 1 hoặc 2 | PK ghép |
| RF | `provider_id` | `UUID` | Provider được gợi ý | `RF` tới Account |
| - | `provider_name` | `VARCHAR(150)` | Tên provider | PP-EVENT-S02 |
| - | `branch_name` | `VARCHAR(150)` | Tên branch/chỗ ở | PP-EVENT-S02 |
| - | `category` | `ENUM(RESORT, HOTEL, MOTEL_HOSTEL, HOMESTAY)` | Loại provider | PP-EVENT-S02 |
| - | `logo_object_key` | `VARCHAR(255) NULL` | Key logo; URL sinh khi tạo message | PP-EVENT-S02 (URL logo) |
| - | `price_per_night` | `NUMERIC(10,2)` | Giá/đêm | PP-EVENT-S02 |
| - | `overall_rating` | `NUMERIC(2,1) NULL` | Rating overall | PP-EVENT-S02 |
| - | `review_count` | `INT` | Số review, để giải thích thứ hạng | - |

## 4. Quan hệ

| # | Cha | Con | Bản số (cha : con) | Nét | Cột nối | Ý nghĩa |
|---|---|---|---|---|---|---|
| e1 | `event_favorite` (stub) | `event_favorite_schedule` | 1 : 0..1 | Nét đứt (`RF`) | `favorite_id` | Mỗi favorite CP có tối đa một lịch |
| e2 | `event_favorite_schedule` | `event_suggestion` | 1 : 0..1 | Nét liền (FK) | `favorite_id` | Mỗi lịch sinh tối đa một thông báo |
| e3 | `event_suggestion` | `suggested_provider` | 1 : 0..N | Nét liền (FK) | `suggestion_id` | Thông báo gồm các provider được gợi ý (tối đa 2) |
| e4 | `provider_account` (stub) | `suggested_provider` | 1 : 0..N | Nét đứt (`RF`) | `provider_id` | Provider được gợi ý ở nhiều thông báo |

## 5. Stub và store ngoài database

Stub là bảng xám "ref only": chỉ một dòng khóa của bảng thuộc service khác, nằm **ngoài** boundary. Service này không đọc/ghi bảng đó, chỉ giữ ID (cột `RF`).

| Stub | Service sở hữu | Khóa | Cột `RF` trỏ tới |
|---|---|---|---|
| `event_favorite` | Customer Portal | `favorite_id` | `favorite_id` ở `event_favorite_schedule` |
| `provider_account` | Account Service | `provider_id` | `provider_id` ở `suggested_provider` |

Không có store ngoài database.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/08-event-notification-service-erd-v02.excalidraw|Event Notification Service ERD (Excalidraw)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State machines SM-01 → SM-18]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions|ERD Design Conventions]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline|D01 Requirement Baseline]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01 Bonus Feature]]
