---
tags: [sdd, technical-documents, data-storage, postgresql, redis, elasticsearch, sharding, pps]
aliases: [SDD Data Storage, SDD Lưu trữ dữ liệu, SDD D05]
status: approved
created: 2026-12-02
---
# 🗄️ SDD - Lưu trữ dữ liệu

> [!abstract] Tóm tắt
> Bảng tra cấu hình của D05: 15 PostgreSQL, 4 Redis, 1 Elasticsearch ở Máy 6, shard key và định tuyến, giao thức ghi qua nhiều instance, outbox, tìm kiếm `ALL` / `ANY`, cache, CPU, RAM, backup, ngưỡng vận hành. Bố trí kho chốt 2026-11-25 (PQ-22, PQ-44, PQ-119); giao thức, CPU và ngưỡng team PP duyệt 2026-11-30 (PQ-48, PQ-62); người dùng duyệt SDD này 2026-12-02 (PQ-49). Dòng 📝 là **ước tính chưa đo**, đo ở GĐ2; dòng không có nhãn là giá trị đã duyệt. Lý do và các phương án đã loại không lặp lại ở đây, xem rationale và walkthrough.

**Điều hướng:** [[technical-documents/sdd/00-index|🏠 SDD]] · [[technical-documents/devops/00-index|DevOps registry]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Walkthrough]] · [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|Rationale 06]]

> [!info] Nguồn chuẩn
> Walkthrough D05 là nguồn chuẩn về lưu trữ (AGENTS §6.4); tài liệu này là bản tra cứu. Đổi một giá trị thì sửa walkthrough, rationale 06 và sổ PQ trước, rồi mới sửa ở đây. ACL Redis và quyền Elasticsearch nằm ở [[technical-documents/sdd/01-edge-security-resilience#7. Redis, Elasticsearch|SDD Edge §7]], không chép lại.

## 1. Công nghệ và bố trí

| Thành phần | Công nghệ | Số lượng | Máy |
|---|---|---|---|
| Cơ sở dữ liệu | PostgreSQL, `UTF8`, `LC_COLLATE=C`, `LC_CTYPE=en_US.UTF-8` (D15 V2) | 15 instance, không hot standby | Máy 6 |
| Cache, kho thu hồi token | Redis (RESP) | 4 | Máy 6 |
| Chỉ mục tìm kiếm 🎁 | Elasticsearch, heap 512 MB, 1 node | 1 | Máy 6 |
| Ảnh | Cloudflare R2, public-read | 2 bucket | Ngoài GCP |
| Backup | R2 private `pp-db-backups`, bucket lock | 1 | Ngoài GCP |
| Migration | Flyway, một user riêng mỗi instance | - | Chạy lúc deploy |

Máy 6 là `e2-standard-2` (2 vCPU, 8 GB, asia-southeast1). Mọi DB, Redis, Elasticsearch ở máy này (PQ-44, PQ-119). Mỗi DB là một datasource riêng nên chuyển một shard sang máy khác chỉ đổi cấu hình. Tên datasource, port, biến môi trường là **đề xuất**, khai báo ở DevOps registry trước GĐ3 theo mẫu D15 V3 (`PP_DB_<DATASOURCE>_*`, `PP_REDIS_<STORE>_*`, `PP_SEARCH_ES_*`).

## 2. Kho dữ liệu

### 2.1. PostgreSQL

| Service | Instance (port Máy 6) | Nội dung |
|---|---|---|
| Account | `account_vn` 5411 · `account_th` 5412 · `account_global` 5413 | Shard: tài khoản, hồ sơ, token. Global: `account_directory`, `country_shard_map`, `shard_migration` |
| Catalogue | `catalogue_vn` 5414 · `catalogue_th` 5415 · `catalogue_global` 5416 | Shard: `branch`, `room_listing`, ảnh, tiện nghi, archive, `country`, `city`. Global: `room_directory`, `discount_package`, `branch_directory` |
| Search | `search_vn` 5417 · `search_th` 5418 · `search_global` 5419 | Shard: `*_search_doc`, tồn kho theo đêm, rating snapshot. Global: `provider_shard_directory`, `room_directory_replica` |
| Booking | `booking_vn` 5420 · `booking_th` 5421 · `booking_global` 5422 | Shard: `reservation` (Primary Resource), tồn kho, quote, escrow, bản sao đọc. Global: `booking_directory`, `room_directory_replica` |
| Rating | `rating` 5423 | Không shard |
| Event Notification | `event_notification` 5424 | Không shard |
| PMS Integration | `pms_integration` 5425 | Không shard; thêm `provider_replica`, `branch_replica`, `listing_replica` (D18-7) |

Quy tắc chung:

| Quy tắc | Giá trị |
|---|---|
| Credential | Mỗi service một user ứng dụng chỉ có quyền trên DB của mình, một user migration; service khác không có credential (BE-U03) |
| Bảng mọi instance đều có | `outbox_message`, `processed_message` (§6) |
| Pool (HikariCP) 📝 | Riêng cho từng datasource: shard 5 kết nối, `global` 3; `max_connections = 30` mỗi instance |
| Timeout 📝 | `transaction_timeout` 5 s; `lock_timeout` 3 s; `statement_timeout` 2 s cho truy vấn tìm kiếm |
| Giảm CPU 📝 | `max_parallel_workers_per_gather = 0`, `jit = off`, `autovacuum_max_workers = 1`, `shared_buffers` 64 MB; `pg_dump` chạy lần lượt |

### 2.2. Redis, Elasticsearch, R2

| Kho | Chủ | Port | `maxmemory-policy` | Ghi chú |
|---|---|---|---|---|
| Token Revocation Store | Account (Gateway chỉ đọc `revoked:*`) | 6381 | `noeviction`, AOF | Chi tiết ở SDD Edge §7 |
| Account Routing Cache | Account | 6382 | `volatile-lru` | Định tuyến login |
| Search Cache | Search | 6383 | `volatile-lru` | Trang kết quả, phiên bản city |
| Booking Routing Cache | Booking | 6384 | `volatile-lru` | Ánh xạ `bookingId`, `roomId` → shard |
| Elasticsearch | Search | 9200 (HTTPS) | - | Index `pp-rooms-vn`, `pp-rooms-th`; chỉ dữ liệu dẫn xuất, dựng lại được, không cần backup |
| R2 `pp-room-images`, `pp-provider-logos` | Catalogue, Account | S3 API | - | Mỗi service một access key; **không** dùng làm nơi backup (public-read) |

Cache định tuyến không phải xác thực: mật khẩu vẫn kiểm ở shard (PP-LOGIN-U04).

## 3. Shard key và định tuyến

| Service | Shard key | Quy tắc | Đổi được |
|---|---|---|---|
| Account | `country_of_residence` | Tra `country_shard_map` | Có, SM-04 (§4.2) |
| Catalogue, Search, Booking | `country_code` của branch | `VN` → `vn`, `TH` → `th` | Không |
| Rating, Event Notification, PMS Integration | Không shard | - | - |

| Request mang | Service | Nguồn shard | Khi cache miss | Không thấy |
|---|---|---|---|---|
| Email, phone (login) | Account | `route:email:*`, `route:phone:*` | `account_directory` | Sai thông tin đăng nhập |
| Google `sub` | Account | `route:sso:*` | `account_directory.sso_subject` | Sang đăng ký SSO |
| `providerId` trong token | Account | `route:provider:*` | `account_directory` | 401 |
| `cityCode` | Search, Catalogue | 2 ký tự đầu | Không cần | 400 `UNKNOWN_CITY` |
| `providerId` | Search | `provider:{id}:shards` | `provider_shard_directory` | 404 |
| `providerId` hoặc `customerId` (danh sách booking, PP-API-10) | Booking | Cả hai shard song song | - | Danh sách rỗng |
| `roomId` (quote, tạo booking) | Booking | `room:{id}:shard` | `room_directory_replica` | Quote 404 `ROOM_NOT_FOUND`; tạo booking `BOOKING_UNAVAILABLE` `retryable` |
| `bookingId` | Booking | `booking:{id}:shard` | `booking_directory` | 404 |
| `roomId` | Catalogue | `room_directory` (không cache) | - | 404 |
| `roomId` (PP-API-05) | Search | `room:{id}:shard` | `room_directory_replica` | 404 |
| `branchId` | Catalogue | `branch_directory` | - | 404 |

- Một shard lỗi khi fan-out thì trả lỗi `retryable`, **không** trả kết quả thiếu.
- Cache trỏ sai (shard báo không có dòng, hoặc dòng có `migrating_to`): đọc lại directory **đúng một lần** rồi mới báo lỗi; không thử shard còn lại (PQ-26).
- `account_global` mất mà route còn trong Redis thì đăng nhập bình thường; miss thì `503`, không trả "sai mật khẩu", không cộng bộ đếm khóa, không dò hai shard.

## 4. Giao thức ghi qua nhiều instance

Không có transaction chung giữa hai instance. **TX-S** là transaction ở shard, **TX-G** ở global. Bước đầy đủ và bảng điểm lỗi ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5. Ghi dữ liệu qua nhiều instance|D05 §5]]; ở đây chỉ giữ tham số và luật bắt buộc. Team PP duyệt G1 → G11 ngày 2026-11-30 (PQ-48).

### 4.1. Đăng ký (`account_directory`)

| Mục | Giá trị |
|---|---|
| Thứ tự | TX-G `INSERT PENDING` → TX-S ghi tài khoản + outbox → TX-G `PENDING` sang `ACTIVE` + outbox email kích hoạt |
| Cột thêm | `account_directory.status` thêm `PENDING`; `lease_until TIMESTAMPTZ NULL`; `sso_subject VARCHAR(255) NULL UNIQUE` |
| Lease | 60 s; `transaction_timeout` 5 s nhỏ hơn lease nên job không chạy khi TX-S còn dở |
| Trùng | UK email, phone, `sso_subject` → `409` |
| Lỗi chắc chắn trước commit | Xóa dòng directory (bù trừ) |
| Mất kết nối đúng lúc commit | **Không xóa**; job lease tra shard theo `provider_id` |
| Job lease | Shard có account → `ACTIVE`; không có → xóa có điều kiện (`PENDING AND lease_until < now`); shard không tới được → không làm gì |
| Email kích hoạt | Gửi sau finalize từ outbox `account_global`; token sinh lúc gửi, lưu **hash** ở shard; gửi lại thì sinh token mới |
| Token kích hoạt, refresh | Mang `providerId` (phần định tuyến, không phải bí mật) |
| Dựng lại directory từ shard | Account đã kích hoạt, cũ hơn 10 phút, thiếu dòng directory; `PENDING_ACTIVATION` quá 24 h thì xóa |
| Sau khôi phục `account_global` | Reconciler chạy chế độ **chỉ dựng lại** tới khi sạch rồi mới bật job xóa |
| Đổi định danh (PP-PROFILE-S01) | Directory là nguồn: TX-G + outbox → applier cập nhật shard → `DEL` route cũ; chưa cho sửa **email** đăng nhập |

### 4.2. Chuyển shard tài khoản (SM-04, PP-PROFILE-U02)

| Mục | Giá trị |
|---|---|
| Cột thêm | `provider_account.migrating_to VARCHAR(8) NULL`; `shard_migration.new_country CHAR(2)`; mỗi lần chuyển một `migration_id` |
| Chặn chuyển lần hai | Partial unique index trên `provider_id` với `status` khác `COMPLETED`, `ROLLED_BACK` |
| Khóa | Advisory lock theo `provider_id` ở `account_global`; lease trên dòng migration |
| Bảy bước | (1) TX-G `ACTIVE` → `MIGRATING` + `STARTED` · (2) đóng băng nguồn bằng `migrating_to` · (3) xóa rồi chép sang đích trong **một** TX · (4) `COPIED` · (5) bật công tắc: `DIRECTORY_SWITCHED`, `shard_id` mới, outbox `pp.account.provider-changed` · (6) `DEL route:*` · (7) kiểm đích có account rồi xóa nguồn → `SOURCE_PURGED` → `COMPLETED` |
| Mọi ghi vào shard nguồn | Khóa dòng `provider_account` trước; `migrating_to` có giá trị thì từ chối `retryable` |
| Rollback | Chỉ trước bước 5 (T5); trạng thái `ROLLING_BACK` giữ chỗ trong partial unique index |

### 4.3. Tạo booking và gửi lại

| Mục | Giá trị |
|---|---|
| Khóa nghiệp vụ | Nguồn đã xác thực + thao tác + `orderId` (CP) hoặc `pmsBookingId` (PMS) |
| `bookingId` | UUIDv5 từ khóa nghiệp vụ trong namespace của nguồn và thao tác |
| `request_fingerprint` | Trường quyết định hiệu ứng (kể cả phòng); bỏ `correlationId`, `messageId`, attempt, thời điểm gửi |
| Cố định shard | TX-G `INSERT ... ON CONFLICT DO NOTHING` vào `booking_directory` (`shard_id`, `request_fingerprint`, `touched_at`); TX-S chỉ bắt đầu sau khi TX-G commit và request khớp |
| Cùng khóa, cùng fingerprint | Dùng shard trong directory, kể cả cache trỏ khác; đã có kết quả terminal thì bọc lại với correlation hiện tại |
| Cùng khóa, khác nội dung | Từ chối xung đột, giữ shard và fingerprint cũ, không tạo hold |
| `request_response` | Lưu ≥ 24 h (contract §7, §8); ghi cùng commit với hiệu ứng |
| Timeout TX-S 📝 | 7 s khi deadline cho phép, ngắn hơn nếu D06 còn ít thời gian |
| Giữ phòng | **Một transaction trong một shard**: tồn kho, `room_replica`, `reservation`, escrow của một branch cùng shard |
| Lỗi sau TX-G, trước TX-S | Giữ dòng directory, đánh dấu cần đối soát, không xóa |
| `booking_global` khôi phục từ backup cũ | Chặn tạo mới trong phạm vi chưa xác minh tới khi dựng lại đúng shard và fingerprint từ các shard |

### 4.4. Luồng khác

| Luồng | Thứ tự | Bù trừ |
|---|---|---|
| Bảng dẫn xuất ở global (`provider_shard_directory`, `room_directory_replica`, `room_directory.state`) | TX-S ghi bản sao + outbox → applier của chính service cập nhật global | Outbox thử lại; applier bỏ event có `source_version` cũ |
| Tạo phòng | TX-G `room_directory` → TX-S `room_listing` + outbox | Reconciler kiểm shard trước khi xóa dòng mồ côi |
| Tạo branch | TX-G `branch_directory` → TX-S `branch` | như trên |
| Archive phòng (SM-05 T2) | TX-S chuyển bảng + outbox → applier đặt `room_directory.state = ARCHIVED` | Directory chỉ là gợi ý; sai thì đọc bảng còn lại trong cùng shard |
| Gói giảm giá (SM-06) | `discount_package` (global) là nguồn; hủy: TX-G `CANCELLED` + outbox → fan-out từng shard | Sweep định kỳ; Booking, Search ngừng giảm trễ vài giây |
| `country`, `city` | Flyway chạy trên từng shard, idempotent | So checksum lúc khởi động, lệch thì không nhận traffic |
| Job escrow, đối soát PayPal | Chạy riêng từng shard | Advisory lock theo shard |

## 5. Tìm kiếm

### 5.1. Hai chế độ của PP-API-02

| | `ALL` (PP-SEARCH-S01) | `ANY` (PP-SEARCH-M01 🎁) |
|---|---|---|
| Ngữ nghĩa | `q` là chuỗi con của tên provider, khớp `q` **và** mọi bộ lọc | `q` tách term, term và bộ lọc nối **OR**, xếp theo số khớp |
| Engine | PostgreSQL, `pg_trgm` trên `name_normalized` | Elasticsearch khớp chữ + PostgreSQL lọc, xếp hạng; lùi về B1 |
| `matchScore` | 0 | Số term khớp + số giá trị lọc khớp |
| Shard | Một shard theo `cityCode` (PP-SEARCH-U01) | như trái; index ES cũng tách theo nước |

Giảng viên xác nhận dùng Elasticsearch cho FTS ([[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts|CL-02]]). PostgreSQL giữ dữ liệu gốc; Elasticsearch không quyết định tính sẵn sàng.

### 5.2. Chữ và chuẩn hóa tên

| Mục | Giá trị |
|---|---|
| Bộ chữ nhận | Latin, Thái, số, dấu câu, ký hiệu, khoảng trắng; phải có ít nhất một chữ cái hoặc số. FE và BE cùng kiểm |
| `name_normalized` | Search tính khi nhận event, `q` đi qua **cùng hàm**: (1) bỏ ký tự rộng 0 (U+200B → U+200D, U+2060, U+FEFF), NFD, bỏ dấu kết hợp U+0300 → U+036F, NFC; (2) viết thường, `đ` → `d`, `ø` → `o`, `ł` → `l`, `ı` → `i`, `ß` → `ss`, `æ` → `ae`; (3) chuẩn hóa U+0E4D, U+0E32, U+0E33, số Thái → `0-9`; (4) gộp khoảng trắng |
| `fts_text` | Từ `name_normalized`, thay chuỗi ngoài `[a-z0-9]` bằng một khoảng trắng, enum ghi liền |
| Không được | Bỏ mọi dấu kết hợp `\p{M}` (làm hỏng `บ้าน`); phiên âm giữa Latin và Thái |
| Tách từ Thái | **Chỉ tách `q`** bằng ICU4J `BreakIterator`, khớp từng từ dạng chuỗi con trên `name_normalized`; tên không bị tách. Bỏ mảnh dưới 2 ký tự sau khi bỏ U+0E47 → U+0E4E |
| Term | Tối đa **50** term, bỏ trùng; Latin khớp cụm dài nhất trước theo từ điển đồng nghĩa của contract |
| Sắp xếp | `matchScore` giảm → rating giảm (`NULLS LAST`) → `name_normalized COLLATE "C"` → `provider_id` |

### 5.3. `ANY` qua Elasticsearch, và B1

| Mục | Giá trị |
|---|---|
| Document ES theo phòng | Tên phòng, loại phòng, tiện nghi, tên và loại provider, `city_code`, `provider_id`; **không** có `description`; trường `names` kiểu `wildcard` cho term Thái; analyzer tách khoảng trắng trên `fts_text`, không fuzzy, không stemming |
| Tính điểm | PostgreSQL nhận `(room_id, term_mask)`, thêm bit cho giá trị lọc khớp; mặt nạ `BIT(64)` (50 term + 14 giá trị lọc); `matchScore = bit_count(bit_or(mask))` theo provider |
| Provider chỉ khớp bộ lọc | Vẫn có kết quả (phép **hợp** ở PostgreSQL) |
| Số ứng viên vượt 📝 2,000 | Chuyển B1, **không cắt** danh sách |
| B1 | `plainto_tsquery('simple', term)` trên `search_vector` (xây từ `fts_text`, bỏ `description`) cho term Latin; `LIKE '%term%'` trên `name_normalized` (`gin_trgm_ops`) cho term Thái; cùng danh sách term và phép tính điểm |
| Đếm điểm | Mỗi **giá trị** lọc một điểm là cách hiểu của PP; CP không phản đối (PQ-47 đóng 2026-12-02) |
| Phân trang | Keyset; `nextCursor` = base64 (khóa cuối + hash tiêu chí + chữ ký); hash khác → 400 `INVALID_CURSOR`; engine không nằm trong cursor |
| Đồng bộ | TX-S cập nhật `*_search_doc` + tăng `room_search_doc.doc_version` + outbox → indexer **đọc lại PostgreSQL**, ghi ES `external_gte`; không còn dòng thì xóa document; ghi `refresh=wait_for` rồi mới đánh dấu `PUBLISHED`; tồn kho **không** vào ES |
| Dựng lại | Xóa index, quét `room_search_doc`; trong lúc dựng dùng B1 |
| Top 2 provider (PP-EVENT-S02), PP-API-03 → 05 | PostgreSQL, không dùng ES |

Timeout 📝: ES 400 ms + chờ chỗ 50 ms · chờ chỗ B1 1 s · directory 500 ms · truy vấn shard 2 s · `lock_timeout` 3 s; tổng dưới 7 s, nằm trong 10 s chờ của contract.

### 5.4. Ngưỡng chuyển ES → B1 (G12, PQ-62; số 📝 hiệu chỉnh ở GĐ2)

| Mức | Khi nào | Làm gì | Phạm vi |
|---|---|---|---|
| 1. Từng request | Lỗi kết nối, 4xx / 5xx, quá 400 ms, `timed_out`, `_shards.failed > 0`, hết chỗ bulkhead ES, ứng viên > 2,000 | Request đó chạy B1 | Một request |
| 2. Tạm (Resilience4j) | Trong 20 lần gọi gần nhất (tối thiểu 10): ≥ 50% lỗi hoặc ≥ 50% chậm hơn 200 ms | Breaker mở 30 s; sau đó 5 request thử, từ 3 request lỗi hoặc chậm thì mở lại | Một Search instance |
| 3. Hẳn `SLOW` | Breaker `OPEN` 3 lần trong 10 phút, hoặc ≥ 20% lần gọi chậm hơn 200 ms trong mỗi phút của 5 phút liên tiếp (mỗi phút ≥ 10 lần) | Không gọi ES nữa | Cả hai Search instance |
| 3. Hẳn `STALE` | Dòng outbox indexer cũ nhất > 45 s (mỗi instance kiểm 10 s một lần) | Ghi cờ, tăng `ver` mọi city của shard | Một shard |
| 3. Hẳn `REBUILD`, `MANUAL` | Đang dựng lại index; người vận hành bật | như trên | Theo shard |

| Mục | Giá trị |
|---|---|
| Gọi ES | `timeout = 300ms`, `allow_partial_search_results = false`; `timed_out` luôn coi là lỗi; client đóng kết nối sau 400 ms |
| Bulkhead ES | 4 lần gọi cùng lúc mỗi instance, chờ chỗ tối đa 50 ms |
| Tham số Resilience4j | Đặt tường minh (mặc định không bao giờ kích hoạt với timeout 400 ms) |
| Cờ | Bảng `search_engine_flag` (`reason`, `set_at`, `cleared_at`) ở `search_vn`, `search_th`; còn lý do chưa gỡ thì còn B1; mỗi instance đọc 10 s một lần; lúc khởi động hoặc không đọc được quá 30 s thì coi như có cờ |
| `REBUILD` | Ghi cờ, chờ 60 s cho cả hai instance thấy rồi mới xóa index |
| B1 cùng lúc | Trần bulkhead tìm kiếm trừ 1: 3 → B1 2, hạ còn 2 → B1 1; chờ tối đa 1 s rồi `SEARCH_UNAVAILABLE` (503, `retryable`) |
| B1 chậm | p95 > 1 s trong 5 phút → cảnh báo; **không** cắt term hay kết quả |

| Cờ | Gỡ khi | Ai gỡ |
|---|---|---|
| `SLOW` | Giữ ≥ 15 phút, 20 lần thử liên tiếp dưới 100 ms (30 s một lần, truy vấn mẫu Latin + Thái), không shard nào có `STALE` | Job của Search (advisory lock) |
| `SLOW` lần hai trong 60 phút | Không tự gỡ, ghi thêm `MANUAL` | Người vận hành |
| `STALE` | Dòng outbox cũ nhất dưới 10 s trong 2 phút | Instance kiểm outbox |
| `REBUILD` | Dựng xong, số document bằng số dòng `room_search_doc`, không có `STALE` | Job dựng lại |
| `MANUAL` | Đã xử lý nguyên nhân; gỡ thì gỡ luôn `SLOW` | Người vận hành |

Hiệu chỉnh ở GĐ2: ngưỡng chậm = 4 x p95 đo được của ES khi khỏe, trong khoảng 100 → 300 ms. Mọi ngưỡng là cấu hình, không viết cứng trong code.

## 6. Outbox, inbox, consumer

| Mục | Giá trị |
|---|---|
| Vị trí | `outbox_message`, `processed_message` ở từng instance; TX nghiệp vụ và outbox luôn cùng instance |
| Relay | Một relay chạy cho mỗi outbox (advisory lock phiên); instance kia tiếp quản khi kết nối giữ lock đứt; là component trong service, không phải container |
| Thứ tự | Theo `message_key`; topic compact có một canonical publisher mỗi topic hoặc generation, `transactional.id` ổn định, consumer `read_committed` (PQ-52); không append snapshot cũ sau snapshot mới |
| Consumer nội bộ (applier, email, indexer) | Đọc cùng outbox, đích không phải Kafka; chỉ đánh dấu `PUBLISHED` khi đích xác nhận |
| Consumer group | Mỗi shard một group `pp-<service>-<shard>`, ghi inbox ở chính shard; request/response dùng group chung mỗi service. Shard lỗi thì pause partition, thử lại vô hạn với backoff |
| `pp.account.provider-changed` | Luôn upsert vào **mọi** shard (Search `provider_search_doc`, Booking `provider_replica`) |
| Cha chưa tới | Ghi `parked_event` cùng TX-S rồi ack, không chặn partition; quá hạn thì sang `<topic>.dlt` |
| `branch_count` | Đặt theo giá trị shard tính được, không cộng trừ |
| Message trùng | Có trong `processed_message` thì bỏ qua thay đổi DB **nhưng vẫn tăng phiên bản cache** rồi mới ack |
| Topic full-state `compact` | `pp.account.provider-changed`, `pp.catalogue.branch-changed`, `pp.catalogue.listing-changed`, `pp.booking.inventory-changed`, `pp.rating.summary-updated`; `pp.booking.status-changed` giữ theo thời gian (`delete`) |
| Dựng lại bản sao đọc | Dừng group, dựng projection trống, phát lại tới watermark, đối soát key, số lượng, phiên bản rồi mới cắt chuyển; chạy ở chế độ chỉ cập nhật projection |

Catalog message: [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka Catalog]]. Quota và ACL Kafka: SDD Edge §8.

## 7. Cache và phiên bản theo city

| Key | Redis | TTL | Vô hiệu hóa | Redis lỗi |
|---|---|---|---|---|
| `search:{cityCode}:{ver}:{hash}` | Search Cache | 60 s | Tăng `ver:{cityCode}` | Đọc DB |
| `provider-view:{providerId}:{ver}:{hash}` | Search Cache | 60 s | Tăng `ver:provider:{id}` | Đọc DB |
| `ver:{cityCode}`, `ver:provider:{id}` | Search Cache | Không TTL | - | Bỏ qua cache |
| `provider:{id}:shards`, `room:{id}:shard` | Search Cache | 24 h | `DEL` khi applier đổi directory | Đọc `search_global` |
| `resp:{correlationId}` | Search Cache | 24 h | - | Tính lại (chỉ đọc) |
| `route:email:{h}`, `route:phone:{h}`, `route:provider:{id}`, `route:sso:{h}` | Account Routing | 24 h | `DEL` khi đổi định danh, SM-04 bước 6 | Đọc `account_global` |
| `booking:{id}:shard`, `room:{id}:shard` | Booking Routing | 24 h | Không cần (bất biến) | Đọc `booking_global` |
| `revoked:*`, `login:fail:{providerId}` | Token Revocation Store | Theo SDD Edge §7 | - | Lỗi thì `503` (D07 E1); `login:fail` đọc `login_attempt` |

- `h` = HMAC-SHA256 để key không lộ email, phone (BE-M05).
- Khởi tạo `ver` bằng Lua `SET NX` mốc thời gian rồi `INCR`, để mất key cũng không dùng lại số cũ.
- Người đọc lấy `ver` **trước** khi truy vấn.

| Event | Phiên bản tăng | Số lần |
|---|---|---|
| `listing-changed`, `branch-changed` | `ver` của city (đổi city thì cả cũ và mới) + `ver:provider` | 2 (sau commit, sau refresh ES) |
| `inventory-changed` | `ver` của city (tra qua `branch_search_doc`) + `ver:provider` | 1 |
| `provider-changed` | Mọi city của provider, tính ở từng shard + `ver:provider` | 2 |
| `rating.summary-updated` | như trên | 1 |

Hạn chế: Redis lỗi đúng lúc `INCR` thì trang cũ sống tối đa 60 s, vẫn trong cam kết 60 s của `pp-provided/01`. Chặn overbooking là việc của Booking (D03 R5), không phải của cache. Danh sách city (PP-API-01) nằm trong bộ nhớ Catalogue 24 h.

## 8. Tài nguyên Máy 6

### 8.1. RAM 📝

| Thành phần | Tính | Ước tính |
|---|---|---|
| PostgreSQL | 15 x 0.3 GB | 4.5 GB |
| Redis | 4 x 0.1 GB | 0.4 GB |
| Elasticsearch | heap 512 MB trong container 1 GB | 1.0 GB |
| OS + Docker | - | 0.7 GB |
| **Tổng** | | **~6.6 / 8 GB** |

Đo vượt 7 GB thì hạ `shared_buffers`, hạ pool, rồi mới tính đổi loại máy. Gộp instance là hạ mức, phải hỏi người dùng (AGENTS §3b.3).

### 8.2. CPU 📝 (cách tính duyệt 2026-11-30, PQ-62)

Công thức: CPU (vCPU) = phần nền + Σ (thao tác mỗi giây x ms CPU mỗi thao tác) / 1000. Phần nền 0.30 vCPU (0.21 → 0.48). Hai vCPU của E2 là hai luồng của một core.

| Thao tác | ms CPU cơ sở (thấp → cao) |
|---|---|
| Search `ALL` | 6 (3 → 15) |
| Search `ANY` qua ES | 13 (6 → 32) |
| Search `ANY` qua B1 | 14 (6 → 40) |
| Tạo booking | 12 (6 → 30) |
| Đổi phòng, giá | 12 (6 → 30) |
| Event của CP | 9 (5 → 20) |
| Đăng nhập | 2.5 (1.5 → 6) |
| Request FE provider | 2 (1 → 5) |

| Kịch bản | Cơ sở | Cao |
|---|---|---|
| Demo (5 search/s, cache hit 50%) | 0.35 vCPU (18%) | 0.61 (31%) |
| Trần contract (search 50, booking 10, event 5 mỗi giây; cache hit 0%) | 1.00 (50%) | 2.21 (**111%**) |
| Trần contract, mọi `ANY` qua B1 | 1.03 (51%) | 2.41 (121%) |

- **Không ghi 50 search/s là cam kết** trước khi đo ở GĐ2; report và D17 nêu cả mức cao. Giữ CPU dưới 70% thì search tối đa khoảng 91/s (cơ sở) hoặc 16/s (cao).
- Elasticsearch cùng máy nên **không** giảm tổng CPU; chuyển sang B1 cũng không cứu được máy nghẽn CPU.
- Pool cho tối đa khoảng 106 kết nối trên 2 vCPU: **không tăng pool để chữa chậm**.
- Quota Kafka tính theo byte không chặn được 50 search/s; số worker và bulkhead của service mới là giới hạn thật (việc rà D07 là #4f).

| Container | `cpus` | `cpu_shares` |
|---|---|---|
| `booking_*` (3), `account_*` (3) | 1.0 | 1024 |
| 4 Redis | 0.5 | 1024 |
| `search_*` (3) | 1.0 | 512 |
| `catalogue_*` (3), `rating`, `event_notification`, `pms_integration` | 1.0 | 512 |
| Elasticsearch | 1.0 (`node.processors: 1`, thread pool search 2 luồng) | 256 |

Tổng `cpus` lớn hơn 2 nên trần không phải phần dành riêng; `cpu_shares` chỉ có tác dụng khi thiếu CPU. Nếu đo vượt 70% ở demo hoặc 85% ở trần contract: giảm CPU như §2.1, hạ bulkhead Search, rồi mới tính chuyển Elasticsearch sang máy khác (phải hỏi người dùng).

## 9. Sẵn sàng, backup, ngưỡng vận hành

### 9.1. Khi một thành phần mất

| Mất | Còn chạy | Dừng |
|---|---|---|
| `<service>_vn` hoặc `_th` | Nước kia, mọi service khác | Đọc, ghi nước đó của service đó; CP nhận lỗi `retryable` |
| `<service>_global` | Request đã có shard key hoặc ID còn trong Redis | **Tạo mới ở cả hai nước** của service đó; cache miss trả lỗi |
| Redis định tuyến, Search Cache | Mọi thứ, chậm hơn | - |
| Token Revocation Store | Bộ đếm login có đường dự phòng | Kiểm thu hồi: `503` (D07 E1) |
| Elasticsearch | `ALL`, `ANY` qua B1 | `ANY` vượt giới hạn B1 nhận `SEARCH_UNAVAILABLE` `retryable` |
| Máy 6 | FE tĩnh, Gateway trả `503` có kiểm soát | **Toàn bộ PP**, kể cả B1 |
| Máy 1 hoặc Máy 2 | Mọi DB; Account, Booking, Search còn instance ở máy kia | Service 1 instance nằm trên máy đó |

### 9.2. Sự cố và khôi phục

| Sự cố | Phát hiện | Khôi phục | Mất dữ liệu |
|---|---|---|---|
| Container PostgreSQL chết | `pg_isready` | Docker `restart: always`, WAL tự phục hồi | Không (đã commit) |
| Máy 6 khởi động lại | Healthcheck service | Container tự lên, volume còn; service có `depends_on` và thử kết nối lại | Không |
| Hỏng, mất đĩa Máy 6 | VM không lên | M2 **không có quy trình dựng lại Máy 6** (D15 V11): PP dừng, API cần dữ liệu trả `503` kèm `Retry-After`; backup R2 ngoài GCP được giữ | Tới bản `pg_dump` đêm gần nhất (RPO tới 24 giờ) |
| Xóa nhầm dữ liệu | Người dùng báo | `pg_dump` vào DB phụ, chép lại dòng cần | như trên |

Backup (D15 V1, PQ-50): `pg_dump` từng instance mỗi đêm vào bucket R2 private `pp-db-backups`, bucket lock, lifecycle 8 ngày, cảnh báo khi bản mới nhất quá 26 giờ, snapshot đĩa trước demo. Job hằng ngày của Account Service xóa `login_attempt` cũ hơn 90 ngày và dòng outbox `PUBLISHED` cũ hơn 7 ngày, giữ `PENDING` và `FAILED` (Tran Nhat Minh 2026-12-25; D04 R11). Job tìm dòng qua index theo thời gian để mỗi lô nằm trong `statement_timeout` 1 s.

### 9.3. Ngưỡng vận hành 📝 (PQ-62)

Cloud Monitoring cảnh báo, Cloud Logging giữ log (D15 V4). Hàng `Tự động` do service tự xử lý; hàng `Tay` do người vận hành.

| Đo | Vàng | Đỏ | Khi đỏ | Cách |
|---|---|---|---|---|
| CPU Máy 6 | > 70% / 5 phút | > 85% / 5 phút | Dừng dựng lại index, `pg_dump`; hạ bulkhead Search; rồi §8.2 | Tay |
| RAM Máy 6 | > 6.8 GB | > 7 GB | §8.1 | Tay |
| Đĩa Máy 6 | > 70% | > 85% | Dọn log, backup cũ; ES không ghi được thì `STALE` tự chuyển B1 | Tay + tự động |
| p95 truy vấn search trên shard | > 500 ms | > 1 s / 5 phút | Hạ bulkhead 3 → 2 | Tay |
| HikariCP chờ kết nối | > 0 trong 30 s | Có request hết giờ chờ | Trả lỗi `retryable`, không tăng pool | Tự động |
| Search Cache, 2 Redis định tuyến | Lệnh > 20 ms | 50% của 20 lệnh gần nhất lỗi hoặc > 50 ms | Bỏ qua cache 10 s rồi đọc DB | Tự động |
| Dòng outbox cũ nhất (relay Kafka) | > 10 s | > 60 s | Cảnh báo, không bỏ message | Tay |

Thứ tự nhường khi quá tải: việc nền, `ANY`, `ALL`; Booking và Account giữ sau cùng.

## 10. Truy vết requirement

| ID | Kho | Mục |
|---|---|---|
| BE-U02 | Outbox từng instance | §6 |
| BE-U03 | 15 PostgreSQL, credential riêng mỗi service | §2.1 |
| BE-M05 | Key Redis băm PII | §7 |
| BE-M07 | `reservation` ở `booking_vn` / `booking_th`, `booking_directory` | §3, §4.3 |
| BE-M08 | 4 Redis, phiên bản city | §7 |
| PP-REG-S01, S02, S04, U01, U02, U03 | `account_directory`, shard theo `country_shard_map` | §3, §4.1 |
| PP-REG-S03 | `activation_token` ở shard, email sau finalize | §4.1 |
| PP-LOGIN-S01, U01, U03, U04 | Directory + Account Routing Cache | §3, §7 |
| PP-LOGIN-U02, M02, M03, M04 | `refresh_token` ở shard, Token Revocation Store, `login_attempt` | §4.1, §7 |
| PP-PROFILE-S01, U01, U02 | Shard tài khoản, SM-04 | §4.1, §4.2 |
| PP-PROFILE-M01, PP-ROOM-S05 | R2 | §2.2 |
| PP-ROOM-S01 → S04, S06, M01 | `catalogue_*`, `room_directory`, archive | §4.4 |
| PP-SEARCH-S01 → S03, M02, U01 | `search_*`, `pg_trgm`, keyset, một shard theo `cityCode` | §3, §5 |
| PP-SEARCH-M01 🎁 | Elasticsearch + B1, ICU4J, ngưỡng chuyển engine | §5 |
| PP-BOOK-S01, S02, U01 | `booking_*`, hai instance service | §4.3, §9 |
| PP-DISCOUNT-S01, S02; PP-MONEY-U01 🎁, S01, M03 | `discount_package`, `escrow_transaction`, `payment_operation` | §4.4 |
| PP-EVENT-S02, U01 🎁 | Search top 2 provider | §5.3 |
| PP-RATING-S01, M01, U01, U02 | `rating`; snapshot ở `search_*` | §2.1 |
| PP-PMS-S01, S02 | `pms_integration` | §2.1 |
| INT-U02, INT-U03 | `request_response`, `resp:{correlationId}` | §4.3, §7 |

Các ID không tạo yêu cầu riêng về kho (PP-REG-M01 → M03, PP-LOGIN-M01, U06, PP-EVENT-S01) xem D07, D09; ID đã bị Ultimo thay thế theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix|ma trận D01]].

## 11. Điều chưa chốt

| Điều | Trạng thái |
|---|---|
| Cột, bảng mới (`account_directory.status/lease_until/sso_subject`, `migrating_to`, `new_country`, `branch_directory`, `parked_event`, `doc_version`, `search_engine_flag`, `request_fingerprint`) | ✅ Duyệt (PQ-46, 2026-12-02); **chưa vẽ** vào ERD v0.2.1, Bách vẽ ở AGENTS §6.3 #13. Field guide giữ nhãn "chưa có trên ERD v0.2.1" tới lúc vẽ |
| Cách CP đếm `matchScore` (mỗi giá trị lọc một điểm), mã `BOOKING_UNAVAILABLE` cho quote, tên chữ Thái | ✅ PQ-47 đóng 2026-12-02: CP không phản đối; contract 1.0.0 không đổi, bảng lỗi quote không thêm `BOOKING_UNAVAILABLE` |
| Semantics attempt hết hạn, kết quả create chưa xác định, ACL Kafka với CP | ✅ PQ-53 đóng 2026-12-02 (người dùng duyệt); quota, ACL ✅ K75; lookup theo `orderId` và deadline cho `rs.booking.*` PP duyệt, CP đồng ý chữ contract 2026-12-03 (người dùng xác nhận; contract 1.0.0 chưa thấy sửa) |
| Port, pool, timeout, RAM, CPU, ngưỡng ES → B1, ngưỡng vận hành | 📝 Ước tính; đo ở GĐ2 theo PLAN-M2-01 và thay số ở D05 §3.2, §7.8 |
| `login_attempt` giữ 90 ngày | ✅ Tran Nhat Minh 2026-12-25 (D04 R11) |

## 🔗 Liên kết kiến thức
- [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|Rationale 06 - Data Storage Strategy]]
- [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale|Rationale 04 - Physical Shard]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|PLAN-M1-02 Pending Questions]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge, Security & Resilience]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka Catalog]]
- [[technical-documents/devops/00-index|DevOps registry]]
- [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment]]
