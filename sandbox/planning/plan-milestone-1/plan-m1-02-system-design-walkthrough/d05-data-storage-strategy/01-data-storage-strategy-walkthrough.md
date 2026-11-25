---
id: PLAN-M1-02
design: D05
tags: [planning, milestone-1, design-walkthrough, data-storage, sharding, full-text-search, redis, pps]
aliases: [D05 Walkthrough, Data Storage Strategy Walkthrough, Chiến lược lưu trữ dữ liệu]
status: Draft
created: 2026-11-25
---
# 🗄️ D05 - Walkthrough Data Storage Strategy

> [!abstract] Tóm tắt
> Provider Portal lưu dữ liệu ở **15 PostgreSQL, 4 Redis, 1 Elasticsearch** 🎁 trên Máy 6 (không hot standby) cùng 2 bucket ảnh R2; mỗi service có shard dùng ba instance `vn`, `th`, `global` và xác định thứ tự ghi, cách đối soát khi ghi qua hai nơi. Tìm kiếm `ALL` chạy trên PostgreSQL, `ANY` dùng Elasticsearch và lùi về PostgreSQL khi lỗi; tên nhận chữ Latin và chữ Thái; cache search vô hiệu hóa theo phiên bản từng city. Bố trí đã chốt 2026-11-25; **giao thức ở §5 → §8 là đề xuất** (PQ-48).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/00-index|D05 Index]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/04-sharding-strategy-explained|Sharding Explained]] · [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|Rationale 06]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Đầu vào và trạng thái quyết định]] |
| 2 | [[#2. Kiểm kê kho dữ liệu]] |
| 3 | [[#3. Bố trí vật lý và dung lượng]] |
| 4 | [[#4. Shard key và định tuyến]] |
| 5 | [[#5. Ghi dữ liệu qua nhiều instance]] |
| 6 | [[#6. Outbox và inbox]] |
| 7 | [[#7. Tìm kiếm]] |
| 8 | [[#8. Redis và vô hiệu hóa cache]] |
| 9 | [[#9. Sẵn sàng và bền dữ liệu]] |
| 10 | [[#10. Độ phủ requirement và thay đổi truy vết]] |
| 11 | [[#11. Trade-off theo quality attributes]] |
| 12 | [[#12. Tác động tới các design sau]] |
| 13 | [[#13. Câu hỏi mở]] |

## 1. Đầu vào và trạng thái quyết định

| # | Quyết định | Ai chốt | Trạng thái |
|---|---|---|---|
| Q1 | Shard `vn`, `th` là hai instance PostgreSQL riêng cho Account, Catalogue, Search, Booking | Tran Dinh Hai (PS1 bản đầu, PQ-22) | ✅ 2026-11-25 |
| Q2 | Phần `global` của mỗi service có shard là **instance riêng** → 4 x 3 + 3 = **15 PostgreSQL** (sửa PS1) | Tran Nhat Minh đề xuất, Tran Dinh Hai xác nhận (trực tiếp) | ✅ 2026-11-25 (PQ-44) |
| Q3 | Giữ VN + TH; tên provider / branch / phòng nhập bằng **chữ Latin hoặc chữ Thái**, `q` tiếng Thái tách từ bằng **ICU4J trong Search Service** (sửa bản đầu chỉ cho chữ Latin); PostgreSQL là Search DB và phục vụ `ALL` | Tran Nhat Minh | ✅ 2026-11-25 (PQ-51); cách khớp §7 là đề xuất |
| Q4 | **Không hot standby**; volume + WAL, tự khởi động lại, backup ngoài Máy 6 (sửa PS2) | như Q2 | ✅ 2026-11-25 (PQ-44) |
| Q5 | Cache search vô hiệu hóa theo **phiên bản city** | Tran Nhat Minh | ✅ 2026-11-25; giao thức §8.2 là đề xuất |
| Q6 | Phạm vi D05: walkthrough + rationale + đồng bộ note; SDD, ERD v03 làm sau | Tran Nhat Minh | ✅ 2026-11-25 |
| Q7 | `ANY` dùng **Elasticsearch 1 node**, lỗi thì dùng FTS PostgreSQL (B1) | Tran Nhat Minh | ✅ 2026-11-25 |
| Q8 | Mọi DB, Redis, Elasticsearch ở **Máy 6** (phương án (d) của PLAN-M2-01 PQ-119) | như Q2 | ✅ 2026-11-25 (PQ-119) |
| PQ-43 | `room_directory_replica` ở Booking global | Tran Dinh Hai | ✅ dùng nguyên tên này |
| PQ-04 | BE-M07, BE-M08 còn bắt buộc ở Ultimo | Giả định, [[assignment-requirements/forum-qna/discussion-04/00-index\|Forum D04]] | ⏳ không chặn |

Rationale: [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|06]] (Q1 → Q8 và giao thức) và [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale|04]] (PS1, PS2 đã sửa). Bản D03 và D04 chỗ nào khác note này thì note này thắng; hình Excalidraw D03 và ERD v0.2 **chưa** vẽ lại.

Năm nguyên tắc: (1) PostgreSQL là dữ liệu gốc, Redis, Elasticsearch và bản sao đọc mất thì dựng lại được; (2) không giả định transaction chung giữa hai instance; (3) biết shard **trước** khi đọc shard, không dò tuần tự; (4) ghi rõ điều gì đã chốt, điều gì đề xuất; (5) chậm thì được, sai thì không.

## 2. Kiểm kê kho dữ liệu

Tên datasource, port là **đề xuất**, khai báo chính thức ở [[technical-documents/devops/00-index|DevOps registry]] trước GĐ3 (PQ-50). Không ghi giá trị credential ở đây.

### 2.1. PostgreSQL (15 instance)

| # | Service sở hữu | Instance (datasource) | Nội dung | Port trên Máy 6 |
|---|---|---|---|---|
| 1 | Account | `account_vn` | Bảng tài khoản, hồ sơ, token của shard `vn` | 5411 |
| 2 | Account | `account_th` | như trên, shard `th` | 5412 |
| 3 | Account | `account_global` | `account_directory`, `country_shard_map`, `shard_migration` | 5413 |
| 4 | Catalogue | `catalogue_vn` | `branch`, `room_listing`, ảnh, tiện nghi, archive, bản `country` / `city` | 5414 |
| 5 | Catalogue | `catalogue_th` | như trên, shard `th` | 5415 |
| 6 | Catalogue | `catalogue_global` | `room_directory`, `discount_package`, `branch_directory` (đề xuất) | 5416 |
| 7 | Search | `search_vn` | `*_search_doc`, tồn kho theo đêm, rating snapshot | 5417 |
| 8 | Search | `search_th` | như trên, shard `th` | 5418 |
| 9 | Search | `search_global` | `provider_shard_directory`, `room_directory_replica` (đề xuất) | 5419 |
| 10 | Booking | `booking_vn` | **Primary Resource** `reservation`, tồn kho, quote, escrow, bản sao đọc | 5420 |
| 11 | Booking | `booking_th` | như trên, shard `th` | 5421 |
| 12 | Booking | `booking_global` | `booking_directory`, `room_directory_replica` | 5422 |
| 13 | Rating | `rating` | Không shard | 5423 |
| 14 | Event Notification | `event_notification` | Không shard | 5424 |
| 15 | PMS Integration | `pms_integration` | Không shard | 5425 |

Mỗi instance có `outbox_message`, `processed_message` riêng (§6), một user ứng dụng chỉ có quyền trên DB đó và một user migration (Flyway). Service khác không có credential (BE-U03). Giao thức JDBC. Mọi instance dùng encoding `UTF8` (tên có chữ Thái, §7.1); `lc_ctype` khai báo ở D15 (PQ-50).

### 2.2. Redis, Elasticsearch, object storage, backup

| Kho | Service sở hữu | Nội dung | Giao thức · port | Credential |
|---|---|---|---|---|
| Redis **Token Revocation Store** | Account (Gateway chỉ đọc `revoked:*`) | `revoked:{jti}`, `login:fail:{providerId}` | RESP · 6381 | 2 user ACL: Account (ghi), Gateway (chỉ đọc) - D07 |
| Redis **Account Routing Cache** (Login Routing Cache của D04) | Account | `route:email:*`, `route:phone:*`, `route:provider:*`, `route:sso:*` | RESP · 6382 | 1 user |
| Redis **Search Cache** | Search | Trang kết quả, phiên bản city / provider, map provider và phòng → shard, response đã trả | RESP · 6383 | 1 user |
| Redis **Booking Routing Cache** | Booking | `booking:{id}:shard`, `room:{id}:shard` | RESP · 6384 | 1 user |
| **Elasticsearch** 1 node 🎁 | Search | Index `pp-rooms-vn`, `pp-rooms-th`; chỉ dữ liệu dẫn xuất | HTTPS · 9200 | 1 user chỉ quyền trên `pp-rooms-*` |
| R2 `pp-room-images`, `pp-provider-logos` | Catalogue, Account | Ảnh (public-read, D03 R9) | S3 API | Mỗi service một access key |
| **Nơi backup** (private, ngoài Máy 6) | Vận hành | `pg_dump`, bản sao volume; **không** dùng 2 bucket ảnh vì chúng public-read | S3 API hoặc SSH (PQ-50) | Key riêng, chỉ ghi |

Tổng: 15 PostgreSQL + 4 Redis + 1 Elasticsearch + 2 bucket ảnh + 1 nơi backup.

## 3. Bố trí vật lý và dung lượng

```mermaid
flowchart LR
    subgraph BE["Máy 1 và Máy 2 - 7 service"]
        S1["Account x 2"]
        S2["Catalogue"]
        S3["Search x 2"]
        S4["Booking x 2"]
        S5["Rating, Event Notification,<br/>PMS Integration"]
    end
    subgraph M6["Máy 6 - e2-standard-2, 8 GB"]
        A["account_vn · account_th<br/>account_global"]
        C["catalogue_vn · catalogue_th<br/>catalogue_global"]
        Q["search_vn · search_th<br/>search_global"]
        B["booking_vn · booking_th<br/>booking_global"]
        N["rating · event_notification<br/>pms_integration"]
        R["4 Redis"]
        E["Elasticsearch 1 node"]
    end
    BK["Nơi backup private<br/>ngoài Máy 6"]
    S1 --> A
    S2 --> C
    S3 --> Q
    S3 --> E
    S4 --> B
    S5 --> N
    BE -. "RESP" .-> R
    M6 -. "pg_dump, bản sao volume" .-> BK
    style BE fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style M6 fill:#ffffff,stroke:#935116,color:#1a1a1a
    style S1 fill:#1F618D,stroke:#154360,color:#ffffff
    style S2 fill:#1F618D,stroke:#154360,color:#ffffff
    style S3 fill:#1F618D,stroke:#154360,color:#ffffff
    style S4 fill:#1F618D,stroke:#154360,color:#ffffff
    style S5 fill:#1F618D,stroke:#154360,color:#ffffff
    style A fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style C fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style Q fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style B fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style N fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style R fill:#fadbd8,stroke:#c0392b,color:#1a1a1a
    style E fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style BK fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

Sơ đồ này chỉ để lập kế hoạch; sơ đồ deploy chính thức vẽ ở D15 bằng Excalidraw.

| Thành phần trên Máy 6 | Tính | Ước tính |
|---|---|---|
| PostgreSQL | 15 x 0.3 GB | 4.5 GB |
| Redis | 4 x 0.1 GB | 0.4 GB |
| Elasticsearch | heap 512 MB trong container 1 GB | 1.0 GB |
| OS + Docker | - | 0.7 GB |
| **Tổng** | | **~6.6 / 8 GB** |

Mọi con số là ước tính theo giả định của [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity|PLAN-M2-01 Capacity]], **phải đo ở GĐ2**. Mỗi container có giới hạn RAM và CPU; PostgreSQL `shared_buffers` 64 MB. Nếu đo vượt 7 GB: hạ `shared_buffers`, hạ pool, rồi mới tính tới đổi loại máy. Gộp instance là hạ mức, phải hỏi người dùng (AGENTS §3b.3).

**Connection pool (đề xuất).** Mỗi service instance giữ một HikariCP **riêng cho từng datasource** để shard này treo không ăn hết kết nối của shard kia: shard 5 kết nối, `global` 3. Account, Search, Booking có 2 instance nên mỗi shard nhận tối đa 10 kết nối; `max_connections = 30` để còn chỗ cho relay, Flyway và `pg_dump`.

## 4. Shard key và định tuyến

### 4.1. Shard key

| Service | Shard key | Quy tắc | Đổi được không |
|---|---|---|---|
| Account | `country_of_residence` | Tra `country_shard_map` (`VN` → `vn`, `TH` → `th`, nước khác theo bảng - [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/04-sharding-strategy-explained#7. Hai loại shard key - điểm hay nhầm nhất\|Sharding Explained §7]]) | Có → SM-04 (§5.2) |
| Catalogue, Search, Booking | `country_code` của branch | Trực tiếp `VN` → `vn`, `TH` → `th` | Không |
| Rating, Event Notification, PMS Integration | Không shard | Không phải Primary Resource, dữ liệu nhỏ | - |

### 4.2. Request tới đúng shard bằng gì

| Request mang | Service | Nguồn xác định shard | Cache miss | Không tìm thấy |
|---|---|---|---|---|
| Email / phone (login) | Account | `route:email:*`, `route:phone:*` | `account_directory` | Sai thông tin đăng nhập (cùng thông báo với sai mật khẩu) |
| Google `sub` (login SSO) | Account | `route:sso:*` | `account_directory.sso_subject` (đề xuất) | Chuyển sang đăng ký SSO |
| `providerId` trong access / refresh / activation token | Account | `route:provider:*` | `account_directory` theo PK | 401 |
| `cityCode` | Search, Catalogue | 2 ký tự đầu | Không cần tra | 400 `UNKNOWN_CITY` |
| `providerId` | Search | `provider:{id}:shards` | `provider_shard_directory` | 404 |
| `providerId` + lễ tân xem danh sách booking; PP-API-10 (`customerId`, `providerId`) | Booking | Cả 2 shard song song (PQ-24) | - | Danh sách rỗng |
| `roomId` (quote, tạo booking) | Booking | `room:{id}:shard` | `room_directory_replica` | Quote: `ROOM_NOT_FOUND` 404 theo contract. Tạo booking: `BOOKING_UNAVAILABLE` `retryable` (đã có quote nên phòng từng tồn tại) |
| `bookingId` | Booking | `booking:{id}:shard` | `booking_directory` | 404 |
| `roomId` | Catalogue | `room_directory` (PK, không cache) | - | 404 |
| `roomId` (PP-API-05) | Search | `room:{id}:shard` trong Search Cache | `room_directory_replica` của Search (**đề xuất**) | 404 |
| `branchId` | Catalogue | `branch_directory` (**đề xuất**; hiện chưa có đường tra) | - | 404 |

Hai truy vấn fan-out ở Booking là có chủ đích: tiêu chí không giới hạn quốc gia nên cả 2 shard đều liên quan, fan-out bị chặn ở số nước (2). **Một shard lỗi thì trả lỗi `retryable`, không trả kết quả thiếu.** Với CP, dòng "chỉ từ khóa, không city" của D03 R11 không xảy ra vì `cityCode` bắt buộc ở PP-API-02.

**Cache trỏ sai (PQ-26).** Shard trả "không có dòng", hoặc dòng có `migrating_to`, thì đọc lại directory **đúng một lần** rồi mới báo lỗi. Không thử shard còn lại.

## 5. Ghi dữ liệu qua nhiều instance

Mọi giao thức trong mục này là **đề xuất** (PQ-48). Ký hiệu: **TX-S** = transaction ở shard, **TX-G** = transaction ở global. Ba sequence Mermaid trong note (§5.1, §5.3, §7.3) là bản nháp để đọc; sequence chính thức vẽ Excalidraw ở D14 (AGENTS §3a).

### 5.1. Định danh và `account_directory`

`account_directory` thêm (đề xuất, chưa có trên ERD v0.2): `status` thêm giá trị `PENDING`, `lease_until TIMESTAMPTZ NULL`, `sso_subject VARCHAR(255) NULL UNIQUE`. Login chỉ định tuyến dòng `ACTIVE` hoặc `MIGRATING`.

```mermaid
sequenceDiagram
    autonumber
    participant FE as Provider FE
    participant ACC as Account Service
    participant G as account_global
    participant SH as account_vn / account_th
    FE->>ACC: POST /auth/register
    ACC->>G: TX-G: INSERT account_directory PENDING, lease_until = now + 60 s
    Note over ACC,G: UK email, phone, sso_subject. Trùng thì 409
    ACC->>SH: TX-S: provider_account, provider_profile, (sso_identity), outbox
    ACC->>G: TX-G: PENDING sang ACTIVE + outbox gửi email kích hoạt
    ACC-->>FE: 201
```

| Điểm lỗi | Xử lý |
|---|---|
| Lỗi **chắc chắn** trước commit của TX-S (rollback rõ ràng) | Xóa dòng directory ngay (bù trừ). Không xóa được thì job lease làm |
| Mất kết nối đúng lúc commit, **không rõ** đã commit chưa | **Không xóa**; để job lease kiểm shard |
| Service chết giữa TX-S và finalize | Job lease tra shard theo `provider_id`: **có account → `ACTIVE` cùng TX-G với outbox email**; không có → xóa có điều kiện (`status = PENDING AND lease_until < now`); **shard không tới được → không làm gì**, chờ lượt sau |
| Finalize sửa 0 dòng | Đọc lại directory: dòng cùng `provider_id` còn đó → job đã finalize, coi là thành công; mất dòng → mới bù trừ ở shard |
| Job chạy khi TX-S còn dở | Không xảy ra: `transaction_timeout` 5 s < lease 60 s |
| Account ở shard không có dòng directory | Đã kích hoạt và cũ hơn 10 phút → **dựng lại** dòng directory từ shard (trùng email / phone thì cảnh báo, xử lý tay). Còn `PENDING_ACTIVATION`: dưới 24 h thì chưa làm gì, quá 24 h thì xóa. Chế độ khôi phục: dựng lại tất cả, không xóa |
| Directory trỏ shard khác shard đang có bản ghi | Chỉ xét khi directory `ACTIVE`, **không có `shard_migration` chưa xong** và giữ được advisory lock của `provider_id` (cùng lock với SM-04). Shard kia **có** account và không mang `migrating_to` → bản ở đây là bản sót, xóa. Shard kia có account nhưng **còn `migrating_to`** → không xóa, cảnh báo xử lý tay. Shard kia **không có** → sửa directory về shard này. Shard kia không tới được → không làm gì |
| `account_global` vừa khôi phục từ backup | Chạy reconciler ở chế độ **chỉ dựng lại** tới khi sạch, rồi mới bật job xóa. Shard là gốc, directory dựng lại được từ shard |

- **Email kích hoạt** chỉ gửi sau finalize, từ outbox của `account_global`. Worker sinh token lúc gửi, ghi **hash** vào `activation_token` của shard rồi mới gửi; gửi lại thì sinh token mới (SM-01 T4). Không lưu token gốc ở đâu.
- **Token mang `providerId`** (activation, refresh): phần định tuyến, không phải bí mật; hash vẫn ở shard. Không có bước này thì `POST /auth/refresh` không biết shard nào để tra.
- **Sửa định danh đăng nhập** (PP-PROFILE-S01): directory là nguồn. TX-G đổi giá trị (UK chặn trùng) + outbox → applier cập nhật bản ở shard; `DEL` route cũ. Đề xuất chưa cho sửa **email** đăng nhập; phone sửa theo luồng này. Login so lại định danh người dùng nhập với bản ở shard; lệch (route cũ chưa xóa kịp) thì đọc lại directory một lần, nên phone cũ không đăng nhập được sau khi applier chạy (vài giây). `public_phone_e164` chỉ nằm ở shard.

### 5.2. Chuyển shard tài khoản (SM-04, PP-PROFILE-U02)

Thêm cột `provider_account.migrating_to VARCHAR(8) NULL` (đề xuất). Không dùng `status` để đóng băng vì sẽ mất giá trị `LOCKED`. Cột này khác `account_directory.status = MIGRATING`. `shard_migration` thêm `new_country CHAR(2)` (đề xuất): nhiều nước chung một shard nên chỉ `target_shard` thì job chạy tiếp sau crash không biết nước mới. Mỗi lần chuyển có một `migration_id`. Worker giữ advisory lock theo `provider_id` ở `account_global` và lease trên đúng dòng migration. Mọi TX-S ở bước 2, 3, 7 và rollback bật `transaction_timeout` 5 s ngay tại shard trước thao tác. Sau `BEGIN`, worker gia hạn lease 60 s bằng TX-G có điều kiện đúng `migration_id`, `lease_owner`, trạng thái đúng bước và lease chưa hết hạn. Không gia hạn được thì rollback TX-S. Worker mới chỉ nhận lease hết hạn khi đã giữ advisory lock. Các chuyển trạng thái TX-G cũng kiểm `migration_id`, chủ lease và trạng thái hiện tại. Tham số này có từ [PostgreSQL 17](https://www.postgresql.org/docs/17/release-17.html).

| Bước | Ở đâu | Việc | Crash sau bước này |
|---|---|---|---|
| 1 | TX-G | Chỉ bắt đầu khi **không có `shard_migration` chưa xong** của `provider_id` (partial unique index trên `provider_id` với `status` khác `COMPLETED`, `ROLLED_BACK`) và `account_directory` `ACTIVE` → `MIGRATING` `WHERE shard_id = nguồn` (**0 dòng hoặc trùng index thì từ chối `retryable`**); ghi `shard_migration = STARTED` kèm `new_country`, `lease_owner` và `lease_until` | Job chạy tiếp |
| 2 | TX-S nguồn | **Đóng băng:** `UPDATE provider_account SET migrating_to = 'th'` (**0 dòng thì dừng và rollback**) và commit. **Mọi ghi** vào shard của tài khoản (auth, hồ sơ, logo, worker token kích hoạt, applier phone) khóa dòng này trước và từ chối `retryable` nếu `migrating_to` có giá trị: TX sẽ sửa `provider_account` lấy `FOR NO KEY UPDATE` ngay từ đầu, TX khác lấy `FOR SHARE` (tránh deadlock khi nâng khóa) | Job chạy tiếp |
| 3 | TX-S đích | Đọc nguồn phải thấy dòng có `migrating_to = đích`, **không thấy thì dừng, không `DELETE`**. Trong **cùng một TX**: `DELETE` mọi dòng của `provider_id` ở đích rồi `INSERT` bản copy (chạy lại được, không nhân đôi). **Không** mang cờ `migrating_to`; ghi `country_of_residence = new_country`, `shard_id = đích`; `login_attempt` sinh `attempt_id` mới (PK `BIGINT` có thể trùng ở đích) | Job chạy tiếp |
| 4 | TX-G | `shard_migration`: `COPIED` `WHERE status = STARTED` và đúng `lease_owner` (**0 dòng thì dừng**: đã rollback) | như trên |
| 5 | TX-G | **Bật công tắc** trong một transaction: `UPDATE shard_migration SET status = DIRECTORY_SWITCHED WHERE status = COPIED` và đúng `lease_owner` (**0 dòng thì dừng**: đã rollback), `account_directory.shard_id = th`, `status = ACTIVE`, outbox `pp.account.provider-changed` | Login đã tới đích |
| 6 | Redis | `DEL` mọi `route:*` của tài khoản (email, phone, provider, sso) | Cache cũ tự sửa bằng luật đọc lại directory (§4.2) |
| 7 | TX-S nguồn | **Kiểm directory đang trỏ shard đích và shard đích có account** (không thì dừng và cảnh báo), rồi xóa bản nguồn → `SOURCE_PURGED` → `COMPLETED` | Job xóa lại từ `DIRECTORY_SWITCHED` / `FAILED`; `SOURCE_PURGED` thì chỉ đổi sang `COMPLETED` |

Rollback (SM-04 T5, chỉ trước bước 5): TX-G đổi `STARTED` / `COPIED` → `ROLLING_BACK` có điều kiện. Trạng thái này giữ chỗ trong partial unique index và ngăn worker bật công tắc. Job chỉ chạy tiếp trên đúng `migration_id` còn `ROLLING_BACK`, directory còn `MIGRATING` và trỏ nguồn của lần chuyển đó. Xóa bản dở ở đích trước, sau đó gỡ `migrating_to` ở nguồn. Cả hai TX-S có thể chạy lại khi xác nhận được điều kiện và không ở chế độ khôi phục. Khi cả hai đã commit, một TX-G kiểm lại directory và lease rồi đổi directory về `ACTIVE` ở nguồn đồng thời đánh dấu `ROLLED_BACK`. Nếu một điều kiện sai hoặc shard không tới được, giữ `ROLLING_BACK`, cảnh báo và thử lại sau khi xử lý. Job cũ gặp `ROLLED_BACK` thì dừng. Trong lúc đóng băng, access token còn hạn vẫn dùng được, còn login và refresh trả lỗi `retryable`.

**Vì sao bước 1 phải chặn lần chuyển thứ hai:** sau bước 5 directory đã `ACTIVE` nhưng nguồn có thể chưa xóa (`DIRECTORY_SWITCHED`, `FAILED`). Nếu cho chuyển ngược lại lúc đó, job của lần đầu chạy tiếp sẽ xóa đúng bản vừa thành bản chuẩn; advisory lock không chặn được vì hai lần chạy nối tiếp. Trong lúc `ROLLING_BACK`, lần chuyển mới cũng bị chặn cho tới khi cleanup và TX-G cuối hoàn tất.

### 5.3. Tạo booking và gửi lại

Với thao tác tạo, khóa nghiệp vụ là nguồn đã xác thực + thao tác + `orderId` của CP hoặc `pmsBookingId` của PMS. Sinh `bookingId` bằng UUIDv5 từ ID nghiệp vụ trong namespace của nguồn và thao tác. Chuẩn hóa nội dung nghiệp vụ để tính `request_fingerprint` trước khi ghi. Fingerprint gồm các trường quyết định hiệu ứng, kể cả phòng, và bỏ metadata của lần gửi như `correlationId`, `messageId`, attempt và thời điểm gửi.

**Lần ghi thành công đầu tiên cố định shard.** TX-G dùng PK `booking_id` để ghi `shard_id`, `request_fingerprint` và `touched_at` bằng `INSERT ... ON CONFLICT DO NOTHING`. Nếu tranh chấp, đọc lại dòng đã commit để kiểm fingerprint và lấy shard đã giữ chỗ. Với request đã có directory, dùng shard trong directory ngay cả khi cache định tuyến phòng trỏ khác. TX-S chỉ được bắt đầu sau khi đã xác nhận TX-G commit và request khớp bản ghi. `touched_at` chỉ dùng để theo dõi, không cấp quyền đổi shard.

```mermaid
sequenceDiagram
    autonumber
    participant K as rs.booking.create.request
    participant B as Booking Service
    participant G as booking_global
    participant S as booking_vn / booking_th
    K->>B: orderId, roomId, correlationId
    B->>B: Tính bookingId và fingerprint
    B->>G: Đọc khóa, nếu mới thì ghi shard theo roomId
    G-->>B: Shard cố định và fingerprint đã lưu
    alt Request khớp bản ghi
        B->>S: TX-S trên shard đã giữ chỗ
        S-->>B: Kết quả đã commit hoặc kết quả lưu trước đó
        B-->>K: Response theo correlation hiện tại
    else Nội dung hoặc shard yêu cầu khác
        B-->>K: Lỗi xung đột khóa nghiệp vụ
    end
```

| Tình huống | Xử lý |
|---|---|
| Cùng khóa và fingerprint, kể cả đổi `correlationId` | Dùng shard trong directory. Khóa và ràng buộc duy nhất trong TX-S chặn chạy song song cùng booking. Nếu đã có kết quả terminal (`OK` hoặc từ chối nghiệp vụ không retryable), bọc lại với correlation hiện tại. Lưu `request_response` ≥ 24 h theo contract §7–8. Nếu kết quả đã hết thời gian lưu, dùng kết quả còn xác minh được hoặc đối soát trước khi cho phép hiệu ứng mới. Search đọc thuần dùng Redis có TTL. |
| Cùng khóa nhưng nội dung hoặc đích nghiệp vụ của request khác | Từ chối xung đột, giữ nguyên shard và fingerprint đã lưu, không tạo hold. Khác biệt chỉ do cache định tuyến không làm thay đổi đích nghiệp vụ. Đề xuất semantics chung ở PQ-52, cách biểu diễn lỗi với CP/PMS theo contract và PQ-53/55. |
| Shard đã giữ chỗ lỗi hoặc chưa rõ TX-S đã commit | Giữ nguyên directory. Khi shard phục hồi, kiểm kết quả theo khóa tại shard đó; chỉ thử lại trên cùng shard nếu còn đủ ngân sách và lỗi có thể thử lại. Ngưỡng TX-S 7 s áp dụng khi deadline cho phép, ngắn hơn nếu chặng D06 còn ít thời gian. Reconciler cảnh báo và đối soát tại shard đã giữ chỗ. |
| Lỗi sau TX-G, trước TX-S | Giữ dòng directory kể cả khi chưa có `reservation`. Tra booking chưa tồn tại vẫn trả 404. Job chỉ đánh dấu cần đối soát, không xóa để nhường lại khóa theo tuổi hoặc theo kết quả tra shard rỗng. |
| `booking_global` khôi phục từ backup cũ | Tạm dừng tạo mới trong phạm vi phục hồi và chờ các TX-S đang chạy kết thúc hoặc bảo đảm chúng không còn quyền commit. Khôi phục cả khóa đã ghi directory nhưng chưa có `reservation` từ backup/WAL nếu còn. Đối chiếu các shard và bằng chứng request hoặc kết quả cũ để dựng lại đúng shard và fingerprint. Nếu chưa thể phân biệt khóa bị mất với khóa thực sự mới, giữ chặn tạo mới trong phạm vi chưa xác minh. Chỉ mở lại khi có bằng chứng đủ để bảo toàn binding cũ. |

Giữ phòng vẫn là **một transaction trong một shard** (D03 R5): tồn kho, `room_replica`, `reservation`, escrow của một branch luôn cùng shard. Dòng directory nằm ngoài. Theo đề xuất PQ-52, ghi kết quả terminal cùng commit với hiệu ứng. Khi từ chối terminal sau một nhánh ghi dở, rollback nhánh bằng savepoint trong transaction giữ claim, rồi ghi kết quả terminal. Publish response sau commit và đợi ack trước commit offset request. Chi tiết khóa, deadline, response đến muộn và đối soát trường hợp CP chỉ còn `orderId` ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06]]. Contract đang có 10 s mỗi lần, 54 s danh nghĩa cả bốn lần. Chặng PMS nội bộ đề xuất ≤ 2 s theo deadline còn lại.

### 5.4. Các luồng khác

| Luồng | Thứ tự | Điểm lỗi và bù trừ |
|---|---|---|
| Bảng dẫn xuất ở global (`provider_shard_directory`, `room_directory_replica`, `room_directory.state`) | **Một mẫu duy nhất:** TX-S ghi bản sao + outbox → applier của chính service cập nhật global. Global không có consumer group riêng | Outbox thử lại; applier bỏ event có `source_version` cũ |
| Tạo phòng | TX-G `room_directory` → TX-S `room_listing` + outbox | Reconciler kiểm shard trước khi xóa dòng room directory mồ côi |
| Tạo branch | TX-G `branch_directory` (đề xuất) → TX-S `branch` | như trên |
| Archive phòng (SM-05 T2) | TX-S chuyển bảng + outbox → applier đặt `room_directory.state = ARCHIVED` | Shard quyết định, directory chỉ là gợi ý đọc bảng nào; gợi ý sai thì đọc bảng còn lại **trong cùng shard** |
| Gán / hủy gói giảm giá (SM-06) | `discount_package` (global) là nguồn trạng thái. Hủy: TX-G `CANCELLED` + outbox → fan-out từng shard, chạy lại được. Gán: TX-S rồi đọc lại global; gói vừa hủy thì gỡ | Sweep định kỳ bắt ca gán chạy song song với hủy. Catalogue ngừng hiển thị giảm ngay; Booking và Search ngừng khi nhận `listing-changed` của phòng, **trễ vài giây** (chấp nhận) vì Booking tính giá từ `room_replica.discount_policy` |
| `country`, `city` | Migration Flyway chạy trên từng shard, idempotent | So checksum khi khởi động, lệch thì không nhận traffic |
| Job escrow, đối soát PayPal | Chạy riêng trên từng shard | Advisory lock theo shard để 2 instance không cùng chạy |

Consumer ghi vào nhiều shard xem §6.2.

## 6. Outbox và inbox

### 6.1. Outbox

| Quy tắc | Nội dung |
|---|---|
| Vị trí | `outbox_message`, `processed_message` có ở **từng instance**. TX nghiệp vụ và outbox luôn cùng một instance |
| Relay | Một relay đang chạy cho mỗi outbox (advisory lock phiên); instance kia tiếp quản khi kết nối giữ lock đứt. Relay là **component** trong service, không phải container |
| Thứ tự | Theo `message_key`. Với topic compact, outbox shard chỉ báo cần đọc lại full state từ nguồn. Một canonical publisher cho mỗi topic/generation dùng `transactional.id` ổn định để fence publisher cũ, consumer dùng `read_committed` (PQ-52). Không append snapshot phiên bản cũ sau phiên bản mới, kể cả Account chuyển shard, relay failover hoặc phát lại DLT. Khi chưa đọc được shard nguồn có thẩm quyền, giữ tác vụ của key đó chờ thử lại |
| Consumer nội bộ (applier, email, indexer) | Đọc cùng outbox nhưng đích không phải Kafka; chỉ đánh dấu `PUBLISHED` khi đích xác nhận |

### 6.2. Consumer ghi vào nhiều shard

| Quy tắc | Nội dung |
|---|---|
| Consumer group riêng mỗi shard | Đề xuất `pp-<service>-<shard>`. Mỗi group đọc bản sao theo phạm vi của nó, ghi inbox **ở chính shard đó**. Shard lỗi pause partition của group đó, vẫn poll và thử lại vô hạn với backoff. Các request/response dùng group chung mỗi service và định tuyến shard. Request trả `ERROR` retryable ngay khi kênh trả lời hoạt động, giữ offset chưa commit đến khi ack response |
| `pp.account.provider-changed` | **Luôn upsert vào mọi shard** (Search `provider_search_doc`, Booking `provider_replica`), nên branch đến sau không kẹt FK |
| Cha chưa tới (branch của phòng, phòng của tồn kho) | Ghi `parked_event` (đề xuất) cùng TX-S rồi ack, **không chặn partition**; phát lại khi cha tới; quá hạn thì sang `<topic>.dlt` |
| `branch_count` | Đặt theo giá trị shard tính được, không cộng trừ |
| Message trùng | Thấy trong `processed_message` thì bỏ qua thay đổi DB **nhưng vẫn tăng phiên bản cache** (§8.2) rồi mới ack: lần trước có thể chết giữa commit và `INCR` |

### 6.3. Dựng lại bản sao đọc (D06, đề xuất PQ-52)

- Năm topic full-state dùng `compact`: `pp.account.provider-changed`, `pp.catalogue.branch-changed`, `pp.catalogue.listing-changed`, `pp.booking.inventory-changed`, `pp.rating.summary-updated`. Snapshot mang phiên bản nguồn, thể hiện xóa/ngừng hiệu lực bằng trạng thái. `pp.booking.status-changed` là sự kiện nghiệp vụ giữ theo thời gian (`delete`).
- DB đọc mất nhưng nguồn và log còn lành: dừng group bị ảnh hưởng, dựng projection và kho dẫn xuất trống hoặc chứng minh đủ tập key, phát lại từ đầu đến watermark. Dùng `source_version` theo key và inbox mới cho lần dựng. Chạy ở chế độ chỉ cập nhật projection và dữ liệu dẫn xuất. Đối soát key, số lượng, phiên bản và trạng thái disable trước cắt chuyển.
- DB nguồn rollback hoặc mất Kafka: dừng ghi/relay trong phạm vi ảnh hưởng, fence writer và routing cũ, đối soát nguồn với hiệu ứng bên ngoài và phần dữ liệu ngoài RPO. Phát snapshot nguồn vào generation mới có định danh ngoài miền backup hoặc cô lập topic/group bằng ACL. Dựng staging, gồm Redis/Elasticsearch nếu phụ thuộc, bắt kịp watermark, kiểm key mồ côi và phiên bản rồi mới cắt chuyển, giữ đường quay lại. Phiên bản Account phải tăng xuyên shard. Lịch sử request/outcome và hiệu ứng Booking/PayPal/CP/PMS cần đối soát riêng. D15 chi tiết hóa runbook với PQ-50.

## 7. Tìm kiếm

### 7.1. Hai chế độ của PP-API-02

Giảng viên xác nhận được dùng Elasticsearch cho PP-SEARCH-M01 🎁 và yêu cầu nhóm giải thích lựa chọn. D05 dùng Elasticsearch làm chỉ mục dẫn xuất cho `ANY`. PostgreSQL giữ dữ liệu gốc và cung cấp đường lùi B1. [[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts|CL-02]]

| | `ALL` (PP-SEARCH-S01) | `ANY` (PP-SEARCH-M01 🎁) |
|---|---|---|
| Ngữ nghĩa contract | `q` là **chuỗi con** của tên provider, khớp `q` **và** mọi bộ lọc | `q` tách từ, term và bộ lọc nối **OR**, xếp theo số khớp → rating → tên |
| Engine | PostgreSQL, `pg_trgm` trên `name_normalized` | Elasticsearch khớp chữ + PostgreSQL lọc và xếp hạng; lùi B1 |
| Shard | Một shard theo `cityCode` (PP-SEARCH-U01) | như trái; index ES cũng tách theo nước |
| `matchScore` | 0 | Số term khớp + số giá trị lọc khớp |

**Chữ được nhập (Q3, sửa 2026-11-25 - PQ-51).** Tên provider, branch, phòng viết bằng **chữ Latin hoặc chữ Thái**, trộn được trong một tên, dùng được ở cả hai nước. FE và BE cùng kiểm khi tạo / sửa: chỉ nhận chữ Latin, chữ Thái, số, dấu câu, ký hiệu, khoảng trắng và phải có ít nhất một chữ cái hoặc số. Trước khi kiểm và lưu, cả hai bỏ ký tự rộng 0 (U+200B → U+200D, U+2060, U+FEFF; hay có trong chữ Thái dán từ nơi khác) **rồi mới** chuẩn hóa NFC. Bộ chữ đã chốt; luật ký tự chi tiết là đề xuất (G11). Luật này không áp cho `description`, địa chỉ và text tự do khác. Contract không giới hạn bộ chữ của tên và `q` nên không phải sửa, chỉ báo CP (PQ-47).

| Giá trị (đề xuất G11) | Do ai tính | Quy tắc | Dùng ở |
|---|---|---|---|
| `name_normalized` | Search, khi nhận event; `q` đi qua **cùng hàm** | (1) bỏ ký tự rộng 0 (U+200B → U+200D, U+2060, U+FEFF) **trước**, tách NFD, bỏ dấu kết hợp U+0300 → U+036F, ghép NFC; (2) viết thường; `đ` → `d`, `ø` → `o`, `ł` → `l`, `ı` → `i`, `ß` → `ss`, `æ` → `ae`; (3) U+0E4D, thanh điệu (nếu có), U+0E32 → thanh điệu, U+0E33; số Thái → `0-9`; (4) gộp khoảng trắng | `ALL`, sắp xếp, phần Thái của `ANY` |
| `fts_text` | Search, từ `name_normalized` | Thay mọi chuỗi ngoài `[a-z0-9]` bằng một khoảng trắng, giá trị enum ghi liền (`singletwinbed`). ES và PostgreSQL tách dấu câu khác nhau nên bỏ dấu câu **trước** khi đưa vào cả hai | Phần Latin của `ANY` |

Hệ quả: tìm không phân biệt dấu tiếng Việt, rộng hơn contract một chút; nguyên âm và thanh điệu Thái **giữ nguyên** vì nằm ngoài dải ở bước (1). Không được dùng kiểu "bỏ mọi dấu kết hợp" (`\p{M}`): `บ้าน` sẽ thành `บาน`.

**Tiếng Thái không có dấu cách nên phải tách từ, nhưng chỉ tách `q`.** Search Service tách phần Thái của `q` bằng **ICU4J** rồi khớp từng từ dạng **chuỗi con** trên `name_normalized`; tên không bị tách. ES và B1 dùng cùng luật khớp trên dữ liệu đã đồng bộ. `fts_text` và `search_vector` không đổi, nâng phiên bản ICU4J không phải dựng lại index. Kết quả thử 2026-11-25 (12 tên, 32 lượt tìm, JDK 21; mẫu nhỏ nhóm tự soạn, đo lại ở GĐ2):

| Cách | Tìm ra | Ghi chú |
|---|---|---|
| ICU4J 79.1 tách **cả tên lẫn `q`**, so từ bằng nhau | 26 / 32 | Từ mượn trong tên bị cắt sai: `ป่าตองบีชวิลล่า` → `ป่า·ตอ·งบี·ชวิล·ล่า`, tìm `วิลล่า` không ra |
| Bộ tách từ có sẵn của JDK (tokenizer `thai` của ES dùng thuật toán của Java), tách cả hai | 28 / 32 | `รีสอร์ท` bị cắt thành 3 mảnh `รี·สอ·ร์ท` nên sai `matchScore` |
| **ICU4J tách `q`, tên khớp chuỗi con** | **32 / 32** | Được chọn |

Mẫu thử, dạng tên (các `q`): บ้านสวนรีสอร์ท (สวน, รีสอร์ท, บ้าน) · ป่าตองบีชวิลล่า (ป่าตอง, บีช, วิลล่า) · สุขุมวิทแกรนด์โฮเทล (สุขุมวิท, แกรนด์, โฮเทล) · เชียงใหม่ฮอสเทล (เชียงใหม่, ฮอสเทล) · โรงแรมริมน้ำกรุงเทพ (โรงแรม, ริมน้ำ, กรุงเทพ) · พัทยาซีวิวคอนโด (พัทยา, ซีวิว, คอนโด) · เกาะสมุยบูทีครีสอร์ท (เกาะสมุย, บูทีค, รีสอร์ท) · อ่าวนางพาราไดซ์ (อ่าวนาง, พาราไดซ์) · ภูเก็ตโอเชียนวิว (ภูเก็ต, โอเชียน, วิว) · กระบี่การ์เด้นโฮมสเตย์ (กระบี่, การ์เด้น, โฮมสเตย์) · ห้องเตียงเดี่ยววิวทะเล (เตียงเดี่ยว, วิวทะเล) · นิมมานเกสต์เฮาส์ (นิมมาน, เกสต์เฮาส์). Một lượt tính là tìm ra khi **mọi** term của `q` khớp tên. Cách được chọn **không sót theo cấu tạo** (mọi `q` trong mẫu là chuỗi con của tên nên mảnh nào của `q` cũng khớp); phần phải đo ở GĐ2 là **kết quả thừa** và `matchScore`.

### 7.2. `ALL` trên PostgreSQL

```sql
-- shard đã chọn từ cityCode; :q đã chuẩn hóa và escape % _ \
SELECT p.provider_id, sum(x.available) AS available_quantity, rs.overall_average, p.name_normalized
FROM provider_search_doc p
JOIN branch_search_doc b USING (provider_id)
JOIN LATERAL available_rooms(b.branch_id, :check_in, :check_out, :rooms) x ON true
LEFT JOIN rating_summary_snapshot rs USING (provider_id)
WHERE b.city_code = :city_code
  AND (:q IS NULL OR p.name_normalized LIKE '%' || :q || '%' ESCAPE '\')
  AND (:categories IS NULL OR p.provider_category = ANY (:categories))
  AND (:room_types IS NULL OR x.room_type = ANY (:room_types))
  AND (:amenities  IS NULL OR x.amenities && :amenities)
GROUP BY p.provider_id, rs.overall_average, p.name_normalized
-- + điều kiện keyset của §7.5
ORDER BY rs.overall_average DESC NULLS LAST, p.name_normalized COLLATE "C", p.provider_id
LIMIT :limit + 1
```

Đây là dạng đầy đủ để đọc; code **ghép động** các điều kiện tùy chọn thay cho `IS NULL OR` để dùng được index. `available_rooms` là cách viết gọn của phép lọc `quantity - max(held + confirmed) >= :rooms` trên các đêm ở; không có ngày thì `quantity >= :rooms`. Với `ANY`, điều kiện keyset nằm ở `HAVING`. `he` → khớp "Sheraton Hotel" và "Henry Suites". Giá trị trong một bộ lọc là lựa chọn thay thế (`&&`, `= ANY`), các bộ lọc nối AND. Index: GIN `gin_trgm_ops` trên `name_normalized`, B-tree `(city_code, provider_id)`. Từ khóa 1 - 2 ký tự không dùng được trigram nên quét trong phạm vi city; chấp nhận ở quy mô bài. `q` rỗng sau chuẩn hóa thì coi như không có `q` (nếu không `LIKE '%%'` khớp mọi tên). Chữ Thái tìm chuỗi con không cần tách từ; `pg_trgm` có sinh trigram cho chữ Thái hay không tùy `lc_ctype`, không sinh thì `LIKE` **vẫn đúng**, chỉ chậm hơn (kiểm bằng `show_trgm` ở GĐ2).

### 7.3. `ANY` bằng Elasticsearch + PostgreSQL

```mermaid
sequenceDiagram
    autonumber
    participant S as Search Service
    participant C as Search Cache
    participant E as Elasticsearch
    participant P as search_vn / search_th
    S->>C: GET ver:VN-SGN, GET search:VN-SGN:ver:hash
    S->>S: Tách q thành term + đồng nghĩa (một bộ dùng chung)
    S->>E: bool should, mỗi term một named query, filter city_code
    alt Elasticsearch trả lời và số ứng viên trong ngưỡng
        E-->>S: room_id + matched_queries
        S->>S: bitmask mỗi phòng
        S->>P: hợp (phòng từ ES) và (phòng khớp ít nhất 1 bộ lọc), lọc còn phòng, bit_or theo provider
    else Lỗi, quá 400 ms, breaker mở, hoặc vượt ngưỡng
        S->>P: B1: cùng term, FTS PostgreSQL trong một truy vấn
    end
    P-->>S: trang kết quả
    S->>C: SET search:VN-SGN:ver:hash TTL 60 s
```

1. **Tách term** (`SearchTermParser`, dùng chung cho ES và B1), hai phần:
   - **Phần Latin:** chuẩn hóa như `fts_text`, bỏ term rỗng; khớp **cụm dài nhất trước** theo từ điển đồng nghĩa của contract và tên hiển thị của enum ("single bed" → `SINGLE_TWIN_BED`, "free wifi", "wifi" → `FREE_WIFI`...); còn lại mỗi từ một term.
   - **Phần Thái** (mỗi đoạn liền nhau trong `[U+0E01 → U+0E3A, U+0E40 → U+0E4E]` sau `name_normalized`, nên không chứa `%`, `_`, `*`, `?`, `\` và không cần escape; `฿`, `๏` là ký hiệu, ngắt đoạn; đoạn này cũng ngắt cụm Latin): tách bằng ICU4J `BreakIterator`; bỏ mảnh còn dưới 2 ký tự sau khi bỏ U+0E47 → U+0E4E (mảnh vụn của từ mượn); cả đoạn đều bị bỏ thì lấy nguyên đoạn làm một term. Từ điển đồng nghĩa của contract chỉ có tiếng Anh nên chữ Thái chỉ khớp **tên**.
   - Bỏ term trùng, giữ tối đa **50 term** đầu theo thứ tự trong `q`. Không còn term nào: `q` không có chữ cái hay số nào (chỉ dấu câu, ký hiệu) thì xử lý như không có `q`; `q` chỉ có chữ khác (ví dụ chữ Hán, Hàn) thì coi là **một term không khớp gì**, nên chỉ còn bit của bộ lọc và không có bộ lọc thì kết quả rỗng.
2. **Document ES theo phòng**, gồm tên phòng, loại phòng, tiện nghi và (lặp lại) tên, loại provider, kèm `city_code`, `provider_id` để lọc; **không** có `description` vì không thuộc trường FTS của PP-API-02. Analyzer chỉ tách khoảng trắng trên `fts_text`, không `fuzzy`, không stemming. Thêm trường `names` kiểu `wildcard` chứa `name_normalized` của phòng và của provider: term Latin hỏi `fts_text`, term Thái hỏi `names` bằng `*term*`, mỗi term một named query.
3. **PostgreSQL** nhận mảng `(room_id, term_mask)`, thêm bit cho mỗi **giá trị lọc** khớp, giữ phòng có `bit_count(mask) > 0` và còn phòng, rồi `matchScore = bit_count(bit_or(mask))` theo provider. Mặt nạ kiểu `BIT(64)` (tối đa 50 term theo bước 1 + 14 giá trị lọc).
4. Sắp xếp `matchScore` giảm dần → rating giảm dần (`NULLS LAST`) → `name_normalized` → `provider_id`. Tên so theo mã ký tự (`COLLATE "C"`) ở cả `ALL`, `ANY` và keyset, nên tên Latin đứng trước tên Thái và thứ tự không đổi khi nâng hệ điều hành. Điều kiện keyset cũng viết `name_normalized COLLATE "C"`.

| Ca | Kết quả |
|---|---|
| "Single Bed Free WiFi Homestay" | 3 term `SINGLE_TWIN_BED`, `FREE_WIFI`, `HOMESTAY`. Homestay có phòng single và WiFi: điểm **3**, đứng đầu; khách sạn có WiFi: điểm 1 - đúng ví dụ contract |
| "วิลล่า ป่าตอง wifi" | Term Thái `วิลล่า`, `ป่า`, `ตอง` và term `FREE_WIFI`. Provider `ป่าตองบีชวิลล่า` có phòng WiFi: điểm **4** |
| "Baan Suan" trong khi tên là `บ้านสวน` | **Không ra**: không phiên âm giữa hai bộ chữ. FE gợi ý provider ghi cả hai, ví dụ `Baan Suan (บ้านสวน)` |
| Phòng single và phòng có WiFi là hai phòng khác nhau của một provider | `bit_or` cộng cả hai bit: điểm theo provider |
| Provider **chỉ khớp bộ lọc**, không khớp chữ nào của `q` | Vẫn có trong kết quả (OR), nhờ phép **hợp** ở bước 3; nếu chỉ lấy phòng từ ES thì sẽ sót |
| Không có `q` | Bỏ qua ES; chỉ có bit của bộ lọc |
| Không có `q` lẫn bộ lọc | Mọi provider còn phòng trong city, điểm 0 |
| Số ứng viên vượt ngưỡng (đề xuất 2,000, đo ở M2) | Chuyển **B1**, **không cắt** danh sách (cắt theo điểm ES sẽ làm mất provider đứng đầu sau khi lọc còn phòng) |

Đếm mỗi **giá trị** lọc một điểm là cách hiểu của PP về "number of matched terms and filters", hỏi CP ở PQ-47.

### 7.4. B1 - FTS PostgreSQL khi Elasticsearch không dùng được

Cùng danh sách term, cùng phép tính điểm: term Latin dùng `plainto_tsquery('simple', term)` khớp `room_search_doc.search_vector` **hoặc** `provider_search_doc.search_vector`; term Thái dùng `name_normalized LIKE '%' || term || '%'` trên cùng hai bảng (index `gin_trgm_ops` sẵn có). `search_vector` xây trên `fts_text`, **bỏ `description`** (sửa so với ERD v0.2). B1 và ES cho cùng điểm khi dữ liệu đã đồng bộ. Độ trễ gồm hàng đợi outbox, indexer và refresh (§7.6); đo ở GĐ2. Breaker (Resilience4j) mở sau khi ES lỗi liên tiếp, thử lại sau 30 s; bulkhead riêng để ES chậm không giữ hết thread.

### 7.5. Phân trang

- Keyset trên bộ khóa ở §7.3 bước 4 (`ALL` có `matchScore` = 0). Rating `NULL` so sánh như `-1`.
- `nextCursor` = base64 của bộ khóa cuối + **hash tiêu chí** + chữ ký; hash khác → 400 `INVALID_CURSOR`.
- **Engine không nằm trong cursor**: B1 có thể tiếp tục từ cursor ES khi đổi engine giữa hai trang. Nếu index ES còn trễ hoặc rating/tồn kho đã đổi, một provider chuyển qua ranh giới cursor có thể bị lặp hoặc bỏ sót. Tải lại từ trang đầu để lấy thứ tự theo dữ liệu hiện tại.

### 7.6. Đồng bộ PostgreSQL → Elasticsearch

| Điểm | Cách làm |
|---|---|
| Nguồn | TX-S cập nhật `*_search_doc` + tăng `room_search_doc.doc_version` (đề xuất) + outbox mang `room_id`, `provider_id` và danh sách `city_code` bị ảnh hưởng (cũ + mới), để dòng đã xóa vẫn tăng đúng phiên bản; nội dung thì luôn đọc lại |
| Indexer | **Đọc lại PostgreSQL** theo `room_id`, ghi ES với `version_type = external_gte` và `doc_version`; không còn dòng → xóa document. Message đến muộn hay lặp không ghi đè bản mới |
| Provider đổi tên / loại; branch đổi city hoặc bị xóa | Tăng `doc_version` và sinh outbox cho mọi phòng bị ảnh hưởng trong shard |
| Kết thúc | Ghi ES `refresh=wait_for` → tăng phiên bản city lần hai (§8.2) → mới đánh dấu outbox `PUBLISHED` |
| Dựng lại | Xóa index, quét `room_search_doc`; trong lúc dựng dùng B1. Không cần backup ES |
| Tồn kho | **Không** đưa vào ES, nên đặt phòng không gây reindex |

### 7.7. Truy vấn khác và timeout

| Việc | Cách làm |
|---|---|
| Top 2 provider của city sự kiện (PP-EVENT-S02) | PostgreSQL theo `cityCode`, còn phòng ngày sự kiện, rating → số review → tên. Không dùng ES |
| PP-API-03, 04 | Theo `providerId`, các shard trong `provider_shard_directory`, một shard lỗi → `SEARCH_UNAVAILABLE` |
| PP-API-05 | Theo `roomId`, một shard (§4.2) |
| Timeout đề xuất (đo ở M2) | ES 400 ms · directory 500 ms · truy vấn shard 2 s · `lock_timeout` 3 s. Tổng < 7 s, trong 10 s chờ của contract |

## 8. Redis và vô hiệu hóa cache

### 8.1. Bảng cache

| Key | Redis | Nội dung | TTL | Vô hiệu hóa | Redis lỗi |
|---|---|---|---|---|---|
| `search:{cityCode}:{ver}:{hash}` | Search Cache | Trang kết quả PP-API-02 | 60 s | Tăng `ver:{cityCode}` | Đọc DB |
| `provider-view:{providerId}:{ver}:{hash}` | Search Cache | Kết quả theo `providerId` không city (PP-API-03 → 05) | 60 s | Tăng `ver:provider:{providerId}` | Đọc DB |
| `ver:{cityCode}`, `ver:provider:{id}` | Search Cache | Bộ đếm phiên bản | **Không TTL** | - | Bỏ qua cache |
| `provider:{id}:shards`, `room:{id}:shard` | Search Cache | Map định tuyến | 24 h | `DEL` khi applier đổi directory | Đọc `search_global` |
| `resp:{correlationId}` | Search Cache | Response đã trả | 24 h | - | Tính lại (chỉ đọc) |
| `route:email:{h}`, `route:phone:{h}`, `route:provider:{id}`, `route:sso:{h}` | Account Routing Cache | `{shardId, providerId}`; `h` = HMAC-SHA256 để key không lộ PII | 24 h | `DEL` khi đổi định danh, SM-04 bước 6 | Đọc `account_global` |
| `booking:{id}:shard`, `room:{id}:shard` | Booking Routing Cache | Ánh xạ bất biến | 24 h | Không cần | Đọc `booking_global` |
| `revoked:{jti}` | Token Revocation Store | JWE đã thu hồi | Thời gian còn lại của token | - | Lỗi thì trả `503` (D07 E1) |
| `revoked:sid:{familyId}` (đề xuất PQ-61) | Token Revocation Store | Phiên đã thu hồi | 16 phút | - | Lỗi thì trả `503` (D07 E1) |
| `revoked:ready` (đề xuất PQ-61) | Token Revocation Store | Cờ báo store đã dựng lại xong | Không TTL | - | Thiếu cờ thì trả `503` (D07 E1, E4) |
| `login:fail:{providerId}` | Token Revocation Store | Cửa sổ trượt 60 s | 60 s | `DEL` khi login đúng | `COUNT` trên `login_attempt` (D04 R11) |

`maxmemory-policy`: Search Cache, Account Routing, Booking Routing dùng `volatile-lru` (key không TTL như `ver:*` không bị đuổi); Token Revocation Store dùng `noeviction`. Cache định tuyến **không phải xác thực**: mật khẩu vẫn kiểm ở shard (PP-LOGIN-U04).

### 8.2. Phiên bản theo city

Không xóa từng trang vì key chứa hash tiêu chí. Thay vào đó đổi phiên bản, trang cũ không còn ai đọc và tự hết hạn sau 60 s.

```lua
-- KEYS[1] = ver:VN-DAD, ARGV[1] = thời điểm hiện tại (ms)
redis.call('SET', KEYS[1], ARGV[1], 'NX')
return redis.call('INCR', KEYS[1])
```

Bảng dưới dùng số rút gọn cho dễ đọc. Khởi tạo bằng mốc thời gian để lỡ mất key cũng không dùng lại số phiên bản cũ. Người đọc gặp key trống cũng `SET NX` rồi dùng.

| Thời điểm | Người ghi (đổi giá phòng ở Đà Nẵng) | Người đọc |
|---|---|---|
| t0 | | Đọc `ver:VN-DAD` = 100 **trước** khi truy vấn |
| t1 | TX-S commit, `INCR` → 101 | Đang truy vấn dữ liệu cũ |
| t2 | | Ghi trang cũ vào `search:VN-DAD:100:…` → không ai đọc nữa |
| t3 | | Request mới đọc 101; ES chưa refresh, có thể cache trang lệch dưới 101 |
| t4 | Indexer ghi ES xong và refresh, `INCR` → **102** | Trang lệch ở 101 không ai đọc nữa |

| Event | Phiên bản tăng | Số lần |
|---|---|---|
| `listing-changed`, `branch-changed` | `ver` của city (đổi city thì **cả cũ và mới**) + `ver:provider` | 2 (sau commit, sau refresh ES) |
| `inventory-changed` | Tra city qua `branch_search_doc`; `ver` của city + `ver:provider` | 1 (không vào ES) |
| `provider-changed` | Mọi city của provider, tính **ở từng shard** + `ver:provider` | 2 |
| `rating.summary-updated` | như trên | 1 |

**Hạn chế:** Redis lỗi đúng lúc `INCR` thì trang cũ sống tối đa 60 s. `pp-provided/01` chỉ cho phép 60 s nên vẫn trong cam kết; nguồn chặn overbooking vẫn là Booking (D03 R5).

Danh sách city (PP-API-01) nằm trong bộ nhớ Catalogue 24 h, không thêm Redis (D03 R12).

## 9. Sẵn sàng và bền dữ liệu

### 9.1. Khi một thành phần mất

| Mất | Còn chạy | Dừng |
|---|---|---|
| `<service>_vn` (hoặc `_th`) | Nước kia của service đó, mọi service khác | Đọc / ghi nước đó của service đó; CP nhận lỗi `retryable` |
| `<service>_global` | Request đã có shard key, hoặc ID còn trong Redis (login hit vẫn chạy) | **Tạo mới ở cả hai nước** của service đó; cache miss trả lỗi |
| Redis định tuyến, Search Cache | Mọi thứ, chậm hơn | - |
| Token Revocation Store | Bộ đếm login có đường dự phòng | Kiểm thu hồi: lỗi thì trả `503` (D07 E1) |
| Elasticsearch | `ALL`, `ANY` qua B1 | - |
| Máy 6 | FE tĩnh, Gateway trả `503` có kiểm soát | **Toàn bộ PP**, kể cả B1. Khôi phục từ volume hoặc backup |
| Máy 1 hoặc Máy 2 | Mọi DB; Account, Booking (và Search nếu PQ-117 chốt) còn instance ở máy kia | Service 1 instance nằm trên máy đó |

**Login khi `account_global` chết:** route còn trong Redis thì đăng nhập bình thường; miss thì trả **`503` "dịch vụ tạm thời không khả dụng"**, không trả "sai mật khẩu", không cộng bộ đếm khóa và **không dò** hai shard.

### 9.2. Bốn sự cố và cách khôi phục

| Sự cố | Phát hiện | Khôi phục | Mất dữ liệu |
|---|---|---|---|
| Container PostgreSQL chết | Healthcheck `pg_isready` | Docker `restart: always`, WAL tự phục hồi | Không (giao dịch đã commit) |
| Máy 6 khởi động lại | Healthcheck của service | Container tự lên, volume còn nguyên; service có `depends_on` và thử kết nối lại | Không |
| Hỏng / mất đĩa Máy 6 | VM không lên | Tạo VM mới, restore backup, dựng lại directory từ shard (§5.1, §5.3), giữ các bản ghi để đối soát. Vì DB nguồn có thể rollback, áp dụng đề xuất generation mới ở §6.3 (PQ-52) trước cutover và đối soát Booking/PayPal/CP/PMS | RPO theo lần backup còn dùng được (chu kỳ chốt ở PQ-50) |
| Xóa nhầm dữ liệu | Người dùng báo | Khôi phục `pg_dump` vào DB phụ, chép lại dòng cần | như trên |

Backup: `pg_dump` từng instance lưu **ngoài Máy 6** ở nơi private, cộng snapshot ổ đĩa trước demo. Chưa chốt chu kỳ và nơi lưu (PQ-50). Giữ `login_attempt` 90 ngày vẫn là đề xuất của D04 R11.

**Giới hạn chờ của CP.** Một request Kafka chờ 10 s mỗi lần, tối đa 4 lần với backoff 2, 4, 8 s: tổng danh nghĩa 54 s khi cả bốn lần đều timeout, xấp xỉ 14 s khi các phản hồi retryable đến ngay. DB phục hồi trước một lần gửi còn lại thì request có cơ hội chạy lại. Chính sách CP khi hết lượt mà kết quả chưa xác định chờ PQ-53.

### 9.3. Phản biện chính

Dồn 15 PostgreSQL, 4 Redis và Elasticsearch vào một VM 2 vCPU thì việc tách instance theo nước **chỉ che lỗi process, không che lỗi máy**; `vn` và `th` cũng tranh CPU, RAM, đĩa với nhau. `global` của một service chết thì cả hai nước không tạo mới được ở service đó. Đổi lại: một cách vận hành duy nhất, không promote thủ công, không split-brain, tắt Máy 1 hoặc 2 không mất DB nào. Shard vẫn chuyển được sang máy khác chỉ bằng đổi connection string vì code đã coi mỗi shard là một datasource. Requirement nào cũng vẫn đạt: PP-BOOK-U01 đòi dự phòng **service**, DEP-U02 chỉ **cho phép** Máy 6.

### 9.4. Chuẩn bị vấn đáp

| Question | Answer |
|---|---|
| Why three PostgreSQL instances per sharded service? | *"Each shard can fail, be backed up or be moved without touching the other. The global directory is separate too, so a crash of the Vietnam database does not stop Thailand from creating bookings."* |
| All fifteen run on one VM. What did you gain? | *"Process isolation, not machine isolation. We say so openly. The free-tier budget gives us one database machine per team. Each shard is its own datasource, so moving one to another VM is a configuration change, not a code change."* |
| No standby for bookings. Is PP-BOOK-U01 still met? | *"Yes. It asks for redundant booking service instances, which we run on two machines in one consumer group. A standby would add manual promotion and split-brain risk for a three-person team."* |
| There is no transaction across the directory and the shard. How is it correct? | *"The first committed directory entry fixes the shard for the booking key. Retries with the same request use that shard. If a write may still be in flight, we keep the directory entry and check the outcome on that shard. The shard transaction serializes writes for the booking."* |
| Thai has no spaces between words. How does full-text search handle it? | *"The Search Service splits only the query, with ICU4J, and matches each word as a substring of the name. We tested splitting the names too, and loan words were cut in the wrong place. Because the same terms go to Elasticsearch and PostgreSQL, both return the same score."* |
| Why Elasticsearch if PostgreSQL has full-text search? | *"It takes text matching off the search database and scales on its own. It never decides availability and never stores anything we cannot rebuild. If it fails, the same terms run on PostgreSQL with the same score."* |
| The requirement lists MySQL, MongoDB or PostgreSQL. Why Elasticsearch? | *"The lecturer confirmed that FTS has no technology constraint. PostgreSQL remains our source of truth. Elasticsearch provides a rebuildable index for text matching, and the PostgreSQL fallback handles the same query terms if the index is unavailable."* [[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts\|CL-02]] |
| Can a customer see a stale page? | *"For at most 60 seconds, and only if Redis fails while we bump the city version. Overbooking is impossible either way, because Booking checks inventory under a row lock."* |

## 10. Độ phủ requirement và thay đổi truy vết

| ID | Kho | Mục |
|---|---|---|
| BE-U02 | Outbox từng instance | §6 |
| BE-U03 | 15 PostgreSQL, mỗi service credential riêng | §2 |
| BE-M05 | Key Redis băm PII; DTO riêng cho partner | §8.1 |
| BE-M07 | `reservation` ở `booking_vn` / `booking_th`, `booking_directory` | §4, §5.3 |
| BE-M08 | 4 Redis, phiên bản city | §8 |
| PP-REG-S01, S02, S04, U01, U02, U03 | `account_directory` + shard theo `country_shard_map` | §4.1, §5.1 |
| PP-REG-S03 | `activation_token` ở shard, email gửi sau finalize | §5.1 |
| PP-LOGIN-S01, U01, U03, U04 | Directory + Account Routing Cache | §4.2 |
| PP-LOGIN-U02 | `refresh_token` ở shard, token mang `providerId` | §5.1 |
| PP-LOGIN-M02, M03, M04 | Token Revocation Store, `login_attempt` | §8.1 |
| PP-PROFILE-S01, U01, U02 | Shard tài khoản, SM-04 | §5.1, §5.2 |
| PP-PROFILE-M01, PP-ROOM-S05 | R2 | §2.2 |
| PP-ROOM-S01, S02, S03, S04, S06, M01 | `catalogue_*`, `room_directory`, archive | §5.4 |
| PP-ROOM-M02 | `workflow_archive` ở `booking_*` | §2.1 |
| PP-ROOM-U02, PP-SEARCH-U02 | Search trả lời qua Kafka, lưu response | §5.3, §7.7 |
| PP-SEARCH-S01, S02, S03 | `search_*`, `pg_trgm` (tên Latin và Thái), rating snapshot | §7.1, §7.2, §7.7 |
| PP-SEARCH-M01 🎁 | Elasticsearch + B1, `q` tiếng Thái tách bằng ICU4J | §7.1, §7.3, §7.4 |
| PP-SEARCH-M02 | Keyset | §7.5 |
| PP-SEARCH-U01 | Một shard theo `cityCode` | §4.2 |
| PP-BOOK-S01, S02, U01 | `booking_*`, hai instance service | §5.3, §9 |
| PP-DISCOUNT-S01, S02 | `discount_package` global, quote snapshot ở shard | §5.4 |
| PP-MONEY-U01 🎁, S01, M03 | `escrow_transaction`, `payment_operation` ở shard | §5.4 |
| PP-EVENT-S02, U01 🎁 | Search top 2 | §7.7 |
| PP-EVENT-U02 🎁 | `event_notification` (lịch theo favorite) | §2.1 |
| PP-RATING-S01, M01, U01, U02 | `rating`; snapshot ở `search_*` | §2.1, §7.2 |
| PP-PMS-S01, S02 | `pms_integration` | §2.1 |
| INT-U02, INT-U03 | `request_response`, `resp:{correlationId}` | §5.3 |

Các ID còn lại của ma trận D01 (PP-REG-M01 → M03 validate, PP-LOGIN-M01 JWE, PP-LOGIN-U06 circuit breaker, PP-EVENT-S01 do CP sở hữu) và các ID đã bị Ultimo thay thế (PP-LOGIN-S02, PP-MONEY-M01, M02, PP-EVENT-M01; ma trận D01 §3.4) không tạo yêu cầu riêng về kho dữ liệu; xem D07, D09.

**Thay đổi truy vết** (dán vào PR theo PQ-30; không sửa trực tiếp ma trận D01):

| ID | Cột | Cũ | Mới |
|---|---|---|---|
| PP-SEARCH-M01 | Entity / kho | `search_vector TSVECTOR` | Elasticsearch `pp-rooms-*` (dẫn xuất) + `search_vector` (B1) |
| PP-LOGIN-U01 | Entity / kho | - | thêm `account_directory.sso_subject` |
| PP-PROFILE-U02 | Entity / kho | shard tài khoản, `AccountDirectory` | thêm `provider_account.migrating_to`, SM-04 sửa |
| BE-M07, BE-M08 | Ghi chú | D03 R10 - R12 | D05 §4, §5.3, §8 |
| BE-U03 | Ghi chú | - | 15 instance PostgreSQL (D05 §2) |
| G08, G09 | Trạng thái | vật lý theo PQ-22 | Directory `PENDING` + lease (D05 §5.1), bố trí theo PQ-44 |
| INT-U03 | Entity / kho | - | `request_response` (Booking), `resp:*` (Search) |

## 11. Trade-off theo quality attributes

| Thuộc tính | Được | Mất |
|---|---|---|
| Performance | Search theo city, giữ phòng chỉ đụng 1 shard; cache 60 s; ES gánh phần khớp chữ | 15 instance tranh 2 vCPU; login miss thêm một lần đọc `global` |
| Scalability | Mỗi shard là datasource riêng, tách máy chỉ đổi cấu hình | Hiện cùng một VM nên **chưa** tách tải thật (mất luận điểm của PS1 bản đầu); 2 shard, một nước đông vẫn là hot shard |
| Availability | Lỗi một process chỉ ảnh hưởng một nước; ES và Redis có đường lùi | Máy 6 là điểm lỗi đơn; `global` chặn tạo mới của cả hai nước |
| Reliability | Ghi qua hai nơi có quy tắc bù trừ hoặc đối soát theo từng luồng. Booking cố định shard để tránh giữ phòng trùng khi gửi lại | Nhiều giao thức phải test; RPO bằng chu kỳ backup |
| Security | Credential riêng mỗi service, key Redis băm PII, ES không mở internet, backup private | Nhiều credential phải quản lý |
| Maintainability | Một kiểu vận hành, không runbook promote; một `SearchTermParser` cho cả hai engine | 15 migration Flyway, thêm Elasticsearch phải đồng bộ, thêm thư viện ICU4J |
| Extensibility | Nước **cư trú** mới: thêm dòng `country_shard_map`, dùng shard sẵn có. Bản sao đọc mới: thêm một consumer group, không sửa service nguồn | Nước **có chỗ ở** mới: thêm shard cho Catalogue, Search, Booking, index ES, consumer group, seed city, luật địa chỉ và sửa contract; đổi `country_shard_map` phải chạy SM-04 cho tài khoản bị đổi; bitmask đã dùng đủ 64 bit nên thêm giá trị lọc phải hạ trần term hoặc đổi bitmask |
| Usability | Provider Thái ghi tên bằng chữ Thái, khách tìm được bằng chữ Thái | Không tìm chéo giữa chữ Thái và phiên âm Latin; từ mượn có thể tách thành nhiều mảnh nên `matchScore` cao hơn số từ thật |

M1-P03 đòi 2 ưu và 2 hạn chế cho mỗi trong sáu thuộc tính (bảng trên là đầu vào cho D17, chưa đủ 2 + 2 ở mọi dòng): **resilience** = Availability + Reliability ở bảng trên; năm thuộc tính còn lại cùng tên. Usability chỉ để tham khảo.

## 12. Tác động tới các design sau

| Design | Việc |
|---|---|
| D06 | Group riêng mỗi shard cho projection, group chung theo service cho request/response; `parked_event`, DLT, full-state compact và quy trình dựng lại theo §6 (PQ-52); semantics idempotency với CP chờ PQ-53 |
| D07 | Redis Revocation khi lỗi, ACL Redis, TLS và user Elasticsearch, `503` khi `account_global` chết |
| D08 | Vẽ cylinder theo shard + `global`, 4 Redis, **Elasticsearch là container riêng** nối Search; relay, indexer, applier, `SearchTermParser` (ICU4J) là component, không vẽ thành container |
| D10, D11 | Repository theo shard; relay và reconciler trong BE component |
| D12 | Form provider, branch, phòng kiểm bộ chữ như §7.1 (Latin, Thái), gợi ý ghi cả tên Latin; hiển thị chữ Thái |
| S1-25 (branding) | Font có đủ chữ Việt và Thái, dấu Thái xếp chồng không bị cắt |
| D14 | Luồng login miss, đổi shard, tạo booking gửi lại, ES lỗi |
| D15 | Máy 6: 15 PostgreSQL + 4 Redis + ES; giới hạn RAM / CPU, `vm.max_map_count` cho ES, encoding `UTF8` và `lc_ctype` (§2.1, §7.2), pool ở §3, Flyway từng instance, thứ tự khởi động DB → Redis / ES → service |
| D17 | §9.3, §9.4, §11 |
| D18 | Tên phòng publish lên PMS có thể là chữ Thái (chuỗi UTF-8); báo Squad 10 để hiển thị đúng |
| PLAN-M2-01 GĐ5 | Đề xuất thêm hai drill: khôi phục một `*_global` từ backup cũ hơn shard (không mất account, booking); dừng Account giữa các bước SM-04 (login vẫn tới đúng một shard) |
| ERD v03 (PQ-38, PQ-46, PQ-54) | `account_directory` (`PENDING`, `lease_until`, `sso_subject`), `provider_account.migrating_to`, `shard_migration.new_country`, `lease_owner`, `lease_until`, trạng thái `ROLLING_BACK` và partial unique index (mỗi `provider_id` một lần chuyển chưa xong), shard cố định trong `booking_directory` (`request_fingerprint`, `touched_at`), `request_response`, `parked_event`, `branch_directory`, `room_directory_replica` ở Search, `name_normalized` (so sánh theo `COLLATE "C"`), `doc_version`, bản số s1, s4, s7 của Search; bỏ `description` khỏi `search_vector` |

## 13. Câu hỏi mở

Không ghi câu hỏi ở note này: xem PQ-46 → PQ-50 (PQ-51 về tên tiếng Thái đã chốt) trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|📋 Pending Questions]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06]] — giao thức messaging và khôi phục bản sao (PQ-52)
- [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|Data Storage Strategy Rationale]]
- [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale|Physical Shard Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Service Decomposition]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Data Model]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State machines SM-01 → SM-18]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity|PLAN-M2-01 Service Placement & Capacity]]
- [[design-rationales/geography-design-rationales/03-administrative-division-model#5. Quy tắc chọn shard|Geo Model §5]]
- [[knowledge/w8/02-data-management/02-database-per-service|Database per Service (W8)]]
