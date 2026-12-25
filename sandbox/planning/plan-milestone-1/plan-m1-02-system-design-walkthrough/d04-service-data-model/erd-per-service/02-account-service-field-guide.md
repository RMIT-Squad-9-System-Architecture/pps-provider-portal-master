---
id: PLAN-M1-02
design: D04
tags: [planning, milestone-1, design-walkthrough, data-model, erd, field-guide, pps]
aliases: [D04 Field Guide Account Service, Giải thích trường Account Service]
status: Draft
created: 2026-11-24
---
# 📖 D04 - Field Guide 02 - Account Service

> [!abstract] Tóm tắt
> Giải thích **mục đích từng trường** của view [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/02-account-service-erd-v02.excalidraw|Account Service ERD]]. Account Service giữ **danh tính provider**: đăng ký (form và Google SSO), kích hoạt, đăng nhập, khóa khi sai 5 lần, refresh token, hồ sơ công khai và **chuyển shard** khi đổi quốc gia cư trú. Dữ liệu chia shard `vn` / `th` theo `country_of_residence`; ba bảng global (`account_directory`, `country_shard_map`, `shard_migration`) lo định tuyến và email duy nhất toàn subsystem. Khóa và kiểu dữ liệu sinh từ cùng nguồn với file Excalidraw (draft v0.2) nên khớp từng cột; phần "Mục đích" và "Requirement / ghi chú" là diễn giải của nhóm, **đề xuất, chờ team review**. Nhãn 🎁 = phục vụ bonus feature theo [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]] · View: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/02-account-service-erd-v02.excalidraw|Account Service ERD]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-field-guide|Legend + Common Tables fields]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide|Catalogue Service fields]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Tổng quan bảng trong view]] |
| 2 | [[#2. Sơ đồ]] |
| 3 | [[#3. Giải thích từng bảng]] |
| 4 | [[#4. Quan hệ]] |
| 5 | [[#5. Stub và store ngoài database]] |

## 1. Tổng quan bảng trong view

Account DB: PostgreSQL. Shards vn, th by country_of_residence (via country_shard_map) + global schema. Owner of provider identity and public profile.

**Sửa 2026-11-25 (PQ-44):** `account_vn`, `account_th`, `account_global` là **ba instance** PostgreSQL. Giao thức ghi ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5. Ghi dữ liệu qua nhiều instance|D05 §5]]. `provider_account` thêm `migrating_to VARCHAR(8) NULL`: cờ đóng băng khi chuyển shard (SM-04) - **Đề xuất D05, chưa có trên ERD v0.2.1** (PQ-46).

| # | Bảng | Vị trí | Vai trò | Requirement chính | State machine |
|---|---|---|---|---|---|
| 3.1 | [[#3.1. provider_account\|`provider_account`]] | shard: vn \| th (shard key from country_of_residence) | Bản ghi gốc của **một tài khoản provider** (một provider = một tài khoản; lễ tân dùng chung, A13). | PP-REG-S01 → S04, PP-REG-M01 → M03, PP-REG-U01 → U03, PP-LOGIN-S01, PP-LOGIN-M01, PP-PROFILE-U01, U02 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-01 Provider account status\|SM-01]] |
| 3.2 | [[#3.2. provider_profile\|`provider_profile`]] | shard: vn \| th | Hồ sơ **công khai** của provider mà khách nhìn thấy khi tìm kiếm (tên hiển thị, loại provider, mô tả, logo) cùng thông tin nhận tiền. | PP-PROFILE-S01, PP-PROFILE-M01, PP-ROOM-S06, PP-SEARCH-S02, PP-MONEY-U01 🎁 | - |
| 3.3 | [[#3.3. sso_identity\|`sso_identity`]] | shard: vn \| th | Liên kết tài khoản provider với **danh tính Google**. | PP-REG-U01, PP-REG-U02, PP-LOGIN-U01 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-01 Provider account status\|SM-01]] T2 |
| 3.4 | [[#3.4. activation_token\|`activation_token`]] | shard: vn \| th | Token trong link kích hoạt gửi qua email. | PP-REG-S03 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-01 Provider account status\|SM-01]] T3, T4 |
| 3.5 | [[#3.5. login_attempt\|`login_attempt`]] | shard: vn \| th | Nhật ký **audit** từng lần đăng nhập. Bộ đếm khóa chạy trên Redis (`login:fail:*`); bảng này là nguồn dự phòng khi Redis lỗi. | PP-LOGIN-M02, D07 (rate limit theo IP login) | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-02 Account lock\|SM-02]] T1 |
| 3.6 | [[#3.6. account_lock\|`account_lock`]] | shard: vn \| th | Mỗi lần tài khoản bị khóa là một dòng, ghi **lý do, thời gian khóa và cách mở** - requirement bắt ghi lại thời gian khóa và chính sách khôi phục. | PP-LOGIN-M02 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-02 Account lock\|SM-02]] |
| 3.7 | [[#3.7. refresh_token\|`refresh_token`]] | shard: vn \| th | Refresh Token dài hạn đi kèm Access Token (JWE) ngắn hạn. | PP-LOGIN-U02, PP-LOGIN-M03 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-03 Refresh token\|SM-03]] |
| 3.8 | [[#3.8. account_directory\|`account_directory`]] | global (not sharded) | Bảng tra **global** (không shard): `email` / `phone` → `shard_id`. | PP-REG-S02, PP-LOGIN-U03, PP-LOGIN-U04, G08, G09 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-04 Shard migration\|SM-04]] |
| 3.9 | [[#3.9. country_shard_map\|`country_shard_map`]] | global (not sharded) | Bảng tra **global** nhỏ: quốc gia cư trú → shard. | PP-REG-U03, PP-PROFILE-U02 | - |
| 3.10 | [[#3.10. shard_migration\|`shard_migration`]] | global (not sharded) | Nhật ký một lần **chuyển tài khoản sang shard khác** khi provider đổi quốc gia cư trú. | PP-PROFILE-U02, PP-LOGIN-U03 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-04 Shard migration\|SM-04]] |

Cột **Khóa**: `PK` khóa chính · `FK` khóa ngoại cùng database (nét liền) · `UK` unique · `SK` shard key · `RF` tham chiếu theo ID sang nơi khác (nét đứt, không có ràng buộc DB). Kiểu có `NULL` là cột cho phép rỗng; mọi cột khác `NOT NULL`. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-field-guide|Legend field guide]].

## 2. Sơ đồ

Sơ đồ chính thức (Excalidraw):

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/02-account-service-erd-v02.excalidraw]]

Bản đồ rút gọn để đọc nhanh quan hệ (nhãn cạnh = bản số phía cha : phía con; nét đứt = `RF`, không có ràng buộc DB):

```mermaid
flowchart TB
    subgraph OWN["Account Service"]
        n_account["provider_account"]
        n_profile["provider_profile"]
        n_sso["sso_identity"]
        n_activation["activation_token"]
        n_attempt["login_attempt"]
        n_lock["account_lock"]
        n_refresh["refresh_token"]
        n_directory["account_directory"]
        n_shardmap["country_shard_map"]
        n_migration["shard_migration"]
    end
    subgraph STORE["Store ngoài database"]
        n_r2logo["Cloudflare R2 bucket: pp-provider-logos"]
    end
    n_account -->|"1 : 1"| n_profile
    n_account -->|"1 : 0..1"| n_sso
    n_account -->|"1 : 0..N"| n_activation
    n_account -->|"1 : 0..N"| n_attempt
    n_account -->|"1 : 0..N"| n_lock
    n_account -->|"1 : 0..N"| n_refresh
    n_refresh -->|"0..1 : 0..1"| n_refresh
    n_profile -.->|"1 : 0..1"| n_r2logo
    n_account -.->|"1 : 1"| n_directory
    n_shardmap -.->|"1 : 0..N"| n_account
    n_account -.->|"1 : 0..N"| n_migration
    classDef tbl fill:#d6eaf8,stroke:#1F618D,color:#1a1a1a
    classDef stub fill:#eaecee,stroke:#5D6D7E,color:#1a1a1a,stroke-dasharray: 5 5
    classDef store fill:#fef9e7,stroke:#9A7D0A,color:#1a1a1a
    class n_account,n_profile,n_sso,n_activation,n_attempt,n_lock,n_refresh,n_directory,n_shardmap,n_migration tbl
    class n_r2logo store
    style OWN fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style STORE fill:#fffdf5,stroke:#9A7D0A,color:#1a1a1a
```

## 3. Giải thích từng bảng

### 3.1. provider_account

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th (shard key from country_of_residence) |
| Mục đích | Bản ghi gốc của **một tài khoản provider** (một provider = một tài khoản; lễ tân dùng chung, A13). Giữ danh tính đăng nhập, trạng thái vòng đời và shard đang chứa tài khoản. Mọi service khác tham chiếu provider bằng `provider_id` của bảng này. |
| Requirement | PP-REG-S01 → S04, PP-REG-M01 → M03, PP-REG-U01 → U03, PP-LOGIN-S01, PP-LOGIN-M01, PP-PROFILE-U01, U02 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-01 Provider account status\|SM-01]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `provider_id` | `UUID` | Định danh duy nhất, bất biến của provider. Sinh UUID ở ứng dụng nên biết trước khi ghi vào shard và dùng chung làm khóa tham chiếu (`RF`) ở mọi service | Contract `providerId` |
| UK | `email` | `VARCHAR(254)` | Email đăng nhập và nhận email kích hoạt. `UK` chỉ đảm bảo duy nhất **trong một shard**; duy nhất toàn subsystem do `account_directory` đảm bảo | PP-REG-S01, S02, M02 (254 ký tự là giới hạn thực tế của địa chỉ email, thỏa "< 255") |
| UK | `phone_e164` | `VARCHAR(16)` | Số điện thoại dạng E.164 (`+84...`), dùng để đăng nhập bằng phone. Lưu chuẩn hóa để so khớp không phụ thuộc cách người dùng gõ | PP-REG-M03, PP-LOGIN-S01; tối đa 15 chữ số + dấu `+` |
| RF | `country_of_residence` | `CHAR(2)` | Quốc gia cư trú của provider (mã ISO 3166-1 alpha-2), chọn từ danh sách. Là **nguồn của shard key**: tra `country_shard_map` ra `shard_id`. Khác hẳn quốc gia của branch | PP-REG-S04, A07, PP-REG-U03; `RF` vì `country_shard_map` nằm ở schema global |
| - | `company_name` | `VARCHAR(150)` | Tên công ty đăng ký kinh doanh của provider | PP-REG-S01 (bắt buộc trên form) |
| - | `address` | `VARCHAR(255)` | Địa chỉ liên hệ của công ty. **Không** phải địa chỉ chỗ ở - địa chỉ chỗ ở nằm ở `branch` (Catalogue) | PP-REG-S01 |
| - | `password_hash` | `VARCHAR(100) NULL` | Hash mật khẩu (bcrypt / argon2id, chuỗi kèm salt và tham số). Không bao giờ lưu mật khẩu gốc. `NULL` với tài khoản SSO vì SSO không có quyền đăng nhập mật khẩu cục bộ | PP-REG-M01 (validate trước khi hash), PP-REG-U02 |
| - | `account_type` | `ENUM(LOCAL, SSO)` | Cách tạo tài khoản: `LOCAL` (form + mật khẩu) hay `SSO` (Google). Quyết định luồng đăng nhập nào được phép | PP-REG-U01, U02; SM-01: login mật khẩu chỉ khi `LOCAL` và `ACTIVE` |
| - | `role` | `ENUM(PROVIDER)` | Role đưa vào JWE sau đăng nhập. Hiện chỉ `PROVIDER` vì lễ tân dùng chung tài khoản provider; để dạng enum nên thêm role sau không phải đổi kiểu cột | PP-LOGIN-M01 (JWE chứa user ID + role), A13 |
| - | `status` | `ENUM(PENDING_ACTIVATION, ACTIVE, LOCKED, DEACTIVATED)` | Trạng thái vòng đời tài khoản: chờ kích hoạt, hoạt động, bị khóa do login sai, đã đóng | PP-REG-S03, PP-LOGIN-M02; chuyển trạng thái theo SM-01 |
| SK | `shard_id` | `VARCHAR(8)` | Shard đang chứa bản ghi (`vn` hoặc `th`). Ghi kèm để kiểm tra bản ghi nằm đúng chỗ và làm mốc khi di chuyển shard | PP-REG-U03, PP-PROFILE-U02; `SK` = shard key |
| - | `activated_at` | `TIMESTAMPTZ NULL` | Thời điểm tài khoản được kích hoạt. `NULL` khi còn `PENDING_ACTIVATION`; tài khoản SSO có giá trị ngay lúc tạo | PP-REG-S03 |
| - | `created_at` | `TIMESTAMPTZ` | Thời điểm tạo tài khoản (UTC) | Audit |
| - | `updated_at` | `TIMESTAMPTZ` | Thời điểm sửa gần nhất (UTC) | Audit |
| - | `deleted_at` | `TIMESTAMPTZ NULL` | Soft delete: có giá trị khi provider đóng tài khoản; bản ghi vẫn giữ để các booking cũ còn tham chiếu được | SM-01 T7 (đề xuất, ngoài SRS) |
| - | `version` | `INT` | Optimistic lock: mỗi lần sửa tăng 1; hai request sửa cùng lúc thì request đến sau nhận `409` | Mẫu chung D04 §5 |

### 3.2. provider_profile

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Hồ sơ **công khai** của provider mà khách nhìn thấy khi tìm kiếm (tên hiển thị, loại provider, mô tả, logo) cùng thông tin nhận tiền. Tách khỏi `provider_account` để dữ liệu đăng nhập và dữ liệu hiển thị không lẫn nhau; quan hệ 1 - 1 qua cùng khóa. |
| Requirement | PP-PROFILE-S01, PP-PROFILE-M01, PP-ROOM-S06, PP-SEARCH-S02, PP-MONEY-U01 🎁 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,FK | `provider_id` | `UUID` | Vừa là khóa chính vừa là FK tới `provider_account` → mỗi tài khoản đúng một hồ sơ | Quan hệ 1 - 1 |
| - | `display_name` | `VARCHAR(150)` | Tên hiển thị cho khách (có thể khác `company_name` pháp lý); chữ Latin hoặc Thái, kiểm ở FE và BE (D05 §7.1, PQ-51) | PP-PROFILE-S01, PP-SEARCH-S01 (tìm theo tên chứa từ khóa) |
| - | `provider_category` | `ENUM(RESORT, HOTEL, MOTEL_HOSTEL, HOMESTAY)` | Loại provider: Resort, Hotel, Motel/Hostel, Homestay. Là trục phân loại **của provider**, tách khỏi `room_type` của phòng | PP-ROOM-S06, PP-SEARCH-S01, A06 |
| - | `description` | `VARCHAR(2000) NULL` | Mô tả giới thiệu provider | PP-PROFILE-S01, PP-SEARCH-S02 |
| - | `public_website` | `VARCHAR(255) NULL` | Website công khai, tùy chọn | PP-PROFILE-S01 |
| - | `public_phone_e164` | `VARCHAR(16) NULL` | Số điện thoại công khai cho khách liên hệ; tách khỏi `phone_e164` đăng nhập để không lộ dữ liệu riêng tư | PP-SEARCH-S02 (không lộ dữ liệu riêng tư) |
| RF | `logo_object_key` | `VARCHAR(255) NULL` | Object key của logo trong bucket R2 `pp-provider-logos`. DB chỉ giữ key; URL công khai không hết hạn ghép khi đọc (CP P1, 2026-11-24) | PP-PROFILE-M01; `RF` nét đứt tới store R2 |
| - | `payee_type` | `ENUM(PAYPAL_EMAIL, PAYPAL_MERCHANT_ID) NULL` | Loại định danh nhận tiền PayPal của provider (email hay merchant ID). Booking dùng khi **release escrow** cho provider | PP-MONEY-U01 🎁; contract Quote trả `payee` |
| - | `payee_value` | `VARCHAR(254) NULL` | Giá trị định danh nhận tiền tương ứng `payee_type`. `NULL` tới khi provider khai báo | PP-MONEY-U01 🎁 |
| - | `updated_at` | `TIMESTAMPTZ` | Thời điểm sửa hồ sơ gần nhất | PP-PROFILE-U01 (lưu ngay vào đúng shard) |
| - | `version` | `INT` | Optimistic lock của hồ sơ | Mẫu chung |

### 3.3. sso_identity

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Liên kết tài khoản provider với **danh tính Google**. Tài khoản SSO đăng nhập bằng `subject` của Google, không bằng mật khẩu. |
| Requirement | PP-REG-U01, PP-REG-U02, PP-LOGIN-U01 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-01 Provider account status\|SM-01]] T2 |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `sso_identity_id` | `UUID` | Khóa chính kỹ thuật của liên kết | - |
| FK,UK | `provider_id` | `UUID` | Tài khoản được liên kết. `UK` → mỗi tài khoản tối đa một danh tính SSO | Quan hệ 1 - 0..1 |
| - | `sso_provider` | `ENUM(GOOGLE)` | Nhà cung cấp SSO. Chỉ `GOOGLE` vì requirement cho chọn **một** provider | PP-REG-U01 |
| UK | `subject` | `VARCHAR(255)` | Claim `sub` của Google: định danh ổn định suốt đời của người dùng phía Google (email có thể đổi, `sub` thì không). Dùng để tìm tài khoản khi login SSO; định tuyến tới shard bằng `account_directory.sso_subject` (D05 §5.1) | PP-LOGIN-U01; `UK` |
| - | `provider_email` | `VARCHAR(254)` | Email Google trả về lúc liên kết; chỉ để hiển thị và đối chiếu, không cần validate định dạng | PP-REG-U02 |
| - | `linked_at` | `TIMESTAMPTZ` | Thời điểm liên kết | Audit |

### 3.4. activation_token

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Token trong link kích hoạt gửi qua email. Tài khoản `LOCAL` chỉ đăng nhập bằng mật khẩu được sau khi bấm link hợp lệ. |
| Requirement | PP-REG-S03 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-01 Provider account status\|SM-01]] T3, T4 |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `token_id` | `UUID` | Khóa chính | - |
| FK | `provider_id` | `UUID` | Tài khoản cần kích hoạt; một tài khoản có thể có nhiều token (gửi lại link thì tạo token mới, token cũ giữ để audit) | Quan hệ 1 - 0..N |
| UK | `token_hash` | `CHAR(64)` | SHA-256 (64 ký tự hex) của token trong link. Link mang kèm `providerId` để tới đúng shard; token sinh lúc gửi email, sau khi directory `ACTIVE` (đề xuất D05 §5.1). Chỉ lưu hash: lộ DB thì kẻ tấn công vẫn không dựng được link | `UK` để tra nhanh khi bấm link |
| - | `expires_at` | `TIMESTAMPTZ` | Hạn của link; quá hạn phải xin gửi lại | SM-01 T4 |
| - | `used_at` | `TIMESTAMPTZ NULL` | Thời điểm đã dùng; `NULL` = chưa dùng. Token chỉ dùng **một lần** | SM-01 T3 guard `used_at IS NULL` |
| - | `created_at` | `TIMESTAMPTZ` | Thời điểm phát token | Audit |

### 3.5. login_attempt

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Nhật ký **audit** từng lần đăng nhập: điều tra dò mật khẩu theo IP (D07) và làm nguồn đếm **dự phòng** khi Redis lỗi. Từ 2026-11-24, điều kiện khóa "5 lần sai trong 60 giây" được đếm bằng Redis `login:fail:{providerId}` (cửa sổ trượt, atomic), không còn `COUNT` trên bảng này ở mỗi lần login - xem [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#2a. R11 - Bộ đếm login sai bằng Redis\|Rationale R11]]. Cả Redis và bảng đều gắn với `provider_id` nên login bằng email hay phone đều cộng chung. Cần index `(provider_id, attempted_at)` cho đường dự phòng. Hạn giữ log: 90 ngày, job hằng ngày của Account Service xóa dòng cũ hơn (Tran Nhat Minh chốt 2026-12-25). |
| Requirement | PP-LOGIN-M02, D07 (rate limit theo IP login) |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-02 Account lock\|SM-02]] T1 |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `attempt_id` | `BIGINT` | Khóa chính tăng dần; `BIGINT` vì bảng ghi rất nhiều dòng. Chuyển shard thì **sinh lại** ở đích vì có thể trùng (D05 §5.2) | SM-04 |
| FK | `provider_id` | `UUID` | Tài khoản bị thử đăng nhập - là **bộ đếm chung** cho email và phone | PP-LOGIN-M02 (bộ đếm chung email + phone) |
| - | `identifier_type` | `ENUM(EMAIL, PHONE)` | Người dùng nhập email hay phone; chỉ để audit, không tách bộ đếm | - |
| - | `succeeded` | `BOOLEAN` | Lần thử thành công hay thất bại; chỉ lần sai được đếm | SM-02 T1 |
| - | `source_ip` | `INET` | IP gửi request (kiểu `INET`); dùng cho rate limit và điều tra tấn công dò mật khẩu | D07 |
| - | `attempted_at` | `TIMESTAMPTZ` | Thời điểm thử. Chỉ dùng để đếm khi Redis lỗi: `COUNT(sai) >= 5` với `attempted_at > now - 60 s`; bình thường bộ đếm Redis quyết định. Job dọn hằng ngày xóa dòng cũ hơn 90 ngày, tìm qua index `login_attempt (attempted_at)`; hình ERD không vẽ index (`outbox_message` có index tương tự trên `published_at`) | PP-LOGIN-M02, R11 |

### 3.6. account_lock

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Mỗi lần tài khoản bị khóa là một dòng, ghi **lý do, thời gian khóa và cách mở** - requirement bắt ghi lại thời gian khóa và chính sách khôi phục. |
| Requirement | PP-LOGIN-M02 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-02 Account lock\|SM-02]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `lock_id` | `UUID` | Khóa chính | - |
| FK | `provider_id` | `UUID` | Tài khoản bị khóa; giữ lịch sử nhiều lần khóa | Quan hệ 1 - 0..N |
| - | `reason` | `ENUM(FAILED_LOGINS_5_IN_60S)` | Lý do khóa. Hiện chỉ một lý do của requirement (5 lần sai trong 60 s) | PP-LOGIN-M02 |
| - | `locked_at` | `TIMESTAMPTZ` | Thời điểm bắt đầu khóa | - |
| - | `locked_until` | `TIMESTAMPTZ` | Thời điểm tự mở = `locked_at + 15 phút` (**đã chốt 2026-11-24**) | Q-D04-2, Rationale R12 |
| - | `released_at` | `TIMESTAMPTZ NULL` | Thời điểm thực sự mở khóa; `NULL` = đang khóa | SM-02 T2, T3 |
| - | `release_type` | `ENUM(AUTO_EXPIRY, PASSWORD_RESET) NULL` | Cách mở: tự hết hạn hay reset mật khẩu qua email | Chính sách khôi phục của PP-LOGIN-M02 |

### 3.7. refresh_token

| Hạng mục | Nội dung |
|---|---|
| Vị trí | shard: vn \| th |
| Mục đích | Refresh Token dài hạn đi kèm Access Token (JWE) ngắn hạn. Áp dụng xoay vòng (rotation): mỗi lần refresh thì token cũ bị thay bằng token mới; dùng lại token đã thay thì thu hồi cả chuỗi. |
| Requirement | PP-LOGIN-U02, PP-LOGIN-M03 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-03 Refresh token\|SM-03]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `token_id` | `UUID` | Khóa chính | - |
| FK | `provider_id` | `UUID` | Chủ token; một tài khoản có nhiều phiên đăng nhập | Quan hệ 1 - 0..N |
| UK | `token_hash` | `CHAR(64)` | SHA-256 của refresh token; không lưu token gốc. Chuỗi token gửi client mang kèm `providerId` để `POST /auth/refresh` biết shard (đề xuất D05 §5.1) | `UK` |
| - | `family_id` | `UUID` | Định danh chuỗi xoay vòng: mọi token sinh ra từ cùng một lần đăng nhập chung `family_id`. Phát hiện dùng lại token cũ → thu hồi cả family (dấu hiệu token bị đánh cắp) | SM-03 T4 |
| - | `session_type` | `ENUM(LOCAL, SSO)` | Phiên đăng nhập cục bộ hay SSO - requirement bắt Access/Refresh Token cho **cả hai** | PP-LOGIN-U02 |
| - | `issued_at` | `TIMESTAMPTZ` | Thời điểm phát | - |
| - | `expires_at` | `TIMESTAMPTZ` | Hạn dùng; quá hạn thì không refresh được, job dọn dẹp xóa sau 30 ngày | SM-03 T5 |
| - | `revoked_at` | `TIMESTAMPTZ NULL` | Thời điểm thu hồi (logout, đóng tài khoản, phát hiện dùng lại); `NULL` = chưa thu hồi | PP-LOGIN-M03; có index `refresh_token (revoked_at)` (D07, PQ-61), hình ERD không vẽ index |
| FK | `replaced_by_id` | `UUID NULL` | Token mới đã thay token này khi refresh (tự tham chiếu). Có giá trị = token đã bị xoay, không được dùng nữa | SM-03 T2; quan hệ tự tham chiếu 0..1 - 0..1 |

### 3.8. account_directory

| Hạng mục | Nội dung |
|---|---|
| Vị trí | global (not sharded) |
| Mục đích | Bảng tra **global** (không shard): `email` / `phone` → `shard_id`. Giải quyết hai việc mà shard một mình không làm được: kiểm tra trùng email/phone **toàn subsystem** và định tuyến login tới đúng shard mà không quét mọi shard. |
| Requirement | PP-REG-S02, PP-LOGIN-U03, PP-LOGIN-U04, G08, G09 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-04 Shard migration\|SM-04]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK,RF | `provider_id` | `UUID` | Tài khoản được tra; `RF` vì bản ghi gốc nằm ở instance shard, khác instance `global` | Quan hệ 1 - 1 với `provider_account` |
| UK | `email` | `VARCHAR(254)` | Email, `UK` toàn subsystem - đây mới là chỗ chặn email trùng | PP-REG-S02, G08 |
| UK | `phone_e164` | `VARCHAR(16)` | Phone, `UK` toàn subsystem; giúp login bằng phone tìm được shard cả khi Redis cache miss | G09 |
| - | `shard_id` | `VARCHAR(8)` | Shard đang chứa tài khoản | PP-LOGIN-U03 |
| - | `status` | `ENUM(ACTIVE, MIGRATING)` | `MIGRATING` khi đang chuyển shard → chặn sửa hồ sơ khác trong lúc chuyển. Thêm `PENDING`: đã giữ chỗ email/phone, chưa có bản ghi ở shard; login không định tuyến dòng này - **Đề xuất D05, chưa có trên ERD v0.2.1** (PQ-46) | SM-01 T1, SM-04 T1, T3 |
| - | `lease_until` | `TIMESTAMPTZ NULL` | Hạn của dòng `PENDING`; quá hạn thì job kiểm shard rồi finalize hoặc xóa - **Đề xuất D05, chưa có trên ERD v0.2.1** (PQ-46) | D05 §5.1 |
| UK | `sso_subject` | `VARCHAR(255) NULL` | Google `sub` → shard, để login SSO không broadcast - **Đề xuất D05, chưa có trên ERD v0.2.1** (PQ-46) | PP-LOGIN-U01, U03 |
| - | `updated_at` | `TIMESTAMPTZ` | Thời điểm cập nhật gần nhất | - |

### 3.9. country_shard_map

| Hạng mục | Nội dung |
|---|---|
| Vị trí | global (not sharded) |
| Mục đích | Bảng tra **global** nhỏ: quốc gia cư trú → shard. Đây là quy tắc chọn shard key của Account (VN → `vn`, TH → `th`). |
| Requirement | PP-REG-U03, PP-PROFILE-U02 |
| State machine | - |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `country_code` | `CHAR(2)` | Mã quốc gia cư trú (ISO alpha-2). Cần có dòng cho mọi quốc gia trong danh sách chọn; quy tắc cho quốc gia ngoài VN/TH chốt ở D05 | PP-REG-S04 |
| - | `shard_id` | `VARCHAR(8)` | Shard dùng cho tài khoản có quốc gia cư trú này | PP-REG-U03 |

### 3.10. shard_migration

| Hạng mục | Nội dung |
|---|---|
| Vị trí | global (not sharded) |
| Mục đích | Nhật ký một lần **chuyển tài khoản sang shard khác** khi provider đổi quốc gia cư trú. Mỗi bước (copy, đổi directory, xóa nguồn) ghi trạng thái để làm lại hoặc rollback khi lỗi. |
| Requirement | PP-PROFILE-U02, PP-LOGIN-U03 |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-04 Shard migration\|SM-04]] |

| Khóa | Cột | Kiểu | Mục đích | Requirement / ghi chú |
|---|---|---|---|---|
| PK | `migration_id` | `UUID` | Khóa chính | - |
| RF | `provider_id` | `UUID` | Tài khoản được chuyển. Mỗi tài khoản tối đa **một** lần chuyển chưa xong: partial unique index với `status` khác `COMPLETED`, `ROLLED_BACK` - **Đề xuất D05, chưa có trên ERD v0.2.1** (PQ-46) | `RF` (bản ghi ở shard); SM-04 T1 |
| - | `source_shard` | `VARCHAR(8)` | Shard nguồn | - |
| - | `target_shard` | `VARCHAR(8)` | Shard đích (tra từ `country_shard_map` theo quốc gia mới) | - |
| - | `new_country` | `CHAR(2)` | Quốc gia cư trú mới; nhiều nước chung một shard nên job chạy tiếp cần cột này - **Đề xuất D05, chưa có trên ERD v0.2.1** (PQ-46) | SM-04 |
| - | `lease_owner` | `VARCHAR(64) NULL` | Worker đang giữ lần chuyển; mọi bước kiểm đúng chủ - **Đề xuất D05, chưa có trên ERD v0.2.1** (PQ-46) | SM-04, D05 §5.2 |
| - | `lease_until` | `TIMESTAMPTZ NULL` | Hạn giữ (60 s); worker khác chỉ tiếp quản khi đã hết hạn - **Đề xuất D05, chưa có trên ERD v0.2.1** (PQ-46) | SM-04, D05 §5.2 |
| - | `status` | `ENUM(STARTED, COPIED, DIRECTORY_SWITCHED, SOURCE_PURGED, COMPLETED, FAILED, ROLLING_BACK, ROLLED_BACK)` | Bước hiện tại; `ROLLING_BACK` giữ chỗ đến khi cleanup xong và TX-G khôi phục directory. **Đề xuất D05, chưa có trên ERD v0.2.1** (PQ-46) | SM-04 T1 → T6 |
| - | `started_at` | `TIMESTAMPTZ` | Thời điểm bắt đầu | - |
| - | `finished_at` | `TIMESTAMPTZ NULL` | Thời điểm kết thúc (thành công, lỗi hoặc rollback) | - |
| - | `failure_reason` | `VARCHAR(255) NULL` | Mô tả lỗi khi `FAILED` / `ROLLED_BACK` | - |

## 4. Quan hệ

| # | Cha | Con | Bản số (cha : con) | Nét | Cột nối | Ý nghĩa |
|---|---|---|---|---|---|---|
| p1 | `provider_account` | `provider_profile` | 1 : 1 | Nét liền (FK) | `provider_id` | Mỗi tài khoản có đúng một hồ sơ công khai |
| p2 | `provider_account` | `sso_identity` | 1 : 0..1 | Nét liền (FK) | `provider_id` | Tài khoản có tối đa một liên kết Google |
| p3 | `provider_account` | `activation_token` | 1 : 0..N | Nét liền (FK) | `provider_id` | Mỗi lần gửi (lại) link kích hoạt sinh một token |
| p4 | `provider_account` | `login_attempt` | 1 : 0..N | Nét liền (FK) | `provider_id` | Mọi lần thử đăng nhập của tài khoản |
| p5 | `provider_account` | `account_lock` | 1 : 0..N | Nét liền (FK) | `provider_id` | Lịch sử các lần bị khóa |
| p6 | `provider_account` | `refresh_token` | 1 : 0..N | Nét liền (FK) | `provider_id` | Mỗi phiên đăng nhập có refresh token |
| p7 | `refresh_token` | `refresh_token` | 0..1 : 0..1 | Nét liền (FK) | `token_id` → `replaced_by_id` | Token cũ trỏ tới token đã thay nó khi xoay vòng |
| p8 | `provider_profile` | Cloudflare R2 bucket: pp-provider-logos | 1 : 0..1 | Nét đứt (`RF`) | `logo_object_key` → object key | Logo là một object trong R2 |
| p9 | `provider_account` | `account_directory` | 1 : 1 | Nét đứt (`RF`) | `provider_id` | Mỗi tài khoản có đúng một dòng tra cứu global |
| p10 | `country_shard_map` | `provider_account` | 1 : 0..N | Nét đứt (`RF`) | `country_code` → `country_of_residence` | Quốc gia cư trú quyết định shard của tài khoản |
| p11 | `provider_account` | `shard_migration` | 1 : 0..N | Nét đứt (`RF`) | `provider_id` | Mỗi lần đổi shard có một bản ghi migration |

## 5. Stub và store ngoài database

Không có stub: view này không tham chiếu bảng của service khác.

| Store | Nội dung | Requirement |
|---|---|---|
| Cloudflare R2 bucket: pp-provider-logos | Logo provider: key `providers/{providerId}/logo-{uuid}.webp`, WebP 256 x 256, đọc bằng URL công khai không hết hạn (CP P1) | PP-PROFILE-M01 |
| Redis: Token Revocation Store (own instance) | Redis **riêng**, không cho evict key. (1) `revoked:{jti}` của JWE đã thu hồi, TTL bằng thời gian còn lại của token; Account ghi, API Gateway đọc (ACL chỉ `revoked:*`). (2) `login:fail:{providerId}`: sorted set mốc thời gian các lần sai, cửa sổ trượt 60 s, TTL 60 s; chỉ Account đọc/ghi, `>= 5` thì khóa, login đúng thì xóa (R11) | PP-LOGIN-M03, M04, M02 |
| Redis: Login Routing Cache | Redis cache của `account_directory`: `route:email:*`, `route:phone:*` → `{shardId, providerId}`, TTL 24 h; chỉ là ánh xạ, không phải xác thực. D05 §8.1 đề xuất thêm `route:provider:*`, `route:sso:*` và băm email, phone, `sub` trong key | PP-LOGIN-U03, U04 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/02-account-service-erd-v02.excalidraw|Account Service ERD (Excalidraw)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State machines SM-01 → SM-18]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions|ERD Design Conventions]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline|D01 Requirement Baseline]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01 Bonus Feature]]
