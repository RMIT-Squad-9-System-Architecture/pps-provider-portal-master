---
id: PLAN-M1-02
design: D04
tags: [planning, milestone-1, design-walkthrough, data-model, erd, field-guide, pps]
aliases: [D04 Field Guide PMS Integration Service, Giải thích trường PMS Integration Service]
status: Draft
created: 2026-11-24
---
# 📖 D04 - Field Guide 05 - PMS Integration Service

> [!abstract] Tóm tắt
> Giải thích **mục đích từng trường** của view [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-erd-v02.excalidraw|PMS Integration Service ERD]]. PMS Integration Service lo **gói PMS 200 USD/năm**, **publish phòng** của PP lên PMS dùng chung giữa hai squad, nhận booking do squad đối tác chuyển tới và rating của khách đối tác. Một database, không shard. Khóa và kiểu dữ liệu sinh từ cùng nguồn với file Excalidraw (draft v0.2) nên khớp từng cột; phần "Mục đích" và "Requirement / ghi chú" là diễn giải của nhóm, **đề xuất, chờ team review**.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]] · View: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-erd-v02.excalidraw|PMS Integration Service ERD]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/04-search-service-field-guide|Search Service fields]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-field-guide|Booking Service fields]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Tổng quan bảng trong view]] |
| 2 | [[#2. Sơ đồ]] |
| 3 | [[#3. Giải thích từng bảng]] |
| 4 | [[#4. Quan hệ]] |
| 5 | [[#5. Stub và store ngoài database]] |

## 1. Tổng quan bảng trong view

PMS Integration DB: PostgreSQL (not sharded). 200 USD yearly PMS plan, rooms shared to the PMS, bookings forwarded by the PMS.

| # | Bảng | Vị trí | Vai trò | Requirement chính | State machine |
|---|---|---|---|---|---|
| 3.1 | [[#3.1. pms_subscription\|`pms_subscription`]] | single database | Gói PMS **200 USD/năm** của provider. | PP-PMS-S01, PP-PMS-S02, A04 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-14 PMS subscription\|SM-14]] |
| 3.2 | [[#3.2. pms_subscription_payment\|`pms_subscription_payment`]] | single database | Giao dịch PayPal Orders để trả phí gói PMS (tạo order, provider duyệt, capture). | PP-PMS-S01 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-15 PMS subscription payment\|SM-15]] |
| 3.3 | [[#3.3. shared_room_publication\|`shared_room_publication`]] | single database | Trạng thái **publish phòng của PP lên PMS** (Forum D02: PP phải publish phòng). | PP-PMS-S02, BE-U09, Forum D02 §1b | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-16 Shared room publication\|SM-16]] |
| 3.4 | [[#3.4. pms_forwarded_booking\|`pms_forwarded_booking`]] | single database | Booking của khách **squad đối tác** cho phòng PP đã publish, do PMS chuyển tới. | PP-PMS-S02, BE-U09 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-17 PMS forwarded booking\|SM-17]] |
| 3.5 | [[#3.5. partner_rating_snapshot\|`partner_rating_snapshot`]] | single database | Bản sao tóm tắt rating mà khách squad đối tác viết cho provider có phòng chia sẻ, một dòng cho mỗi provider và squad đối tác (D18-2); lễ tân xem trên trang hồ sơ khi gói còn hạn. | PP-PMS-S02, D03 R15 | - |
| 3.6 | [[#3.6. provider_replica\|`provider_replica`]] | single database | Bản sao hồ sơ công khai của provider, để ghép dữ liệu đăng phòng. | PP-PMS-S02, BE-U03, D18-7 | - |
| 3.7 | [[#3.7. branch_replica\|`branch_replica`]] | single database | Bản sao thông tin branch và thành phố. | PP-PMS-S02, BE-U03, D18-7 | - |
| 3.8 | [[#3.8. listing_replica\|`listing_replica`]] | single database | Bản sao phòng **đã bật chia sẻ**, có gói hay chưa. | PP-PMS-S02, Forum D02 §1b, D18-7 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-16 Shared room publication\|SM-16]] |
| 3.9 | [[#3.9. pms_renewal_setting\|`pms_renewal_setting`]] | single database | Ý muốn tự gia hạn của provider; không tự trừ tiền. | PP-PMS-S01 | - |

Cột **Khóa**: `PK` khóa chính · `FK` khóa ngoại cùng database (nét liền) · `UK` unique · `SK` shard key · `RF` tham chiếu theo ID sang nơi khác (nét đứt, không có ràng buộc DB). Kiểu có `NULL` là cột cho phép rỗng; mọi cột khác `NOT NULL`. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-field-guide|Legend field guide]].

## 2. Sơ đồ

> [!warning] Hình chưa có `pms_renewal_setting`
> Bảng [[#3.9. pms_renewal_setting\|`pms_renewal_setting`]] (thêm 2026-12-30 theo code S5-54) chưa được vẽ trên hình Excalidraw; bản đồ rút gọn bên dưới đã có.

Sơ đồ chính thức (Excalidraw):

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-erd-v02.excalidraw]]

Bản đồ rút gọn để đọc nhanh quan hệ (nhãn cạnh = bản số phía cha : phía con; nét đứt = `RF`, không có ràng buộc DB):

```mermaid
flowchart TB
    subgraph OWN["PMS Integration Service"]
        n_sub["pms_subscription"]
        n_pay["pms_subscription_payment"]
        n_pub["shared_room_publication"]
        n_fwd["pms_forwarded_booking"]
        n_prs["partner_rating_snapshot"]
        n_prv["provider_replica"]
        n_brr["branch_replica"]
        n_lsr["listing_replica"]
        n_ren["pms_renewal_setting"]
    end
    subgraph EXT0["Account Service - ref only"]
        n_stub_pa["provider_account"]
    end
    subgraph EXT1["Catalogue Service - ref only"]
        n_stub_rm["room_listing"]
        n_stub_br["branch"]
    end
    subgraph EXT2["Booking Service - ref only"]
        n_stub_rs["reservation"]
    end
    n_stub_pa -.->|"1 : 0..N"| n_sub
    n_sub -->|"1 : 0..N"| n_pay
    n_sub -->|"1 : 0..N"| n_pub
    n_stub_rm -.->|"1 : 0..1"| n_pub
    n_pub -->|"1 : 0..N"| n_fwd
    n_stub_rs -.->|"1 : 0..1"| n_fwd
    n_stub_pa -.->|"1 : 0..N"| n_prs
    n_stub_pa -.->|"1 : 0..1"| n_prv
    n_stub_br -.->|"1 : 0..1"| n_brr
    n_stub_rm -.->|"1 : 0..1"| n_lsr
    n_stub_pa -.->|"1 : 0..1"| n_ren
    classDef tbl fill:#d6eaf8,stroke:#1F618D,color:#1a1a1a
    classDef stub fill:#eaecee,stroke:#5D6D7E,color:#1a1a1a,stroke-dasharray: 5 5
    classDef store fill:#fef9e7,stroke:#9A7D0A,color:#1a1a1a
    class n_sub,n_pay,n_pub,n_fwd,n_prs,n_prv,n_brr,n_lsr,n_ren tbl
    class n_stub_pa,n_stub_rm,n_stub_rs,n_stub_br stub
    style OWN fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style EXT0 fill:#f8f9f9,stroke:#5D6D7E,color:#1a1a1a
    style EXT1 fill:#f8f9f9,stroke:#5D6D7E,color:#1a1a1a
    style EXT2 fill:#f8f9f9,stroke:#5D6D7E,color:#1a1a1a
```

## 3. Giải thích từng bảng

### 3.1. pms_subscription

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Gói PMS **200 USD/năm** của provider. Còn hạn mới được thao tác liên nền tảng (publish phòng, nhận booking squad đối tác). Khác Premium của khách. Được mua trước gói nối tiếp trong 30 ngày cuối; mỗi provider có tối đa một gói nối tiếp chưa tới ngày hiệu lực (D18-3). Mỗi provider cũng có **tối đa một gói `PENDING_PAYMENT`**, giữ bằng unique index một phần trên `provider_id` khi `status = PENDING_PAYMENT` (SM-14 T1, T1b, D18-16); hình ERD không vẽ index này. |
| Requirement | PP-PMS-S01, PP-PMS-S02, A04 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-14 PMS subscription\|SM-14]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `subscription_id` | `UUID` | Khóa chính | - |
| RF | `provider_id` | `UUID` | Provider mua gói | `RF` tới Account |
| - | `status` | `ENUM(PENDING_PAYMENT, ACTIVE, EXPIRED, CANCELLED)` | Chờ thanh toán, còn hạn, hết hạn, đã hủy | SM-14 |
| - | `annual_fee` | `NUMERIC(10,2)` | Phí năm (200.00) | PP-PMS-S01 |
| - | `currency` | `CHAR(3)` | `USD` | PP-PMS-S01 |
| - | `valid_from` | `DATE NULL` | Ngày bắt đầu hiệu lực | PP-PMS-S01 (hiển thị thời hạn) |
| - | `valid_to` | `DATE NULL` | Ngày hết hạn | PP-PMS-S01 |
| - | `created_at` | `TIMESTAMPTZ` | Thời điểm tạo | - |
| - | `updated_at` | `TIMESTAMPTZ` | Thời điểm sửa | - |
| - | `version` | `INT` | Optimistic lock | - |

### 3.2. pms_subscription_payment

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Giao dịch PayPal Orders để trả phí gói PMS (tạo order, provider duyệt, capture). Một gói có nhiều nhất một order, vì `idempotency_key` là `subscription_id`; mua lại sau khi order bị đóng tạo gói mới. `CAPTURED` bắt buộc có `capture_id` và `captured_at` (`CHECK`); hình ERD không vẽ `CHECK` và index |
| Requirement | PP-PMS-S01 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-15 PMS subscription payment\|SM-15]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `payment_id` | `UUID` | Khóa chính | - |
| FK | `subscription_id` | `UUID` | Gói được thanh toán | FK |
| UK | `paypal_order_id` | `VARCHAR(64)` | ID order PayPal | `UK` |
| - | `capture_id` | `VARCHAR(64) NULL` | ID capture sau khi thu tiền | - |
| UK | `idempotency_key` | `VARCHAR(80)` | Khóa tạo order, bằng `subscription_id`, nên gọi lại không tạo order thứ hai. Khóa capture là `payment_id` (không lưu cột riêng) | `UK` |
| - | `amount` | `NUMERIC(10,2)` | Số tiền | - |
| - | `currency` | `CHAR(3)` | Tiền tệ | - |
| - | `status` | `ENUM(CREATED, APPROVED, CAPTURED, FAILED, CANCELLED)` | Trạng thái order. `APPROVED` nghĩa là đã gọi capture hoặc PayPal đang kiểm: tiền có thể đang đi, nên không cho mua lần hai | SM-15 |
| - | `failure_reason` | `VARCHAR(255) NULL` | Lý do lỗi | - |
| - | `created_at` | `TIMESTAMPTZ` | Thời điểm tạo | - |
| - | `captured_at` | `TIMESTAMPTZ NULL` | Thời điểm thu tiền | - |

### 3.3. shared_room_publication

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Trạng thái **publish phòng của PP lên PMS** (Forum D02: PP phải publish phòng). Mỗi phòng chia sẻ một dòng; giữ snapshot và version đã gửi để chỉ gửi bản mới hơn. |
| Requirement | PP-PMS-S02, BE-U09, Forum D02 §1b |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-16 Shared room publication\|SM-16]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `publication_id` | `UUID` | Khóa chính | - |
| RF,UK | `room_id` | `UUID` | Phòng được chia sẻ; `UK` → một phòng một publication | `RF` tới Catalogue |
| FK | `subscription_id` | `UUID` | Gói cho phép publish | FK, PP-PMS-S02 |
| UK | `pms_listing_id` | `VARCHAR(64) NULL` | ID PMS cấp cho phòng sau khi publish | `UK` |
| - | `status` | `ENUM(PENDING_PUBLISH, PUBLISHED, PENDING_WITHDRAW, WITHDRAWN, FAILED)` | Chờ publish, đã publish, chờ gỡ, đã gỡ, lỗi | SM-16 |
| - | `listing_snapshot` | `JSONB` | Dữ liệu phòng tĩnh đã gửi PMS (PQ-33: không kèm rating, CP trả lời PMS trực tiếp - chờ CP đồng ý) | - |
| - | `listing_version` | `BIGINT` | Số của bản đã gửi sang Shared PMS, tăng ở mỗi lần gửi, kể cả khi phòng không đổi (provider, branch hoặc gói đổi). Event nguồn cũ hơn được bỏ theo `source_version` của ba bản sao (§3.6 → §3.8) | SM-16 T3; contract §4 |
| - | `published_at` | `TIMESTAMPTZ NULL` | Thời điểm PMS xác nhận publish | - |
| - | `withdrawn_at` | `TIMESTAMPTZ NULL` | Thời điểm PMS xác nhận gỡ | - |

### 3.4. pms_forwarded_booking

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Booking của khách **squad đối tác** cho phòng PP đã publish, do PMS chuyển tới. PMS Integration kiểm gói còn hạn rồi chuyển sang Booking và báo lại PMS khi lễ tân quyết định. |
| Requirement | PP-PMS-S02, BE-U09 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-17 PMS forwarded booking\|SM-17]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `pms_booking_id` | `VARCHAR(64)` | ID booking do PMS cấp; khóa chính nên nhận trùng không tạo hai lần; **proposed, waiting for Squad 10** | - |
| FK | `publication_id` | `UUID NULL` | Phòng đã publish được đặt; `NULL` chỉ ở dòng khóa đã đóng không có booking (SM-17 T1c, T8) | FK; ràng buộc `CHECK` bên dưới |
| RF,UK | `booking_id` | `UUID NULL` | Reservation tạo ở Booking; `NULL` trước khi chuyển | `RF` tới Booking |
| - | `partner_squad_code` | `VARCHAR(10)` | Squad đối tác gửi booking; giá trị dạng `SQUAD-<n>` (`SQUAD-9`, `SQUAD-10`); **proposed, waiting for Squad 10** | - |
| - | `guest_snapshot` | `JSONB NULL` | Thông tin khách theo trường hai squad đã thống nhất | PMS contract (S1-16) |
| - | `check_in` | `DATE NULL` | Ngày nhận phòng | - |
| - | `check_out` | `DATE NULL` | Ngày trả phòng | - |
| - | `quantity` | `SMALLINT NULL` | Số phòng | - |
| - | `adults` | `SMALLINT NULL` | Số người lớn | - |
| - | `children` | `SMALLINT NULL` | Số trẻ em | - |
| - | `total_amount` | `NUMERIC(10,2) NULL` | Tổng tiền theo báo giá PP trả qua PMS; squad đối tác tự thu | PQ-43; hình ERD v0.2.1 |
| - | `currency` | `CHAR(3) NULL` | Tiền tệ (`USD`) | PQ-43 |
| - | `status` | `ENUM(RECEIVED, FORWARDED, CONFIRMED, CANCELLED, REJECTED)` | Đã nhận, đã chuyển, đã xác nhận, đã hủy, bị từ chối | SM-17 |
| - | `received_at` | `TIMESTAMPTZ` | Thời điểm nhận | - |
| - | `decided_at` | `TIMESTAMPTZ NULL` | Thời điểm lễ tân quyết định | - |

**Dòng khóa đã đóng (SM-17 T1c, T8; PQ-55, D18-14).** PP đóng một `pms_booking_id` mà không có booking trong hai trường hợp: lệnh hủy từ PMS tới trước khi có booking (T8), hoặc create tới khi đã qua `deadlineAt` mà chưa có dòng (T1c, D18-14). PP ghi một dòng `CANCELLED` chỉ có khóa, `partner_squad_code`, `status`, `received_at` và commit trước khi trả `BOOKING_NOT_FOUND`, để create đến muộn không tạo được booking. Khóa chính `pms_booking_id` bảo đảm mỗi khóa chỉ có một dòng, nên không thể vừa từ chối vừa tạo booking. Với dòng này, `CANCELLED` nghĩa là khóa đã đóng, không chỉ là có người hủy. Vì vậy 9 cột `publication_id`, `guest_snapshot`, `check_in`, `check_out`, `quantity`, `adults`, `children`, `total_amount`, `currency` cho `NULL`, kèm ràng buộc:

```sql
CHECK (
  (status = 'CANCELLED' AND booking_id IS NULL)
  OR (publication_id IS NOT NULL AND guest_snapshot IS NOT NULL
      AND check_in IS NOT NULL AND check_out IS NOT NULL
      AND quantity IS NOT NULL AND adults IS NOT NULL AND children IS NOT NULL
      AND total_amount IS NOT NULL AND currency IS NOT NULL)
)
```

Nghĩa là 9 cột bắt buộc có giá trị khi `status` khác `CANCELLED` hoặc `booking_id` khác `NULL`. Chọn cách này thay vì bảng riêng cho khóa đã hủy để create đến muộn chỉ tra một khóa chính (Luong Chi Bach chọn 2026-11-29, PR #100). Hình ERD không vẽ `CHECK`.

### 3.5. partner_rating_snapshot

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Bản sao tóm tắt rating mà khách squad đối tác viết cho provider có phòng chia sẻ; lễ tân xem trên trang hồ sơ khi gói còn hạn. Review là của cả provider, "Room" chỉ là một tiêu chí chấm điểm, nên tóm tắt theo provider (D18-2, Tran Dinh Hai 2026-11-28). Giữ bản có `as_of` mới nhất cho mỗi `provider_id` và `partner_squad_code` |
| Requirement | PP-PMS-S02, D03 R15 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `snapshot_id` | `UUID` | Khóa chính | - |
| RF | `provider_id` | `UUID` | Provider có phòng chia sẻ | `RF` tới Account; D18-2 (trước là `FK publication_id`) |
| - | `partner_squad_code` | `VARCHAR(10)` | Squad đối tác; giá trị dạng `SQUAD-<n>` (`SQUAD-9`, `SQUAD-10`); **proposed, waiting for Squad 10** | - |
| - | `overall_average` | `NUMERIC(2,1) NULL` | Overall trung bình bên đối tác | - |
| - | `review_count` | `INT` | Số review | - |
| - | `as_of` | `TIMESTAMPTZ` | Thời điểm đối tác tính | - |
| - | `received_at` | `TIMESTAMPTZ` | Thời điểm PP nhận | - |

### 3.6. provider_replica

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | PMS Integration cần tên, loại, logo, mô tả và liên hệ công khai của provider để đăng phòng. Lấy từ `pp.account.provider-changed`. Giữ **mọi** provider, vì hồ sơ phát trước khi provider bật chia sẻ. **Không lưu** thông tin nhận tiền (`payee`) có trong event (BE-M05) |
| Requirement | PP-PMS-S02, BE-U03, BE-M05, D18-7 |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `provider_id` | `UUID` | Provider | `RF` tới Account |
| - | `status` | `ENUM(ACTIVE, DISABLED, DELETED)` | `DISABLED` / `DELETED` thì gỡ phòng (SM-16 T4) | - |
| - | `display_name` | `VARCHAR(150) NULL` | Tên hiển thị; `NULL` khi `DELETED` | contract §4.1 |
| - | `provider_category` | `ENUM(RESORT, HOTEL, MOTEL_HOSTEL, HOMESTAY) NULL` | Loại provider | contract §4.1 |
| - | `description` | `VARCHAR(2000) NULL` | Mô tả công khai | contract §4.1 |
| - | `logo_object_key` | `VARCHAR(255) NULL` | Key logo; URL công khai ghép khi gửi | CP P1 |
| - | `public_website` | `VARCHAR(255) NULL` | Website công khai | contract §4.1 |
| - | `public_phone_e164` | `VARCHAR(16) NULL` | Điện thoại công khai | contract §4.1 |
| - | `source_version` | `BIGINT` | Version event nguồn; bỏ event cũ hơn | D05 |

### 3.7. branch_replica

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Tên, địa chỉ, thành phố và múi giờ của branch, lấy từ `pp.catalogue.branch-changed`. Giữ **mọi** branch. Múi giờ còn dùng để đọc `subscriptionValidTo`, `checkOut` theo giờ branch. Tên thành phố cần thêm vào event (đề nghị ở HO-M1-12 §8) |
| Requirement | PP-PMS-S02, BE-U03, D18-7 |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `branch_id` | `UUID` | Branch | `RF` tới Catalogue |
| RF | `provider_id` | `UUID` | Provider sở hữu | Không khai FK tới `provider_replica` vì hai topic có thể tới lệch thứ tự |
| - | `status` | `ENUM(ACTIVE, ARCHIVED)` | `ARCHIVED` thì gỡ phòng | SM-16 T4 |
| - | `name` | `VARCHAR(150)` | Tên branch | contract §4.1 |
| - | `address_line` | `VARCHAR(255)` | Địa chỉ | contract §4.1 |
| - | `city_code` | `VARCHAR(6)` | Mã city, dạng `VN-SGN` | PM12 |
| - | `city_name` | `VARCHAR(80)` | Tên city | PM12 |
| - | `country_code` | `CHAR(2)` | Quốc gia | PM12 |
| - | `time_zone` | `VARCHAR(40)` | Múi giờ IANA | PM12 |
| - | `source_version` | `BIGINT` | Version event nguồn; bỏ event cũ hơn | D05 |

### 3.8. listing_replica

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Phòng **đã bật chia sẻ**, có gói PMS hay chưa, lấy từ `pp.catalogue.listing-changed`. Khi gói kích hoạt, PMS Integration đã có sẵn dữ liệu để đăng (đóng PQ-64). Phòng chưa từng bật chia sẻ không lưu, vì lúc bật Catalogue phát lại bản đầy đủ. Bỏ chia sẻ thì giữ dòng với `shared_to_pms = false` để event cũ không bật lại |
| Requirement | PP-PMS-S02, BE-U09, Forum D02 §1b, D18-7 |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `room_id` | `UUID` | Phòng | `RF` tới Catalogue |
| RF | `provider_id` | `UUID` | Provider sở hữu | - |
| RF | `branch_id` | `UUID` | Branch của phòng | Không khai FK tới `branch_replica` (lệch thứ tự) |
| - | `shared_to_pms` | `BOOLEAN` | Còn bật chia sẻ hay không | PP-PMS-S02 |
| - | `listing_status` | `ENUM(ACTIVE, ARCHIVED)` | `ARCHIVED` thì gỡ phòng | SM-16 T4 |
| - | `name` | `VARCHAR(120)` | Tên phòng | contract §4.1 |
| - | `description` | `VARCHAR(2000) NULL` | Mô tả; `NULL` thì gửi chuỗi rỗng | contract §4.1 |
| - | `room_type` | `ENUM(BUNK_BED, SINGLE_TWIN_BED, DOUBLE_BED)` | Loại phòng | - |
| - | `amenities` | `JSONB` | Tiện nghi | - |
| - | `max_guests` | `SMALLINT` | Số khách tối đa mỗi phòng | contract §4.1 |
| - | `quantity` | `SMALLINT` | Tổng số phòng | PM6 |
| - | `price_per_night` | `NUMERIC(10,2)` | Giá gốc mỗi đêm | PM6 |
| - | `currency` | `CHAR(3)` | `USD` | - |
| - | `image_object_keys` | `JSONB` | Key ảnh theo thứ tự, ảnh đầu là ảnh bìa; URL ghép khi gửi. 0 → 10 phần tử; chỉ đăng phòng khi có từ 1 (SM-16 T1, R16) | contract §4.1 |
| - | `source_version` | `BIGINT` | Version event nguồn; bỏ event cũ hơn | D05 |

### 3.9. pms_renewal_setting

| Hạng mục | Nội dung |
|---|---|
| Vị trí | single database |
| Mục đích | Ý muốn tự gia hạn của provider. Chỉ lưu ý muốn: PayPal Orders không thu được tiền khi provider không duyệt. Tách khỏi `pms_subscription` vì provider đặt được công tắc cả khi chưa có gói, và một provider có nhiều gói theo thời gian |
| Requirement | PP-PMS-S01 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `provider_id` | `UUID` | Provider | `RF` tới Account |
| - | `auto_renew` | `BOOLEAN` | Muốn gia hạn hay không; chưa có dòng nghĩa là không | - |
| - | `updated_at` | `TIMESTAMPTZ` | Thời điểm đổi | - |

## 4. Quan hệ

| # | Cha | Con | Bản số (cha : con) | Nét | Cột nối | Ý nghĩa |
|---|---|---|---|---|---|---|
| m1 | `provider_account` (stub) | `pms_subscription` | 1 : 0..N | Nét đứt (`RF`) | `provider_id` | Provider có nhiều gói theo thời gian (gia hạn = gói mới); tối đa một gói nối tiếp chưa tới ngày hiệu lực (D18-3) |
| m2 | `pms_subscription` | `pms_subscription_payment` | 1 : 0..N | Nét liền (FK) | `subscription_id` | Mỗi gói có các lần thanh toán |
| m3 | `pms_subscription` | `shared_room_publication` | 1 : 0..N | Nét liền (FK) | `subscription_id` | Gói cho phép publish nhiều phòng |
| m4 | `room_listing` (stub) | `shared_room_publication` | 1 : 0..1 | Nét đứt (`RF`) | `room_id` | Mỗi phòng tối đa một publication |
| m5 | `shared_room_publication` | `pms_forwarded_booking` | 1 : 0..N | Nét liền (FK) | `publication_id` | Phòng đã publish nhận nhiều booking từ PMS; dòng khóa đã đóng (T1c, T8) để `publication_id` `NULL` |
| m6 | `reservation` (stub) | `pms_forwarded_booking` | 1 : 0..1 | Nét đứt (`RF`) | `booking_id` | Mỗi reservation ứng tối đa một booking PMS |
| m7 | `provider_account` (stub) | `partner_rating_snapshot` | 1 : 0..N | Nét đứt (`RF`) | `provider_id` | Provider có một bản tóm tắt rating cho mỗi squad đối tác (D18-2) |
| m8 | `provider_account` (stub) | `provider_replica` | 1 : 0..1 | Nét đứt (`RF`) | `provider_id` | Một bản sao hồ sơ cho mỗi provider (D18-7) |
| m9 | `branch` (stub) | `branch_replica` | 1 : 0..1 | Nét đứt (`RF`) | `branch_id` | Một bản sao cho mỗi branch (D18-7) |
| m10 | `room_listing` (stub) | `listing_replica` | 1 : 0..1 | Nét đứt (`RF`) | `room_id` | Bản sao phòng đã bật chia sẻ (D18-7) |
| m11 | `provider_account` (stub) | `pms_renewal_setting` | 1 : 0..1 | Nét đứt (`RF`) | `provider_id` | Một dòng ý muốn gia hạn cho mỗi provider |

## 5. Stub và store ngoài database

Stub là bảng xám "ref only": chỉ một dòng khóa của bảng thuộc service khác, nằm **ngoài** boundary. Service này không đọc/ghi bảng đó, chỉ giữ ID (cột `RF`).

| Stub | Service sở hữu | Khóa | Cột `RF` trỏ tới |
|---|---|---|---|
| `provider_account` | Account Service | `provider_id` | `provider_id` ở `pms_subscription`, `partner_rating_snapshot`, `provider_replica`, `pms_renewal_setting` (cùng một stub; đường m7 vòng ra mép trái hình) |
| `room_listing` | Catalogue Service | `room_id` | `room_id` ở `shared_room_publication`, `listing_replica` |
| `branch` | Catalogue Service | `branch_id` | `branch_id` ở `branch_replica` |
| `reservation` | Booking Service | `booking_id` | `booking_id` ở `pms_forwarded_booking` |

Không có store ngoài database.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-erd-v02.excalidraw|PMS Integration Service ERD (Excalidraw)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State machines SM-01 → SM-18]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions|ERD Design Conventions]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline|D01 Requirement Baseline]]
