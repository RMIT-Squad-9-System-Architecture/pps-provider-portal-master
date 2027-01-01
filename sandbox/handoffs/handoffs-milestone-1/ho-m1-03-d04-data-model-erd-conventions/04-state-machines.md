---
id: HO-M1-03
tags: [handoff, milestone-1, state-machine, data-model, pps]
aliases: [D04 State Machines, State machines Provider Portal]
status: Draft
created: 2026-11-24
---
# 🔄 State machines của data model Provider Portal

> [!abstract] Tóm tắt
> 18 state machine (SM-01 → SM-18) cho mọi cột `status` / vòng đời trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw|ERD D04]]. Mỗi máy là **một bảng chuyển trạng thái**: từ trạng thái nào, sự kiện gì, điều kiện chặn (guard), sang trạng thái nào, hành động đi kèm trong cùng transaction của một instance, và **liên kết sang máy khác** mà bước đó kích hoạt (ví dụ duyệt booking → [[#SM-09 Escrow transaction|SM-09]] T2 → [[#SM-10 Payment operation|SM-10]] T1). Giá trị enum khớp đúng kiểu `ENUM(...)` trong ERD và `01-shared-types.md` của API contract. Trạng thái: **đề xuất, chờ team review**.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index|HO-M1-03]] · ← Prev [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions|ERD Conventions]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/01-d04-data-model-handoff|Handoff]]

## 📑 Mục lục

| # | State machine | Service | Bảng.cột |
|---|---|---|---|
| 0 | [[#0. Cách đọc và bản đồ liên kết]] | - | - |
| SM-01 | [[#SM-01 Provider account status]] | Account | `provider_account.status` |
| SM-02 | [[#SM-02 Account lock]] | Account | `account_lock` |
| SM-03 | [[#SM-03 Refresh token]] | Account | `refresh_token` (suy ra từ `revoked_at`, `replaced_by_id`, `expires_at`) |
| SM-04 | [[#SM-04 Shard migration]] | Account | `shard_migration.status` + `account_directory.status` |
| SM-05 | [[#SM-05 Branch room image lifecycle]] | Catalogue | `deleted_at`, bảng `archived_room_listing`, `room_directory.state` |
| SM-06 | [[#SM-06 Discount package]] | Catalogue | `discount_package.status` |
| SM-07 | [[#SM-07 Room night inventory]] | Booking | `room_night_inventory.held_quantity`, `confirmed_quantity` |
| SM-08 | [[#SM-08 Reservation status]] | Booking | `reservation.status` + `workflow_archive` |
| SM-09 | [[#SM-09 Escrow transaction]] | Booking | `escrow_transaction.status` |
| SM-10 | [[#SM-10 Payment operation]] | Booking | `payment_operation.status` |
| SM-11 | [[#SM-11 Funds status gửi CP]] | Booking | suy ra, gửi trong `rs.booking.outcome` |
| SM-12 | [[#SM-12 Rating request]] | Rating | `rating_request.status` |
| SM-13 | [[#SM-13 Event favorite schedule]] | Event Notification | `event_favorite_schedule.status` |
| SM-14 | [[#SM-14 PMS subscription]] | PMS Integration | `pms_subscription.status` |
| SM-15 | [[#SM-15 PMS subscription payment]] | PMS Integration | `pms_subscription_payment.status` |
| SM-16 | [[#SM-16 Shared room publication]] | PMS Integration | `shared_room_publication.status` |
| SM-17 | [[#SM-17 PMS forwarded booking]] | PMS Integration | `pms_forwarded_booking.status` |
| SM-18 | [[#SM-18 Outbox message]] | Mọi service | `outbox_message.status` |

## 0. Cách đọc và bản đồ liên kết

| Cột | Ý nghĩa |
|---|---|
| `#` | Mã bước, dùng khi tham chiếu chéo: `SM-08 T2` = bước T2 của máy SM-08 |
| Từ → Đến | Giá trị enum đúng như ERD; `[*]` = bản ghi chưa tồn tại / đã xóa |
| Sự kiện | Ai/cái gì gây ra: request REST qua Gateway, message Kafka, job định kỳ |
| Guard | Điều kiện phải đúng, sai thì từ chối và **không** đổi trạng thái |
| Hành động | Việc làm **trong cùng transaction** của **một instance** DB (kể cả ghi `outbox_message`). Việc ở instance khác (shard khác, `global`) không chung transaction: theo thứ tự và bù trừ ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5. Ghi dữ liệu qua nhiều instance\|D05 §5]] (PQ-44, 2026-11-25) |
| Kích hoạt | Máy khác đổi trạng thái do bước này (link tới bảng đích) |

Quy tắc chung cho mọi máy:

| # | Quy tắc | Lý do |
|---|---|---|
| Q1 | Mọi chuyển trạng thái dùng optimistic lock: `UPDATE ... SET status = :to, version = version + 1 WHERE id = :id AND status = :from AND version = :v`; 0 dòng bị sửa = có người đã đổi trước → trả `409` | Hai instance Booking (PP-BOOK-U01) xử lý cùng booking không ghi đè nhau |
| Q2 | Chuyển trạng thái cần báo service khác thì ghi `outbox_message` **cùng transaction, cùng instance** ([[#SM-18 Outbox message\|SM-18]]); không publish Kafka trực tiếp. Ngoại lệ cho request/response: bên gửi request ghi bản ghi chờ rồi gửi thẳng, bên trả lời gửi phản hồi sau commit, theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4.2. Ghi yêu cầu và gửi lại\|D06 §4.2]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4.6. Ghi kết quả và commit offset\|§4.6]] (📝 PQ-52; D10, D11 dùng) | Không mất event khi Kafka sập (D03 R13) |
| Q3 | Snapshot compact áp dụng cùng transaction tại shard đích khi `sourceVersion` mới hơn (group riêng mỗi shard). Event nghiệp vụ dùng `processed_message` cùng transaction với thay đổi; mutation kiểm khóa nghiệp vụ và kết quả terminal trước broker ack và commit offset. Request/response dùng group chung theo service (✅ PQ-52, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]]) | Điều kiện giao lại at least once |
| Q4 | Trạng thái kết thúc (terminal) không bao giờ quay lại; muốn làm lại thì tạo **bản ghi mới** (ví dụ gói PMS mới, payment operation mới) | Giữ lịch sử và tham chiếu (PP-MONEY-M03) |

```mermaid
flowchart LR
    SM17["SM-17 PMS forwarded booking"] -- "T1 gửi create request" --> SM08["SM-08 Reservation"]
    SM08 -- "giữ / xác nhận / nhả phòng" --> SM07["SM-07 Room night inventory"]
    SM08 -- "hủy / ngày check-in" --> SM09["SM-09 Escrow"]
    SM09 -- "mỗi lần chuyển tiền" --> SM10["SM-10 Payment operation"]
    SM10 -- "kết quả" --> SM09
    SM10 -- "map" --> SM11["SM-11 Funds status gửi CP"]
    SM08 -- "outcome" --> SM18["SM-18 Outbox"]
    SM08 -- "quyết định lễ tân" --> SM17
    SM15["SM-15 PMS payment"] -- "CAPTURED" --> SM14["SM-14 PMS subscription"]
    SM14 -- "ACTIVE / EXPIRED" --> SM16["SM-16 Shared room publication"]
    SM05["SM-05 Room lifecycle"] -- "archive" --> SM16
    SM07 -- "active_booking_count" --> SM05
    SM02["SM-02 Account lock"] --> SM01["SM-01 Provider account"]
    SM04["SM-04 Shard migration"] -.-> SM01
    SM13["SM-13 Event schedule"] --> SM18
    style SM08 fill:#6C3483,stroke:#4A235A,color:#ffffff
    style SM09 fill:#6C3483,stroke:#4A235A,color:#ffffff
    style SM10 fill:#6C3483,stroke:#4A235A,color:#ffffff
    style SM14 fill:#2E4053,stroke:#1B2631,color:#ffffff
    style SM18 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## SM-01 Provider account status

`provider_account.status` - `ENUM(PENDING_ACTIVATION, ACTIVE, LOCKED, DEACTIVATED)`. Requirement: PP-REG-S03, PP-REG-U02, PP-LOGIN-M02.

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]` | Đăng ký local (`POST /auth/register`) | Email/phone chưa có trong `account_directory` (PP-REG-S02); validate M01-M03 | `PENDING_ACTIVATION` | (1) Ghi `account_directory` `PENDING`; (2) ghi `provider_account` vào shard theo `country_shard_map`; (3) directory `ACTIVE` + outbox gửi email; worker tạo `activation_token` lúc gửi. Ba transaction, có lease và bù trừ (đề xuất D05 §5.1) | - |
| T2 | `[*]` | Đăng ký SSO Google xong form bổ sung | Subject chưa liên kết | `ACTIVE` | Như T1 nhưng directory mang thêm `sso_subject` (đề xuất D05 §5.1); `password_hash = NULL`, `account_type = SSO`, tạo `sso_identity`; không gửi email (PP-REG-U02) | - |
| T3 | `PENDING_ACTIVATION` | Bấm link kích hoạt | Token hash khớp, `used_at IS NULL`, chưa hết hạn | `ACTIVE` | `activation_token.used_at = now`, `activated_at = now` | - |
| T4 | `PENDING_ACTIVATION` | Xin gửi lại link | Token cũ hết hạn | `PENDING_ACTIVATION` | Tạo token mới; token cũ giữ để audit | - |
| T5 | `ACTIVE` | Lần login sai thứ 5 trong 60 s | Bộ đếm Redis `login:fail:{providerId}` (cửa sổ trượt 60 s, email + phone chung) `>= 5`; Redis lỗi thì đếm `login_attempt` | `LOCKED` | Tạo `account_lock` | [[#SM-02 Account lock\|SM-02]] T1 |
| T6 | `LOCKED` | Hết `locked_until` hoặc reset mật khẩu | - | `ACTIVE` | Đóng `account_lock` | [[#SM-02 Account lock\|SM-02]] T2/T3 |
| T7 | `ACTIVE` | Provider đóng tài khoản (đề xuất, ngoài SRS) | Không còn booking `PENDING_APPROVAL`/`CONFIRMED` tương lai | `DEACTIVATED` | Soft delete `deleted_at = now`; thu hồi mọi `refresh_token` | [[#SM-03 Refresh token\|SM-03]] T3 |

Login bằng mật khẩu chỉ cho phép khi `status = ACTIVE` và `account_type = LOCAL` (PP-REG-S03, PP-REG-U02).

## SM-02 Account lock

Bản ghi `account_lock`: đang khóa khi `released_at IS NULL`. `release_type` - `ENUM(AUTO_EXPIRY, PASSWORD_RESET)`.

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]` | Lần sai thứ 5 trong 60 s | `ZCARD login:fail:{providerId} >= 5` sau Lua script atomic (dự phòng khi Redis lỗi: `COUNT(login_attempt WHERE NOT succeeded AND attempted_at > now - 60 s) >= 5`) | Đang khóa | `locked_until = now + 15 phút` (chính sách khôi phục **đã chốt 2026-11-24**, [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#2b. R12 - R14: quyết định chốt từ D04 Pending Decisions\|Rationale R12]]); sau commit `DEL login:fail:{providerId}` | [[#SM-01 Provider account status\|SM-01]] T5 |
| T2 | Đang khóa | Login sau `locked_until` | `now >= locked_until` | Đã mở | `released_at = now`, `release_type = AUTO_EXPIRY` | [[#SM-01 Provider account status\|SM-01]] T6 |
| T3 | Đang khóa | Reset mật khẩu qua email | Token reset hợp lệ | Đã mở | `release_type = PASSWORD_RESET` | [[#SM-01 Provider account status\|SM-01]] T6 |

Bộ đếm (chốt 2026-11-24, [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#2a. R11 - Bộ đếm login sai bằng Redis|D04 Rationale R11]]): mỗi lần sai chạy một Lua script trên Token Revocation Store (`ZREMRANGEBYSCORE` bỏ mốc cũ hơn 60 s → `ZADD` → `ZCARD` → `PEXPIRE 60 s`); login đúng thì `DEL` key. Hai request sai song song cùng thấy `>= 5` thì chỉ một request chuyển được `ACTIVE` → `LOCKED` (Q1), nên chỉ có một `account_lock`. Mọi lần thử vẫn ghi `login_attempt` để audit.

Trong lúc khóa, login trả lỗi "account locked" khác với "sai thông tin" và khác "service không khả dụng" (PP-LOGIN-U06).

## SM-03 Refresh token

Trạng thái suy ra từ cột: `ACTIVE` (chưa thu hồi, chưa hết hạn, chưa thay), `ROTATED` (`replaced_by_id` có giá trị), `REVOKED` (`revoked_at` có giá trị), `EXPIRED` (`expires_at < now`). Requirement: PP-LOGIN-M03, PP-LOGIN-U02.

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]` | Login local/SSO thành công | - | `ACTIVE` | Tạo token, `family_id` mới; phát JWE access ngắn hạn | - |
| T2 | `ACTIVE` | `POST /auth/refresh` | Hash khớp, chưa hết hạn | `ROTATED` | Tạo token mới cùng `family_id`; `replaced_by_id` trỏ token mới (quan hệ tự tham chiếu trên ERD) | - |
| T3 | `ACTIVE` | Logout / đóng tài khoản | - | `REVOKED` | `revoked_at = now`; ghi `revoked:{jti}` của access token vào Token Revocation Store (Redis riêng, PP-LOGIN-M04); đề xuất D07 (PQ-61) ghi thêm `revoked:sid:{familyId}` ([[technical-documents/sdd/01-edge-security-resilience#7. Redis, Elasticsearch\|SDD §7]]) | - |
| T4 | `ROTATED` | Có người dùng lại token đã thay | Đề xuất D07 (PQ-61): token kế tiếp phát **quá 10 s**; trong 10 s trả `409 REFRESH_IN_PROGRESS`, không đổi trạng thái | `REVOKED` (cả family) | Thu hồi mọi token cùng `family_id` (phát hiện token bị đánh cắp) | - |
| T5 | `ACTIVE` | Quá `expires_at` | - | `EXPIRED` | Không cần ghi; job dọn dẹp xóa sau 30 ngày | - |

## SM-04 Shard migration

`shard_migration.status` - `ENUM(STARTED, COPIED, DIRECTORY_SWITCHED, SOURCE_PURGED, COMPLETED, FAILED, ROLLING_BACK, ROLLED_BACK)`; kèm `account_directory.status` - `ENUM(ACTIVE, MIGRATING)` (đề xuất thêm `PENDING`, dùng cho đăng ký). Requirement: PP-PROFILE-U01, PP-PROFILE-U02, PP-LOGIN-U03. Chạy trên **ba instance** (nguồn, đích, `account_global`); thứ tự, crash và rollback ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.2. Chuyển shard tài khoản (SM-04, PP-PROFILE-U02)|D05 §5.2]] (đề xuất, 2026-11-25).

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]` | Lưu hồ sơ đổi `country_of_residence` | Shard đích theo `country_shard_map` **khác** shard hiện tại (cùng shard thì chỉ update tại chỗ); **không có `shard_migration` chưa xong** của tài khoản; directory đang `ACTIVE` **và trỏ đúng shard nguồn** (sai thì từ chối `retryable`) | `STARTED` | `account_directory.status = MIGRATING` có điều kiện; chặn sửa hồ sơ khác trong lúc chuyển. Rồi ở nguồn: `provider_account.migrating_to = đích` và **commit** - **mọi ghi** vào shard của tài khoản khóa dòng `provider_account` trước và trả lỗi thử lại được; các trường mới khác được lưu cùng transaction đặt `migrating_to` | - |
| T2 | `STARTED` | Copy xong | Nguồn có `migrating_to = đích` (không thì không copy, chuyển T5); đúng `lease_owner`. Copy **mọi** bảng shard của tài khoản (`provider_account`, `provider_profile`, `sso_identity`, `activation_token`, `refresh_token`, `account_lock`, `login_attempt`) trong một transaction ở shard đích (`DELETE` dòng của `provider_id` rồi `INSERT`), chạy lại được; `STARTED` → `COPIED` có điều kiện (0 dòng thì dừng); ghi quốc gia mới; không mang `migrating_to`; `login_attempt` sinh `attempt_id` mới | `COPIED` | Directory vẫn trỏ nguồn; mọi ghi còn đóng băng | - |
| T3 | `COPIED` | Chuyển directory | - | `DIRECTORY_SWITCHED` | Một transaction ở `account_global`: `shard_migration` `COPIED` → `DIRECTORY_SWITCHED` có điều kiện (0 dòng thì dừng), `shard_id = đích`, `status = ACTIVE`, outbox `pp.account.provider-changed`; rồi xóa mọi `route:*` của tài khoản trong Redis | Login từ giờ tới shard đích · [[#SM-18 Outbox message\|SM-18]] T1 |
| T4 | `DIRECTORY_SWITCHED`, `FAILED` | Xóa ở nguồn | - | `SOURCE_PURGED` → `COMPLETED` | Kiểm directory đang trỏ shard đích và shard đích có account (không thì dừng, cảnh báo), rồi xóa bản ghi ở shard nguồn (outbox đã ghi ở T3) | - |
| T5 | `STARTED`, `COPIED`, `ROLLING_BACK` | Lỗi trước switch, job gặp `STARTED` mà nguồn chưa đóng băng, hoặc tiếp tục rollback | Đúng `migration_id`, chủ lease và directory `MIGRATING` ở nguồn | `ROLLING_BACK` → `ROLLED_BACK` | Đổi sang `ROLLING_BACK` trước; xóa bản dở ở đích, gỡ `migrating_to` ở nguồn. TX-G cuối đặt directory `ACTIVE` ở nguồn và `ROLLED_BACK` cùng lúc. Job gặp trạng thái terminal thì dừng | - |
| T6 | `DIRECTORY_SWITCHED` | Lỗi khi xóa nguồn | - | `FAILED` | Job thử lại **T4** (chờ tăng dần) tới khi xong; kẹt quá 1 h thì cảnh báo, người vận hành xử lý rồi cho chạy lại T4. Dữ liệu đúng nằm ở đích nên login, sửa hồ sơ cùng shard vẫn chạy, chỉ đổi sang shard khác bị từ chối | - |

## SM-05 Branch room image lifecycle

Hai mẫu xóa khác nhau, đúng theo requirement: **soft delete** (`deleted_at`) cho `branch`, `room_image`, `provider_account`; **archive table** cho `room_listing` (PP-ROOM-S04 bắt chuyển sang bảng riêng).

Bản sao `active_booking_count` có độ trễ. D11/D14 cần chốt giao thức với Booking để chặn giữ mới và kiểm booking active tại nguồn trước commit archive (✅ PQ-52, D03 R5).

| # | Bảng | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|---|
| T1 | `room_listing` | `[*]` | Tạo phòng | Branch thuộc provider, chưa xóa | Active | Ghi `room_directory` (`ACTIVE`) ở global **trước**, rồi transaction ở shard: phòng + outbox `pp.catalogue.listing-changed` (D05 §5.4) | Search, Booking (`room_replica`), PMS |
| T2 | `room_listing` | Active | Archive | Provider sở hữu; Booking đã chặn giữ mới và xác nhận không có booking active tại nguồn bằng `InventoryChanged` có `status=ARCHIVED` (giao thức ✅ PQ-52, luồng ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough#5. Archive phòng\|D20 §5]]) | Archived | Một transaction: `INSERT archived_room_listing` (giữ `room_id`, `listing_snapshot` gồm ảnh, tiện nghi và khóa của mọi ảnh, kể cả ảnh đã gỡ) + `DELETE room_listing` + outbox listing-changed `ARCHIVED`; applier của outbox đặt `room_directory.state = ARCHIVED` sau (D05 §5.4) | [[#SM-16 Shared room publication\|SM-16]] T4; Booking từ chối quote mới |
| T3 | `branch` | Active | Xóa branch | Không còn `room_listing` active | Deleted | `deleted_at = now` + outbox branch-changed `ARCHIVED`, một transaction; khóa dòng `branch` để không phòng nào được thêm vào cùng lúc; unique index chỉ trên dòng `deleted_at IS NULL` | Search ẩn chi nhánh và phòng của nó |
| T4 | `room_image` | Active | Xóa ảnh | Còn ≥ 1 ảnh khác | Deleted | `deleted_at = now`; object R2 giữ lại để `listing_snapshot` của archive vẫn tham chiếu được; outbox listing-changed với `imageObjectKeys` mới (R16) | - |
| T5 | `room_image` | `[*]` | Tải thêm ảnh | Provider sở hữu phòng; phòng đang Active và có **dưới 10 ảnh** chưa xóa (R16) | Active | Sau khi file đã lên R2, một transaction khóa dòng `room_listing`, đếm lại rồi `INSERT room_image` + outbox listing-changed với `imageObjectKeys` mới | Search, Booking, PMS; ảnh đầu tiên của phòng đang chia sẻ: [[#SM-16 Shared room publication\|SM-16]] T1 |

**Số ảnh của phòng (R16).** Phòng hiện cho khách có **ít nhất 1 và nhiều nhất 10 ảnh**; ảnh đầu theo `sort_order` là ảnh bìa. Không tải được ảnh thứ 11 (T5) và không xóa được ảnh cuối cùng (T4). Phòng vừa tạo có thể chưa có ảnh: khi đó Search không trả phòng cho khách và PMS Integration chưa đăng phòng ([[#SM-16 Shared room publication|SM-16]] T1). Bắt tải ảnh ngay lúc tạo phòng hay cho tải sau do thiết kế luồng ảnh (S2-35) quyết. Khớp contract squad (PP-API-04) và contract PMS §4.1. T5, T4 (outbox) và đoạn này thêm ngày 2026-11-30 (Tran Dinh Hai chốt), chờ Luong Chi Bach review.

## SM-06 Discount package

`discount_package.status` - `ENUM(ACTIVE, CANCELLED)`. Requirement: PP-DISCOUNT-S01, S02 (G06).

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]` | Lễ tân tạo gói | `0 < percent_off <= 100` | `ACTIVE` | - | - |
| T2 | `ACTIVE` | Gán gói cho phòng | Phòng cùng provider; gói còn `ACTIVE`, gán xong đọc lại global (D05 §5.4) | `ACTIVE` | `room_listing.discount_package_id = package_id`; outbox listing-changed | Booking cập nhật `room_replica.discount_policy` |
| T3 | `ACTIVE` | Hủy chương trình | - | `CANCELLED` | Ở global: `cancelled_at = now` + outbox; rồi fan-out từng shard, chạy lại được: mọi phòng đang gán → `discount_package_id = NULL`, outbox listing-changed cho từng phòng. Booking, Search ngừng giảm khi nhận listing-changed, trễ vài giây (D05 §5.4) | Quote mới không giảm giá; quote/booking cũ giữ giá trong `booking_quote.applied_discount` (snapshot) |

## SM-07 Room night inventory

Không có cột `status`; "trạng thái" là cặp bộ đếm của từng (`room_id`, `stay_date`). Guard chung: khóa hàng (`SELECT ... FOR UPDATE`) theo phòng và từng đêm, rồi kiểm `room_replica.quantity - held - confirmed >= quantity` (PP-BOOK-S02, contract availability rule).

| # | Sự kiện | Thay đổi mỗi đêm của kỳ ở | Gây bởi | Kích hoạt |
|---|---|---|---|---|
| T1 | Tạo booking | `held += quantity` | [[#SM-08 Reservation status\|SM-08]] T1 | Outbox `pp.booking.inventory-changed` → Search (`room_night_availability`), Catalogue (`active_booking_count`) |
| T2 | Duyệt | `held -= q`, `confirmed += q` | [[#SM-08 Reservation status\|SM-08]] T2 | như T1 |
| T3 | Hủy khi đang chờ | `held -= q` | [[#SM-08 Reservation status\|SM-08]] T3 | như T1 |
| T4 | Hủy khi đã xác nhận | `confirmed -= q` | [[#SM-08 Reservation status\|SM-08]] T4 | như T1 |

## SM-08 Reservation status

`reservation.status` - `ENUM(PENDING_APPROVAL, CONFIRMED, CANCELLED)` (`BookingStatus` của contract). `cancelled_by` - `ENUM(CUSTOMER, RECEPTIONIST)`. Requirement: PP-BOOK-S01, S02, PP-MONEY-S01, U01, PP-ROOM-M02.

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]` | `rs.booking.create.request` (CP) hoặc `pp.pms.booking-create.request` (PMS Integration) | Khóa nghiệp vụ và fingerprint khớp binding D05 §5.3 (✅ PQ-48, PQ-52); quote còn hạn hoặc `captured_at <= expires_at`; `quantity <= adults + children`; còn phòng | `PENDING_APPROVAL` | TX global đầu tiên ghi `booking_directory` và cố định shard. TX tại shard đó ghi `reservation`, `reservation_guest`, tồn kho, kết quả terminal và outbox. Retry khớp khóa đọc lại kết quả đã lưu với `correlationId` hiện tại. Xung đột payload hoặc shard không tạo hold. Trả qua `.response` tương ứng sau commit. Redis `booking:{id}:shard`; phòng giữ **không hết hạn**. Đối soát theo D05 §5.3 | [[#SM-07 Room night inventory\|SM-07]] T1 · [[#SM-09 Escrow transaction\|SM-09]] T1 (nếu `ESCROW`) |
| T2 | `PENDING_APPROVAL` | Lễ tân duyệt (PP FE qua Gateway) | Token của provider sở hữu `provider_id` (A13: lễ tân dùng tài khoản provider) | `CONFIRMED` | `decided_at = now`; outbox `rs.booking.outcome` `BOOKING_CONFIRMED` (funds `NONE`, escrow **vẫn `HELD`** - [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#R13 - Luật hủy booking dùng escrow\|R13]] phương án A); nguồn PMS thì outbox `pp.booking.status-changed` | [[#SM-07 Room night inventory\|SM-07]] T2 · [[#SM-17 PMS forwarded booking\|SM-17]] T3. Nếu `ESCROW` và hôm nay ≥ `check_in` (giờ branch): cùng transaction kích hoạt [[#SM-09 Escrow transaction\|SM-09]] T2 |
| T3 | `PENDING_APPROVAL` | Lễ tân hủy hoặc `rs.booking.cancel.request` của khách | Khách: `order_id` + `customer_id` khớp, hôm nay < `check_in` | `CANCELLED` | `cancelled_by`, `cancellation_reason`; outbox `BOOKING_CANCELLED` | [[#SM-07 Room night inventory\|SM-07]] T3 · [[#SM-09 Escrow transaction\|SM-09]] T4 · [[#SM-17 PMS forwarded booking\|SM-17]] T4 |
| T4 | `CONFIRMED` | Khách hủy trước `check_in`, hoặc lễ tân hủy | Khách: như T3 (hôm nay < `check_in`, escrow luôn còn `HELD` vì chưa tới ngày release). Lễ tân từ ngày `check_in` với `ESCROW`: escrow còn `HELD` / `FAILED` (PQ-37) - [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#R13 - Luật hủy booking dùng escrow\|R13]] | `CANCELLED` | như T3 | [[#SM-07 Room night inventory\|SM-07]] T4 · [[#SM-09 Escrow transaction\|SM-09]] T4 · [[#SM-17 PMS forwarded booking\|SM-17]] T4 |
| T6 | `CONFIRMED` | Khách hủy | Hôm nay ≥ `check_in` | `CONFIRMED` (không đổi) | Từ chối `422 CHECK_IN_REACHED` (lỗi đã có của PP-API-08); không nhả phòng | - |
| T7 | `CONFIRMED` | Lễ tân hủy (PP FE) | PQ-37: `ESCROW` và escrow `RELEASE_PENDING` / `RELEASED` (đã tới ngày check-in) | `CONFIRMED` (không đổi) | PP FE khóa nút "Hủy"; BE trả lỗi nội bộ `FUNDS_RELEASED`; không nhả phòng, không tạo `payment_operation` | [[#SM-09 Escrow transaction\|SM-09]] T8 |
| T5 | `CANCELLED` | Khách gửi lại yêu cầu hủy, hoặc `pp.pms.booking-cancel.request` cho booking đã hủy | Khách CP: cùng khách. Booking `PMS_PARTNER` (không có `customer_id`): `pms_booking_id` khớp | `CANCELLED` | Trả `Booking` đã lưu (idempotent, contract PP-API-08). Booking đối tác trả `pp.pms.booking-cancel.response` từ booking đã lưu, giữ nguyên `cancelled_by` (kể cả khi lễ tân hủy trước), không nhả phòng lần nữa, cũng khi đã qua `check_out` (contract PMS §5.3) | - |
| T8 | `PENDING_APPROVAL`, `CONFIRMED` | `pp.pms.booking-cancel.request` (khách squad đối tác hủy) | Booking `PMS_PARTNER` có `pms_booking_id` khớp; hôm nay (giờ branch) **chưa qua** `check_out` (D18-9). Luật hủy của khách là của squad thu tiền, nên không áp T6 | `CANCELLED` | `cancelled_by = CUSTOMER`, `cancellation_reason`; nhả phòng; không gọi PayPal; trả `pp.pms.booking-cancel.response` | [[#SM-07 Room night inventory\|SM-07]] T3 hoặc T4 · [[#SM-17 PMS forwarded booking\|SM-17]] T4 |
| T9 | `PENDING_APPROVAL`, `CONFIRMED` | `pp.pms.booking-cancel.request` | Hôm nay (giờ branch) đã qua `check_out` | (không đổi) | Từ chối `BOOKING_ENDED` (D18-9); không nhả phòng | - |

**Booking từ PMS (`OWNER_COLLECTED`, contract PMS phần 4 (bản 18/12), thay PQ-13):** T1 **dùng báo giá đã lưu** theo `quote_id` (D18-8): phòng, ngày và số phòng phải khớp báo giá; Booking tự hỏi PayPal và chỉ nhận khi khách đã trả đúng `total` trước `expires_at`. Booking ghi `reservation.quote_id`, `captured_at`, `reservation_guest` (không có `customer_id` và hạng thành viên). Không tạo escrow. T2 → T4 không gửi `rs.booking.outcome`, chỉ outbox `pp.booking.status-changed`; khi hủy hoặc từ chối, Booking tự hoàn tiền qua PayPal và báo ở `pp.booking.payment-outcome`. T7 không áp dụng. Khách đối tác hủy đi theo T8, T9.

Với booking `PMS_PARTNER`, lễ tân hủy đi theo T3, T4; khách đối tác hủy đi theo T8, T9. Booking commit kết quả và hiệu ứng rồi trả `pp.pms.booking-cancel.response`. Thay đổi trạng thái phát thêm `pp.booking.status-changed` qua outbox cho SM-17. T8, T9 và đoạn báo giá đối tác sửa ngày 2026-11-29 theo D18-8, D18-9 (Luong Chi Bach giao ERD, data model cho Tran Dinh Hai); chờ Bach review. T5 mở rộng cho booking đối tác ngày 2026-11-30, cùng chờ review.

**Archive quy trình (PP-ROOM-M02)** là trục độc lập với `status`: thêm dòng `workflow_archive` = ẩn khỏi danh sách quy trình active; xóa dòng = khôi phục. Đề xuất chỉ cho archive khi `status` là `CONFIRMED` hoặc `CANCELLED` để booking chờ duyệt không bị ẩn. Archive **không** đổi `status`, không nhả phòng, khác hủy booking và khác archive phòng ([[#SM-05 Branch room image lifecycle|SM-05]] T2).

## SM-09 Escrow transaction

`escrow_transaction.status` - `ENUM(HELD, RELEASE_PENDING, RELEASED, REFUND_PENDING, REFUNDED, FAILED)`. Chỉ có khi `reservation.payment_mode = ESCROW` (Ultimo, PP-MONEY-U01 thay thế luồng Medium).

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]` | [[#SM-08 Reservation status\|SM-08]] T1 | `payment_status = CAPTURED_HELD`, số tiền = quote `total` | `HELD` | Lưu `capture_reference` | - |
| T2 | `HELD` | Job release chạy đầu ngày `check_in` theo giờ branch (shard `vn` / `th`, đều UTC+7), hoặc [[#SM-08 Reservation status\|SM-08]] T2 khi lễ tân duyệt vào/sau ngày đó | Booking `CONFIRMED`; hôm nay ≥ `check_in` | `RELEASE_PENDING` | Tạo `payment_operation` `ESCROW_RELEASE` (khóa idempotent nên job chạy lại không release hai lần) | [[#SM-10 Payment operation\|SM-10]] T1 |
| T3 | `RELEASE_PENDING` | [[#SM-10 Payment operation\|SM-10]] `SUCCEEDED` | - | `RELEASED` | `settled_at = now` | [[#SM-11 Funds status gửi CP\|SM-11]] |
| T4 | `HELD` (SM-08 T3/T4) hoặc `FAILED` sau lần release lỗi (lễ tân hủy từ ngày check-in, PQ-37) | [[#SM-08 Reservation status\|SM-08]] T3/T4 | Tiền còn đang giữ: chưa `RELEASED`, không có release đang chạy | `REFUND_PENDING` | Tạo `payment_operation` `ESCROW_REFUND` | [[#SM-10 Payment operation\|SM-10]] T1 |
| T5 | `REFUND_PENDING` | [[#SM-10 Payment operation\|SM-10]] `SUCCEEDED` | - | `REFUNDED` | `settled_at = now` | [[#SM-11 Funds status gửi CP\|SM-11]] |
| T6 | `*_PENDING` | [[#SM-10 Payment operation\|SM-10]] `FAILED` | - | `FAILED` | Booking vẫn giữ `status` của nó; lễ tân thấy nút "Thử lại" | [[#SM-11 Funds status gửi CP\|SM-11]] |
| T7 | `FAILED` | Lễ tân thử lại | - | `RELEASE_PENDING` / `REFUND_PENDING` | Tạo `payment_operation` **mới** (Q4) | [[#SM-10 Payment operation\|SM-10]] T1 |
| T8 | `RELEASED` hoặc `RELEASE_PENDING` | [[#SM-08 Reservation status\|SM-08]] T7 (lễ tân hủy bị từ chối, PQ-37) | - | Không đổi | Không gọi PayPal; trả lỗi cho PP FE | - |

**Đã chốt 2026-11-24 ([[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#R13 - Luật hủy booking dùng escrow|Rationale R13]], phương án A theo CP C4, thay phương án B):** lễ tân duyệt thì tiền **vẫn giữ**; job release vào đầu ngày `check_in` (giờ branch), hoặc release ngay khi duyệt vào/sau ngày đó. Khách hủy trước check-in luôn được refund; từ check-in khách nhận `CHECK_IN_REACHED` như contract hiện có, nên **không thêm lỗi mới** cho CP. `RELEASED` là trạng thái cuối. Luật lễ tân hủy từ ngày check-in: chốt ở PQ-37 (CP P3) - tiền còn giữ thì refund, đã release thì PP FE khóa nút hủy.

```mermaid
stateDiagram-v2
    [*] --> HELD: CP capture, booking PENDING_APPROVAL
    HELD --> RELEASE_PENDING: Đầu ngày check-in, booking CONFIRMED
    RELEASE_PENDING --> RELEASED: PayPal thành công
    RELEASE_PENDING --> FAILED: PayPal lỗi
    FAILED --> RELEASE_PENDING: Lễ tân thử lại
    HELD --> REFUND_PENDING: Hủy trước ngày check-in
    FAILED --> REFUND_PENDING: Lễ tân hủy khi release lỗi (PQ-37)
    REFUND_PENDING --> REFUNDED
    REFUND_PENDING --> FAILED: Refund lỗi
    RELEASED --> [*]: Tiền đã về provider
    REFUNDED --> [*]
```

## SM-10 Payment operation

`payment_operation.status` - `ENUM(REQUESTED, SUCCEEDED, FAILED, UNKNOWN)`; `operation_type` - `ENUM(ESCROW_RELEASE, ESCROW_REFUND)`. Mẫu idempotency (D03 R14).

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]` | [[#SM-09 Escrow transaction\|SM-09]] T2/T4/T7 | - | `REQUESTED` | `idempotency_key = {bookingId}-{type}-{attempt}` (UK); ghi cùng transaction với quyết định của lễ tân hoặc của job release ngày check-in | Sau commit: gọi PayPal với header `PayPal-Request-Id` |
| T2 | `REQUESTED` | PayPal trả thành công | - | `SUCCEEDED` | `gateway_reference`, `completed_at`; outbox `FUNDS_UPDATED` | [[#SM-09 Escrow transaction\|SM-09]] T3/T5 |
| T3 | `REQUESTED` | PayPal trả lỗi nghiệp vụ | - | `FAILED` | `failure_reason` (PP-MONEY-M03) | [[#SM-09 Escrow transaction\|SM-09]] T6 |
| T4 | `REQUESTED` | Timeout / mất kết nối | - | `UNKNOWN` | `attempt_count += 1` | Job đối soát mỗi phút |
| T5 | `UNKNOWN` | Job gọi lại cùng khóa hoặc tra PayPal | - | `SUCCEEDED` / `FAILED` | như T2/T3 | như T2/T3 |
| T6 | `REQUESTED` | Circuit breaker `paypal` đang `OPEN` (fail fast) | - | `REQUESTED` (chưa gửi) | Không gọi PayPal; booking và escrow giữ trạng thái `*_PENDING` | Job đối soát gửi lại cùng `idempotency_key` khi breaker `HALF_OPEN` / `CLOSED` ([[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#R13a - Circuit breaker cho lời gọi PayPal (release / refund)\|R13a]]) |

Lỗi nghiệp vụ `4xx` của PayPal đi T3 và **không** tính vào breaker; timeout / IO / `5xx` / `429` mới tính (tránh ngắt mạch oan - [[knowledge/w8/04-circuit-breaker/03-pros-and-cons|W8 Circuit Breaker Pros & Cons]]).

## SM-11 Funds status gửi CP

Không lưu thành cột riêng; Booking tính khi tạo `BookingOutcome` (`FundsMovement`, `FundsStatus` của contract).

| Trạng thái nội bộ | `funds.movement` | `funds.status` |
|---|---|---|
| Không có `escrow_transaction` (mode `SIMULATED`) | `NONE` | `NOT_APPLICABLE` |
| `HELD` (chờ duyệt, hoặc đã duyệt nhưng chưa tới ngày check-in) | `NONE` | `NOT_APPLICABLE` |
| Operation `REQUESTED` hoặc `UNKNOWN` | `ESCROW_RELEASE` (gửi bằng outcome `FUNDS_UPDATED` vào ngày check-in) / `ESCROW_REFUND` (theo outcome hủy) | `PENDING` |
| Operation `SUCCEEDED` | như trên | `SUCCEEDED` |
| Operation `FAILED` | như trên | `FAILED` + `failureReason` |

## SM-12 Rating request

`rating_request.status` - `ENUM(PENDING, RETRYING, ANSWERED, FAILED)`. Requirement: PP-RATING-U01, U02.

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]` | Lễ tân mở trang rating | - | `PENDING` | Lưu request chờ với `correlation_id`, lịch và outbox `rs.rating.*.request` trước publish, phục hồi từ DB sau restart (✅ PQ-52) | [[#SM-18 Outbox message\|SM-18]] T1 |
| T2 | `PENDING` / `RETRYING` | Response thành công cùng `correlation_id` | Chưa xử lý (UK) | `ANSWERED` | Ghi `rating_stats_result` + bảng con / `review_snapshot` | - |
| T3 | `PENDING` / `RETRYING` | 10 s không có response hoặc nhận lỗi retryable | Còn lượt gửi | `RETRYING` | Gửi lại sau 2, 4, 8 s, cùng `correlation_id`, `messageId` mới, `retry_count += 1`; tổng danh nghĩa 54 s | - |
| T4 | `PENDING` / `RETRYING` | Hết lượt và hết chờ, hoặc lỗi terminal | - | `FAILED` | FE hiện lỗi và nút yêu cầu lại (tạo request mới). Response trùng, muộn sau khi đã đóng hoặc sai ID được ghi log và bỏ | - |

## SM-13 Event favorite schedule

`event_favorite_schedule.status` - `ENUM(SCHEDULED, AWAITING_TOP_PROVIDERS, PUBLISHED, SKIPPED_EVENT_ENDED, DEAD_LETTERED)`; `notify_rule` - `ENUM(IMMEDIATE, TWO_MONTHS_BEFORE)`. Requirement: PP-EVENT-U01, U02.

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]` | `rs.event.favorite` | `action = ADDED` và `favorite_id` chưa có (PK) | `SCHEDULED` | Sự kiện đang diễn ra hoặc bắt đầu trong ≤ 60 ngày → `IMMEDIATE`, `due_at = now`; còn lại → `TWO_MONTHS_BEFORE`, `due_at = start_date - 60 ngày` | - |
| T2 | `SCHEDULED` | Job tới `due_at` | `end_date >= hôm nay` | `AWAITING_TOP_PROVIDERS` | Lưu request chờ, `correlation_id` và deadline 10 s đề xuất, cùng outbox `pp.search.top-providers.request`. Job tiếp tục từ DB sau restart (PQ-52) | Search trả top 2 |
| T3 | `SCHEDULED` | Job tới `due_at` | `end_date < hôm nay` | `SKIPPED_EVENT_ENDED` | - | - |
| T4 | `AWAITING_TOP_PROVIDERS` | `pp.search.top-providers.response` thành công | `correlation_id` khớp request đang chờ, trong deadline và `end_date >= hôm nay` | `PUBLISHED` | Một transaction: `event_suggestion` (UK `favorite_id` → đúng một lần) + `suggested_provider` + outbox `rs.event.notification`; response trùng, muộn hoặc sai ID ghi log và bỏ | [[#SM-18 Outbox message\|SM-18]] T1 |
| T5 | `AWAITING_TOP_PROVIDERS` | Timeout hoặc lỗi retryable | `attempt_count < 3` và `end_date >= hôm nay` | `SCHEDULED` | `due_at = now + 1 phút`; đóng correlation cũ | - |
| T6 | `AWAITING_TOP_PROVIDERS` | Hết 3 lần tổng cộng hoặc lỗi terminal | `end_date >= hôm nay` | `DEAD_LETTERED` | Ghi outbox chuyển message gốc sang `rs.event.favorite.dlt` và cảnh báo | - |
| T7 | `AWAITING_TOP_PROVIDERS` | Job kiểm hạn hoặc xử lý response | `end_date < hôm nay` | `SKIPPED_EVENT_ENDED` | Đóng request chờ | - |
| T8 | `SCHEDULED`, `AWAITING_TOP_PROVIDERS`, `SKIPPED_EVENT_ENDED`, `DEAD_LETTERED` | `rs.event.favorite` | `action = ADDED`, `favorite_id` đã có và ngày sự kiện đổi | `SCHEDULED` | Thay `start_date`, `end_date`, `event_snapshot`, `search_link`; giữ `favorited_at`; tính lại `notify_rule`, `due_at` như T1 theo ngày mới; `correlation_id = NULL`, `attempt_count = 0` | - |
| T9 | `SCHEDULED`, `AWAITING_TOP_PROVIDERS`, `SKIPPED_EVENT_ENDED`, `DEAD_LETTERED` | `rs.event.favorite` | `action = REMOVED` | `[*]` | Xóa dòng, hủy lịch chưa publish | - |
| T10 | `PUBLISHED` | `rs.event.favorite` | `ADDED` hoặc `REMOVED` | `PUBLISHED` | Bỏ qua, chỉ ghi `processed_message`: mỗi favorite chỉ một thông báo | - |
| T11 | `DEAD_LETTERED` | Người vận hành chạy script phát lại ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §5.5) | `attempt_count = 3` (Search hỏng cả 3 lần) và `end_date >= hôm nay` theo giờ của thành phố | `SCHEDULED` | `due_at = now`, `correlation_id = NULL`, `attempt_count = 0` | T2 |

T11 thêm ngày 2026-12-30 (PQ-4502): script nằm ở `pps-deploy/scripts/replay-favorites.sh`, mặc định chỉ in danh sách, có `--confirm` mới đổi dữ liệu.

T8 → T10 thêm ngày 2026-11-30 theo contract 1.0.0 (CP-API-05, EXP-PP-11): `REMOVED` hủy thông báo chưa publish, `ADDED` gửi lại với ngày mới tính lại giờ publish, đã publish thì bỏ qua. Phát hiện khi rà E6 của squad data model (CP PR #126). Hai trường hợp không đổi trạng thái: `REMOVED` cho `favorite_id` chưa có, và `ADDED` gửi lại với ngày không đổi; cả hai chỉ ghi `processed_message`. Mỗi message có `messageId` mới nên inbox không chặn message gửi lại. T4 loại response Search của lịch cũ vì `correlation_id` không còn khớp. Cách hủy bằng xóa dòng và việc tính lại cả từ `SKIPPED_EVENT_ENDED`, `DEAD_LETTERED` do Tran Nhat Minh 2026-11-30 (PQ-66) chốt, xem [[design-rationales/integration-design-rationales/05-event-favorite-withdrawal-reschedule-rationale|Rationale tích hợp 05]].

## SM-14 PMS subscription

`pms_subscription.status` - `ENUM(PENDING_PAYMENT, ACTIVE, EXPIRED, CANCELLED)`. Requirement: PP-PMS-S01, S02.

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]` | Provider bấm mua gói | Provider **không có gói `PENDING_PAYMENT`** (D18-16), và: không có gói `ACTIVE` khác; **hoặc** gói đang hiệu lực còn 30 ngày hoặc ít hơn và chưa có gói nối tiếp (D18-3) | `PENDING_PAYMENT` | `annual_fee = 200.00 USD` | [[#SM-15 PMS subscription payment\|SM-15]] T1 |
| T1b | `PENDING_PAYMENT` | Provider bấm mua gói khi đã có gói đang chờ | - | `PENDING_PAYMENT` | Order đang chờ còn dùng được thì không tạo gói mới, không tạo order thứ hai (D18-16). Chưa có payment (lần gọi PayPal trước lỗi): tạo order cho chính gói này, khóa idempotency bằng `subscription_id`. Payment `APPROVED`: báo đang xử lý (`PAYMENT_PROCESSING`), quá 3 giờ 5 phút thì `PAYMENT_UNCONFIRMED`. Payment `CREATED` còn trong 3 giờ: hỏi PayPal; order chờ duyệt thì mở lại trang duyệt của `paypal_order_id` đã lưu, order đã duyệt hoặc đã thu thì đưa provider về trang PMS để capture; PayPal không nhận order đó được nữa thì đóng ([[#SM-15 PMS subscription payment\|SM-15]] T4) rồi tạo gói và order mới. Payment `CREATED` quá 3 giờ: xử lý như job, đã đóng thì tạo mới | Chưa có payment: [[#SM-15 PMS subscription payment\|SM-15]] T1 |
| T2 | `PENDING_PAYMENT` | [[#SM-15 PMS subscription payment\|SM-15]] `CAPTURED` | - | `ACTIVE` | Mua khi không còn gói đang hiệu lực: `valid_from = hôm nay`, `valid_to = hôm nay + 1 năm` (ngày mua được tính thêm). Gói nối tiếp (còn gói đang hiệu lực): `valid_from = valid_to` cũ + 1 ngày, `valid_to = valid_to` cũ + 1 năm (D18-3). "Hôm nay" theo UTC+7 | [[#SM-16 Shared room publication\|SM-16]] T1 cho phòng `shared_to_pms`. Gói nối tiếp: [[#SM-16 Shared room publication\|SM-16]] T3 gửi lại mọi phòng đang chia sẻ với `subscriptionValidTo` mới; phòng đã `WITHDRAWN` thì đi T1 |
| T3 | `PENDING_PAYMENT` | Payment `CANCELLED` / `FAILED` | - | `CANCELLED` | - | - |
| T4 | `ACTIVE` | Job **mỗi phút** (PQ-34, trước là hằng ngày); mọi thao tác liên nền tảng cũng tự kiểm `valid_to`, không chờ job | `valid_to < hôm nay` | `EXPIRED` | - | Provider **không** có gói nối tiếp: [[#SM-16 Shared room publication\|SM-16]] T4 cho mọi phòng; [[#SM-17 PMS forwarded booking\|SM-17]] từ chối booking **mới**. Có gói nối tiếp: giữ phòng, vẫn nhận booking mới (D18-3). Cả hai trường hợp: booking đã nhận xử lý tiếp tới khi xong (PQ-34) |
| T5 | `EXPIRED` | Gia hạn | - | (bản ghi mới) | Theo Q4: tạo subscription mới → T1 | - |

**Gói đang hiệu lực** là gói `ACTIVE` có hôm nay nằm trong `valid_from` → `valid_to`. **Gói nối tiếp** là gói đã trả tiền (`ACTIVE`) có `valid_from` sau hôm nay. Điều kiện "gói `ACTIVE`" ở SM-16 và SM-17 hiểu là gói đang hiệu lực. T5 dùng khi gói đã hết hạn rồi mới mua lại.

T1, T2, T4, hai định nghĩa trên và SM-16 T3 sửa ngày 2026-11-29 theo D18-3 (SM-16 T4 bổ sung ngày 2026-11-30, vì PR #105 sót dòng này); Luong Chi Bach (owner D04) nhờ Tran Dinh Hai sửa ngày 2026-11-29; chờ Bach review PR.

**Một gói chờ trả tiền mỗi provider (D18-16).** Trước đây T1 chỉ tính gói đã trả tiền, nên provider tạo được hai đơn và trả cả hai. Ràng buộc: unique index một phần trên `pms_subscription(provider_id)` khi `status = PENDING_PAYMENT` (field guide 05 §3.1); hai lần bấm cùng lúc thì lần ghi trùng đi T1b. Gói chờ rời `PENDING_PAYMENT` khi trả xong (T2) hoặc khi payment hủy hay lỗi (T3). Gói chờ chưa có order không khóa provider, vì T1b tạo order cho chính nó. T1, T1b và đoạn này sửa ngày 2026-11-30 (Tran Dinh Hai chốt), chờ Luong Chi Bach review.

Trang hồ sơ FE đọc `status`, `valid_from`, `valid_to` qua `/pms` (PP-PMS-S01).

## SM-15 PMS subscription payment

`pms_subscription_payment.status` - `ENUM(CREATED, APPROVED, CAPTURED, FAILED, CANCELLED)` (luồng PayPal Orders).

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]` | [[#SM-14 PMS subscription\|SM-14]] T1 | - | `CREATED` | Tạo PayPal order, lưu `paypal_order_id` (UK), `idempotency_key` = `subscription_id` | FE chuyển sang trang duyệt PayPal |
| T2 | `CREATED` | Sắp gọi capture (provider quay về từ PayPal, hoặc job mỗi phút thấy order đã duyệt), hoặc PayPal báo đang kiểm tiền | Gọi capture chỉ khi PayPal báo order đã duyệt và chưa quá 3 giờ; PayPal đang kiểm tiền thì ghi ở mọi tuổi order | `APPROVED` | Ghi **trước** khi gọi capture, để mất câu trả lời hay restart không bị đọc thành "chưa có gì xảy ra" | - |
| T2b | `APPROVED` | Lần capture đầu tiên không gửi được | Circuit breaker mở, hoặc PayPal từ chối khóa của service | `CREATED` | Trả `PAYMENT_UNAVAILABLE` | - |
| T3 | `APPROVED` (và `CREATED` nếu PayPal đã thu) | PayPal báo đã thu (trả lời capture, hoặc lần hỏi sau) | Đúng 200.00 USD | `CAPTURED` | `capture_id`, `captured_at`; cùng transaction kích hoạt gói | [[#SM-14 PMS subscription\|SM-14]] T2 |
| T4 | `CREATED` | Job mỗi phút, provider quay về từ PayPal, hoặc provider bấm mua lại | Quá 3 giờ mà PayPal trả lời là chưa thu (hoặc không còn biết order), hoặc PayPal không nhận order được nữa khi bấm mua lại | `CANCELLED` | `failure_reason` | [[#SM-14 PMS subscription\|SM-14]] T3 |
| T4b | `APPROVED` | Job mỗi phút, hoặc provider quay về | Quá 3 giờ 5 phút **và** PayPal xác nhận chưa thu | `CANCELLED` | `failure_reason` | [[#SM-14 PMS subscription\|SM-14]] T3 |
| T5 | `CREATED`, `APPROVED` | PayPal báo payment bị từ chối (`DECLINED`), hoặc từ chối lần capture **đầu tiên** | PayPal cũng cho thấy chưa có tiền | `FAILED` | `failure_reason` | [[#SM-14 PMS subscription\|SM-14]] T3 |

**Không đổi trạng thái:** provider bấm hủy trên trang PayPal (web chỉ báo provider đã rời PayPal, không nói gì về tiền; order chờ, bấm mua lại thì mở lại đúng order đó, quá 3 giờ thì T4); capture lại bị từ chối (lần đầu có thể còn đang chạy); PayPal không trả lời; PayPal không cho xem một order `APPROVED`; PayPal thu số tiền khác 200.00 USD (giữ `APPROVED`, ghi log lỗi); PayPal từ chối cho xem một order `CREATED` còn trong 3 giờ khi provider quay về hoặc job hỏi (trả `PAYMENT_UNAVAILABLE`, web hỏi lại). Riêng lúc bấm mua lại, order đó bị đóng và tạo order mới (T4): chưa từng capture nên không có tiền nào chạy.

**Order treo.** Order `APPROVED` quá 3 giờ 5 phút mà PayPal không cho kết quả cuối thì giữ nguyên: provider đọc được `PAYMENT_UNCONFIRMED` và không mua thêm được, job ghi log lỗi kèm mã order, người vận hành xem order trên PayPal rồi sửa tay (cách làm ở README của `pps-pms-integration-service`). Order PayPal còn đang kiểm tiền (`PENDING`) thì để nguyên, không sửa tay, vì PayPal vẫn có thể thu. Chỉ ghi "không thu tiền" khi biết chắc.

**Một thao tác một lúc.** Mọi bước có thể thu tiền hoặc đóng order đi qua một khóa theo `payment_id` và đọc lại dòng trước khi làm. Khóa nằm trong bộ nhớ, nên chỉ đúng khi PMS Integration chạy **một bản** (D15); tăng số bản thì phải đổi sang khóa trong database trước.

SM-14 T1b, T2 và SM-15 sửa ngày 2026-12-30 theo code S5-54 (`pps-pms-integration-service` PR #9, chưa merge); Tran Nhat Minh, chờ Luong Chi Bach (owner D04) review.

## SM-16 Shared room publication

`shared_room_publication.status` - `ENUM(PENDING_PUBLISH, PUBLISHED, PENDING_WITHDRAW, WITHDRAWN, FAILED)`. Requirement: PP-PMS-S02, BE-U09, Forum D02 §1b.

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]`, `WITHDRAWN` | listing-changed `shared_to_pms = true`, hoặc [[#SM-14 PMS subscription\|SM-14]] T2, hoặc provider-changed, branch-changed làm phòng còn chia sẻ đủ điều kiện đăng (D18-7) | Gói đang hiệu lực; đủ ba bản sao; phòng, provider và branch đều `ACTIVE`; phòng còn `shared_to_pms`; phòng có ít nhất 1 ảnh (R16) | `PENDING_PUBLISH` | `listing_snapshot` (không kèm rating, PQ-33 - chờ CP đồng ý); outbox `pms.listing.publish.request` (PQ-32, đề xuất) | [[#SM-18 Outbox message\|SM-18]] T1 |
| T2 | `PENDING_PUBLISH` | PMS xác nhận | Phản hồi thuộc request mới nhất của phòng (`listingVersion` bằng `listing_version`) | `PUBLISHED` | Lưu `pms_listing_id`, `published_at` | - |
| T3 | `PUBLISHED` | listing-changed (giá, số lượng...); provider-changed hoặc branch-changed của phòng đang chia sẻ (D18-7); hoặc [[#SM-14 PMS subscription\|SM-14]] T2 của gói nối tiếp | Gói đang hiệu lực; event nguồn phải mới hơn `source_version` của bản sao tương ứng (listing, provider, branch). Gói nối tiếp không cần event nguồn | `PENDING_PUBLISH` | Tăng `listing_version` rồi gửi bản cập nhật, để Shared PMS nhận cả khi phòng không đổi; khi do gói nối tiếp thì bản gửi mang `subscriptionValidTo` mới (D18-3) | - |
| T3b | `PENDING_PUBLISH` | Mọi sự kiện của T3 tới khi Shared PMS chưa trả lời | Như T3 | `PENDING_PUBLISH` | Cập nhật `listing_snapshot`, tăng `listing_version`, ghi outbox request mới; phản hồi của bản cũ bị bỏ | - |
| T4 | `PUBLISHED`, `PENDING_PUBLISH`, `FAILED` | Gói `EXPIRED` khi provider không có gói nối tiếp (D18-3), phòng archive, bỏ cờ chia sẻ, branch `ARCHIVED`, hoặc provider `DISABLED` / `DELETED` | - | `PENDING_WITHDRAW` | Outbox lệnh gỡ khỏi PMS (trong 1 lần chạy scheduler, 1 phút) | - |
| T5 | `PENDING_WITHDRAW` | PMS xác nhận | Phản hồi thuộc request mới nhất | `WITHDRAWN` | `withdrawn_at`. Lúc này phòng lại đủ điều kiện của T1 (ví dụ được chia sẻ lại trong lúc chờ gỡ) thì đi T1 ngay | - |
| T6 | `PENDING_*` | PMS từ chối / hết lần thử | Thuộc request mới nhất; phản hồi của bản cũ, kể cả `STALE_LISTING_VERSION`, bị bỏ | `FAILED` | Cảnh báo; job thử lại ghép lại `listing_snapshot` từ ba bản sao, tăng `listing_version`, rồi đưa về `PENDING_PUBLISH` hoặc `PENDING_WITHDRAW` theo điều kiện lúc thử | - |

**Nguồn của `listing_snapshot` (D18-7, đóng PQ-64).** PMS Integration ghép từ ba bản sao của mình: `listing_replica` (phòng đã bật chia sẻ), `provider_replica` và `branch_replica`. T1 do SM-14 T2 chỉ lấy phòng trong `listing_replica` còn `shared_to_pms`. Thiếu bản sao provider hoặc branch thì chưa gửi; khi event còn thiếu tới, T1 đăng phòng. Sửa ngày 2026-11-29, chờ review.

T1 (sự kiện provider, branch), T2, T3b, T4 (`FAILED`), T5, T6 bổ sung ngày 2026-11-30: trước đó phòng có thể không bao giờ được đăng khi dữ liệu provider, branch tới sau, và thay đổi trong lúc chờ Shared PMS có thể bị mất. Chờ Luong Chi Bach review.

## SM-17 PMS forwarded booking

`pms_forwarded_booking.status` dùng các trạng thái hiện có `RECEIVED, FORWARDED, CONFIRMED, CANCELLED, REJECTED`. Tên topic ngoài `pms.reservation.*` do PP đề xuất (PQ-32), chờ PMS contract hai squad (S1-16/D18). Theo D06, các lệnh quote/create/cancel đều có request/response nội bộ. Adapter đề xuất lưu request chờ trước khi gửi thẳng request nội bộ (outbox chỉ cho outcome), ghép response cùng `correlationId`, khôi phục từ DB sau restart (PQ-52/54). Hạn nội bộ ≤ 2 s với 1 s dành cho routing, queue và publish ở mỗi chặng ngoài 3 s. Lịch PMS đề xuất 3 + 1 + 3 = 7 s để lại 3 s trong ngân sách ngoài 10 s. Mọi chặng dùng deadline còn lại.

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]` | Create request từ PMS | Booking mới: chưa có dòng cho `pms_booking_id` và chưa qua `deadlineAt` (dung sai lệch đồng hồ 5 s, D18-17; trước là 2 s theo PQ-55); publication `PUBLISHED`; gói `ACTIVE` và `valid_to` chưa qua (PP-PMS-S02, PQ-34) | `RECEIVED` | Lưu `guest_snapshot` (`fullName`, `email`, `phone`, `countryCode`); request nội bộ chở đủ trường của contract §5.2, gồm `quoteId` và `capturedAt` (D18-8), ghi request chờ rồi gửi thẳng `pp.pms.booking-create.request` (Q2 ngoại lệ request/response, D06 §4.2; D11). Lặp lại tra request và kết quả đã lưu theo khóa nghiệp vụ có phạm vi (PQ-52) | [[#SM-08 Reservation status\|SM-08]] T1 (`source = PMS_PARTNER`) |
| T1b | `[*]` | Create request từ PMS | Guard sai cho booking mới chưa qua `deadlineAt` | `REJECTED` | Ghi dòng `REJECTED` và **commit rồi mới** trả lỗi cho PMS, kèm `error.details.keyClosed` = `true` (D18-20), vì lần gửi lại của khóa này sẽ nhận đúng lời từ chối đã lưu (T1d) | - |
| T1c | `[*]` | Create request từ PMS | Chưa có dòng cho `pms_booking_id` và đã qua `deadlineAt` | `CANCELLED` (`booking_id` `NULL`) | Không tạo booking. Ghi dòng khóa đã đóng như T8 (chỉ có khóa, `partner_squad_code`, `status`, `received_at`), **commit rồi mới** trả `BOOKING_NOT_FOUND` kèm `error.details.keyClosed` = `true` (D18-20) (`retryable` false) (D18-14). Ghi trùng khóa thì đọc lại dòng đã có và đi T1d | - |
| T1d | Trạng thái hiện có | Create request từ PMS với khóa đã có dòng (gửi lại) | Đã có dòng cho `pms_booking_id` | Giữ trạng thái | Không tạo booking thứ hai. Dòng `CANCELLED` không có `booking_id` (từ T1c hoặc T8): trả `BOOKING_NOT_FOUND` kèm `error.details.keyClosed` = `true` (D18-20). Dòng còn `RECEIVED`: xử lý như T7. Trạng thái khác: trả kết quả đã lưu | - |
| T2 | `RECEIVED` | `pp.pms.booking-create.response` thành công | `correlationId` khớp | `FORWARDED` | Lưu `booking_id` từ response và gửi response tương ứng lên PMS | - |
| T2b | `RECEIVED` | Create response terminal từ Booking | `correlationId` khớp và nghiệp vụ đã từ chối | `REJECTED` | Lưu kết quả, **commit rồi mới** gửi lỗi nghiệp vụ cho PMS, kèm `error.details.keyClosed` = `true` (D18-20) | - |
| T3 | `FORWARDED` | `pp.booking.status-changed` = `CONFIRMED` | Có liên kết `booking_id`; nếu event đến trước T2 thì park đến khi liên kết được ghi (✅ PQ-52) | `CONFIRMED` | Báo PMS | - |
| T4 | `FORWARDED`, `CONFIRMED` | `pp.booking.status-changed` = `CANCELLED` | Có liên kết `booking_id`; nếu event đến trước T2 thì park (✅ PQ-52) | `CANCELLED` | Báo PMS | - |
| T5 | Giữ trạng thái | Quote request từ PMS | Phòng được chia sẻ theo gói còn hiệu lực | Giữ trạng thái | Gửi `pp.pms.quote.request`; Booking tính giá, **lưu báo giá** (D18-8) và trả `pp.pms.quote.response`; PMS Integration không tạo dòng forwarded booking | - |
| T6 | `FORWARDED`, `CONFIRMED` | Cancel request từ PMS | Tra booking đã nhận và áp dụng [[#SM-08 Reservation status\|SM-08]] T8, T9; booking đã nhận vẫn được xử lý sau khi gói hết hạn (PQ-34) | Theo T4 khi có event | Gửi `pp.pms.booking-cancel.request`; nhận `pp.pms.booking-cancel.response` rồi trả kết quả cho PMS. `BOOKING_ENDED` thì giữ trạng thái và trả lỗi (D18-9) | [[#SM-08 Reservation status\|SM-08]] T8 (T9 thì từ chối) |
| T6c | `CANCELLED` (có `booking_id`) | Cancel request từ PMS | Dòng đã có booking và booking đã hủy (lễ tân hủy trước, hoặc PMS gửi lại lệnh hủy vì mất phản hồi) | Giữ `CANCELLED` | Gửi `pp.pms.booking-cancel.request` như T6; Booking trả booking đã lưu và PMS Integration chuyển kết quả đó cho PMS. Phải hỏi Booking vì bảng này không lưu `cancelled_by` | [[#SM-08 Reservation status\|SM-08]] T5 |
| T6b | `RECEIVED` | Cancel request từ PMS | Create của cùng `pms_booking_id` chưa có kết quả | Giữ `RECEIVED` | Trả `BOOKING_IN_PROGRESS` (`retryable` true); PMS gửi lại (D18-1) | - |
| T7 | Giữ trạng thái | Timeout/lỗi retryable hoặc response muộn | Đối chiếu request chờ và deadline | Giữ trạng thái | Nếu kênh ngoài hoạt động, trả lỗi retryable theo đề xuất; không đưa create sang `REJECTED` vì có thể Booking đã commit. Đối soát response muộn và trạng thái chưa xác định theo PQ-55 | - |
| T8 | `[*]` | Cancel request từ PMS | Chưa có dòng nào cho `pms_booking_id` | `CANCELLED` (`booking_id` `NULL`) | Ghi dòng chỉ có khóa, `partner_squad_code`, `status`, `received_at` (9 cột dữ liệu booking để `NULL`, ràng buộc `CHECK` ở field guide 05 §3.4); trả `BOOKING_NOT_FOUND` kèm `error.details.keyClosed` = `true` (D18-20). Create đến muộn rơi vào T1d (PQ-55) | - |
| T8b | `CANCELLED` (`booking_id` `NULL`), `REJECTED` | Cancel request từ PMS | Dòng không có booking: khóa đã đóng từ T1c hoặc T8, hoặc create đã bị từ chối (T1b, T2b) | Giữ trạng thái | Trả `BOOKING_NOT_FOUND` kèm `error.details.keyClosed` = `true` (D18-20) | - |

**Ghi trùng khóa.** Create và cancel đi trên hai topic khác nhau nên có thể được xử lý cùng lúc. Bước nào tạo dòng mới (T1, T1b, T1c, T8) mà ghi trùng `pms_booking_id` thì bỏ hiệu ứng của bước đó, đọc lại dòng đã có rồi xử lý theo trạng thái của dòng: create đi T1d; cancel đi T6, T6b, T6c hoặc T8b. Đoạn này và điều kiện SM-08 T5 viết rõ ngày 2026-11-30, chờ Luong Chi Bach review.

T1c, T1d, T6b, T8 và guard mới của T1 thêm ngày 2026-11-29 theo D18 (PQ-55, D18-1); Luong Chi Bach chọn cách lưu dòng T8 (9 cột cho `NULL` kèm `CHECK`) và nhờ Tran Dinh Hai sửa trong PR #100.

T1b (guard), T1c, T1d sửa và T8b thêm ngày 2026-11-30 theo D18-14 (Tran Dinh Hai chọn, trả lời điểm Squad 10 nêu ở `pms-master` PR #6): trước đó T1c không lưu gì, nên việc từ chối create đến muộn chỉ dựa vào `deadlineAt` và đồng hồ của máy xử lý. Chờ Luong Chi Bach review.

T6c thêm, T8b thêm `REJECTED` và SM-08 T5 mở rộng ngày 2026-11-30: contract PMS §5.3 đã quy định lệnh hủy cho booking đã hủy trả kết quả đã lưu, và khóa không có booking trả `BOOKING_NOT_FOUND`, nhưng state machine chưa có hai trường hợp này. Không có quyết định mới. Chờ Luong Chi Bach review.

D18-20 (Tran Dinh Hai 2026-12-01, chờ Luong Chi Bach review): mọi `BOOKING_NOT_FOUND` mà PMS Integration trả trên chặng PMS đều kèm `error.details.keyClosed` = `true`, vì dòng khóa đã có trước khi trả lời (T1c, T8 ghi dòng; T1d, T8b đọc dòng có sẵn). Booking Relay chỉ coi `BOOKING_NOT_FOUND` có cờ này là kết quả cuối (phần 3 của PMS contract, [`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11)). Không đổi bước chuyển hay bảng. Cờ cũng đi kèm mọi lời từ chối create (T1b, T2b, và T1d trả lại lời từ chối đã lưu): Booking Relay chỉ coi lời từ chối một **lần gửi lại** là kết quả cuối khi có cờ, vì lần gửi trước có thể vẫn đang commit (`pms-master` PR #11, commit `c8b51d9`). Lần gửi lại tới khi lần trước còn chạy thì gặp dòng `RECEIVED` và nhận câu trả lời thử lại (T7), không bao giờ là lời từ chối.

## SM-18 Outbox message

`outbox_message.status` - `ENUM(PENDING, PUBLISHED, FAILED)`. Có trong **từng instance** DB của mọi service (service có shard: `vn`, `th`, `global`); mỗi outbox một relay đang chạy, đích là Kafka, applier của `global`, email hoặc indexer Elasticsearch ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#6. Outbox và inbox|D05 §6]]).

| # | Từ | Sự kiện | Guard | Đến | Hành động | Kích hoạt |
|---|---|---|---|---|---|---|
| T1 | `[*]` | Bất kỳ bước nào ở trên cần báo ra ngoài | Cùng transaction với thay đổi nghiệp vụ | `PENDING` | `topic`, `message_key` (giữ thứ tự theo đối tượng), `payload` | - |
| T2 | `PENDING` | Relay gửi được, đích xác nhận (broker ack; với Elasticsearch là sau refresh và tăng phiên bản cache) | Topic compact theo PQ-52 (✅ 2026-11-30) chỉ gửi qua canonical publisher của topic/generation | `PUBLISHED` | `published_at = now`; đề xuất relay Kafka dùng `acks=all`, `enable.idempotence`; publisher compact fence instance cũ và giữ thứ tự append theo key | Consumer áp dụng full state theo version hoặc ghi `processed_message` cho event nghiệp vụ |
| T3 | `PENDING` | Broker sập | - | `PENDING` | `attempt_count += 1`, giữ outcome trong outbox nếu DB còn lành và thử lại với backoff tới khi broker sống (D03 R13) | - |
| T4 | `PENDING` | Lỗi không thể thử lại (payload không serialize) | - | `FAILED` | Cảnh báo, sửa tay | - |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06]] — giao thức request/response, replay và xử lý lỗi
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw|ERD D04]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions|ERD Design Conventions]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Service Decomposition]] (R13, R14)
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Data Model per Service Rationale]]
