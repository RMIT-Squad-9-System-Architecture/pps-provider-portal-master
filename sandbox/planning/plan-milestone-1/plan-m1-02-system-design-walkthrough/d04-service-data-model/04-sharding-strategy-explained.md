---
id: PLAN-M1-02
design: D04
tags: [planning, milestone-1, design-walkthrough, data-model, sharding, explainer, pps]
aliases: [Sharding Strategy Explained, Giải thích sharding Provider Portal]
status: Draft
created: 2026-11-24
---
# 🧭 Giải thích Sharding Strategy của Provider Portal

> [!abstract] Tóm tắt
> Note **giải thích** (không phải quyết định mới) gom lại sharding đã thiết kế rải rác ở Geo Model §5, D03 R10/R11, D04 Rationale R7 và các field guide. Ý chính: mỗi service sharded có **2 shard `vn`, `th`** + **1 phần `global`** nhỏ; từ 2026-11-25 cả ba là **instance PostgreSQL riêng** (PQ-44, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05]]). Dữ liệu chỗ ở (branch, phòng, search doc, booking) shard theo **quốc gia của branch**; tài khoản provider shard theo **quốc gia cư trú** qua bảng `country_shard_map`. Khi request chỉ có ID (email, `bookingId`, `roomId`) thì tra **directory global** (có Redis cache phía trước) để tới **đúng một shard**, không bao giờ quét mọi shard. Phần 1-4 là nguyên lý chung, phần 5-7 là áp dụng vào PP, phần 8 là các flow.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/00-index|D04 Index]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/00-index|D05 Data Storage]]

## 📑 Mục lục

| # | Mục | Đọc khi muốn biết |
|---|---|---|
| 1 | [[#1. Sharding là gì - ví dụ đời thường]] | Khái niệm trong 1 phút |
| 2 | [[#2. Phân biệt với các khái niệm dễ nhầm]] | Shard khác replica, partition, database-per-service chỗ nào |
| 3 | [[#3. Từ vựng cần nắm]] | Shard key, directory, scatter-gather... |
| 4 | [[#4. Bốn cách chọn shard và PP chọn gì]] | Hash, range, geo, directory |
| 5 | [[#5. Vì sao PP bắt buộc phải shard]] | Requirement nào ép |
| 6 | [[#6. Bản đồ shard của Provider Portal]] | Service nào shard, bảng nào ở đâu |
| 7 | [[#7. Hai loại shard key - điểm hay nhầm nhất]] | Account theo nơi cư trú, chỗ ở theo nơi đặt branch |
| 8 | [[#8. Các flow chi tiết]] | Đăng ký, login, đổi hồ sơ, chuyển shard, tạo phòng, search, booking |
| 9 | [[#9. Trade-off và rủi ro]] | Cái giá phải trả |
| 10 | [[#10. Điểm còn mở và chỗ chưa nhất quán]] | Việc cần chốt ở D05 |
| 11 | [[#11. Cheat sheet trả lời phỏng vấn]] | Câu hỏi giảng viên hay hỏi |

## 1. Sharding là gì - ví dụ đời thường

Hình dung một công ty du lịch có **một tủ hồ sơ** chứa mọi khách sạn. Tủ đầy, ai tìm cũng phải lục cả tủ. Giải pháp: chia thành **hai tủ** - tủ Việt Nam và tủ Thái Lan. Mỗi tủ có cấu trúc ngăn giống hệt nhau, chỉ khác là chứa hồ sơ của nước nào.

| Ví dụ đời thường | Trong database |
|---|---|
| Một tủ | Một **shard** (một database / schema PostgreSQL có **cùng schema bảng** với shard kia) |
| "Hồ sơ nước nào vào tủ nước đó" | **Shard key** (`country_code`) và **quy tắc chọn shard** |
| Nhân viên lễ tân biết "khách sạn ở Bangkok → tủ Thái" | **Shard resolver / router** trong code service |
| Cuốn sổ mục lục "mã hồ sơ X đang nằm tủ nào" | **Directory** (`booking_directory`, `account_directory`...) |
| Cuốn danh bạ tỉnh/thành photo một bản để trong mỗi tủ | **Reference data nhân bản** (`country`, `city`) |
| Lục cả hai tủ để tìm một hồ sơ | **Scatter-gather / broadcast** - điều requirement Ultimo **cấm** khi đã biết được shard |

Sharding = **chia ngang** (horizontal partitioning): cùng một bảng `room_listing`, dòng phòng ở VN nằm ở shard `vn`, dòng phòng ở TH nằm ở shard `th`. Khác với chia dọc (tách cột/tách bảng ra service khác).

```mermaid
flowchart LR
    subgraph BEFORE["Trước: một database"]
        A1["room_listing<br/>phòng VN + phòng TH"]
    end
    subgraph AFTER["Sau: 2 shard cùng schema"]
        V1["shard vn<br/>room_listing: chỉ phòng VN"]
        T1["shard th<br/>room_listing: chỉ phòng TH"]
    end
    A1 -- "chia ngang theo country_code" --> V1
    A1 -- "chia ngang theo country_code" --> T1
    style BEFORE fill:#ffffff,stroke:#5D6D7E,color:#1a1a1a
    style AFTER fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style A1 fill:#eaecee,stroke:#5D6D7E,color:#1a1a1a
    style V1 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style T1 fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
```

## 2. Phân biệt với các khái niệm dễ nhầm

| Khái niệm | Dữ liệu ở mỗi nơi | Mục đích | PP có dùng không |
|---|---|---|---|
| **Sharding** | **Khác nhau** (mỗi shard một phần dữ liệu) | Chia tải ghi/đọc và dung lượng; truy vấn chỉ đụng phần liên quan | ✅ Account, Catalogue, Search, Booking |
| Replication (primary/replica) | **Giống nhau** (bản sao đầy đủ) | Chịu lỗi, chia tải đọc | Không dùng (PQ-27 sửa ở PQ-44, 2026-11-25); chi tiết ở D05 §9 |
| Partitioning trong một PostgreSQL | Khác nhau, nhưng **cùng một server**, DB tự định tuyến | Quản lý bảng lớn | Không thay được sharding vì requirement muốn ứng dụng tự định tuyến tới shard |
| Database-per-service (BE-U03) | Mỗi **service** một DB riêng, bảng khác nhau | Tách quyền sở hữu dữ liệu giữa service | ✅ - và sharding nằm **bên trong** DB của từng service |
| Local replica (CQRS) | Bản sao **một phần** của dữ liệu service khác | Đọc nhanh không gọi sang service khác | ✅ `room_replica`, `*_search_doc` |

> Ghi nhớ: **database-per-service chia theo service** (Account DB, Booking DB...), **sharding chia bên trong một service** (Booking DB có shard `vn`, `th`). Hai thứ chồng lên nhau, không thay thế nhau.

## 3. Từ vựng cần nắm

| Thuật ngữ | Nghĩa | Ví dụ trong PP |
|---|---|---|
| Shard | Một phần dữ liệu ngang, cùng schema bảng | `vn`, `th` |
| Shard key | Cột quyết định dòng nằm ở shard nào; ERD đánh dấu `SK` | `branch.country_code`, `provider_account.shard_id` (suy từ `country_of_residence`) |
| Quy tắc chọn shard (shard function) | Hàm từ giá trị shard key ra `shard_id` | `VN` → `vn`, `TH` → `th`; nước khác → tra bảng |
| Shard resolver | Class trong service thực hiện quy tắc trên | `BranchShardResolver`, `AccountShardResolver` (Geo Model §4, Strategy pattern) |
| Global | Phần **không shard** của service, nằm ở **instance riêng** `<service>_global` (PQ-44), chứa bảng nhỏ dùng chung | `account_directory`, `country_shard_map`, `room_directory`, `discount_package` |
| Directory (lookup table) | Bảng ánh xạ "ID → shard đang chứa nó" | `booking_directory(booking_id → shard_id)` |
| Routing cache | Redis cache phía trước directory để khỏi đọc DB mỗi lần | `route:email:*`, `booking:{bookingId}:shard` |
| Reference data nhân bản | Bảng nhỏ, ít đổi, copy vào mọi shard để FK vẫn nằm trong một shard | `country`, `city` |
| Scatter-gather / broadcast | Gửi truy vấn tới mọi shard rồi gộp | Bị cấm bởi PP-LOGIN-U03 và PP-SEARCH-U01 khi đã xác định được shard |
| Hot shard | Một shard nhận phần lớn tải | Rủi ro nếu đa số chỗ ở là VN (§9) |
| Resharding / shard migration | Chuyển dữ liệu sang shard khác | PP-PROFILE-U02: đổi quốc gia cư trú → chuyển tài khoản (SM-04) |

## 4. Bốn cách chọn shard và PP chọn gì

| Cách | Hoạt động | Ưu | Nhược | PP |
|---|---|---|---|---|
| Hash-based | `shard = hash(id) mod N` | Phân bố đều, không cần bảng tra | Truy vấn theo city phải **quét mọi shard** (vi phạm PP-SEARCH-U01); đổi shard khi sửa dữ liệu rất khó | ❌ Loại ([[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale\|API Contract Rationale]]: "shard theo `providerId` → search theo city phải quét mọi shard") |
| Range-based | `id` 1-1000 → shard A, 1001-2000 → shard B | Dễ hiểu, quét theo khoảng | UUID không có thứ tự ý nghĩa; không giúp search theo city | ❌ |
| **Geo / list-based** | Theo giá trị rời rạc: `VN` → `vn`, `TH` → `th` | Truy vấn theo city/nước chỉ đụng **1 shard**; giải thích được ngay khi demo | Phân bố có thể lệch (hot shard) | ✅ Cho dữ liệu chỗ ở (branch country) và tài khoản (country cư trú) |
| **Directory-based** | Bảng tra `ID → shard` | Đổi shard chỉ cần sửa một dòng; tìm được khi chỉ có ID | Thêm một lần tra + một bảng global | ✅ Kết hợp với geo cho các trường hợp **chỉ có ID** |

Vì sao **không nhét mã nước vào ID** (kiểu `VN-<uuid>`) để khỏi cần directory? [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#2. Quyết định đề xuất|D04 Rationale R7]] và [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#R10 - Định tuyến `bookingId` tới đúng shard (BE-M07)|D03 R10]]:

| Lý do | Giải thích |
|---|---|
| Contract đã chốt UUID | `providerId`, `bookingId`, `roomId` là UUID; CP đang dùng định dạng đó |
| ID phải bất biến | Tài khoản đổi shard (PP-PROFILE-U02) mà ID chứa mã nước thì ID sai, mọi service khác giữ `provider_id` cũ sẽ hỏng |
| Email phải duy nhất toàn subsystem (G08) | Cần một chỗ global để kiểm tra trùng - chính là `account_directory`, nên directory "có sẵn" luôn |

**Kết luận: PP dùng "geo + directory"** - geo để biết dữ liệu **nên** nằm đâu khi tạo / khi tìm theo city, directory để tìm lại khi **chỉ có ID**.

## 5. Vì sao PP bắt buộc phải shard

| ID | Requirement (tóm tắt từ [[assignment-requirements/vi/03-provider-portal-srs-vi\|PP SRS]], [[assignment-requirements/vi/01-common-requirements-vi\|Common]]) | Thiết kế đáp ứng |
|---|---|---|
| BE-M07 | Shard dữ liệu **Primary Resource** và truy vấn trên các shard liên quan | Primary Resource của PP = `reservation` → Booking DB shard theo nước của branch |
| PP-REG-U03 | Chọn và giải trình shard key cho tài khoản, lưu tài khoản mới vào đúng shard, nhất quán với Login | `country_of_residence` → `country_shard_map` → `shard_id` |
| PP-LOGIN-U03 | Login email **và** phone tới đúng shard, **không broadcast / dò tuần tự** | `account_directory` có cả `email` và `phone_e164` |
| PP-LOGIN-U04 | Login email dùng **Redis email → shard ID**; ánh xạ **không phải xác thực** | Login Routing Cache `route:email:*` → `{shardId, providerId}` |
| PP-LOGIN (bằng chứng) | Tới đúng shard **kể cả khi cache miss** | Miss → đọc `account_directory` (vẫn không quét) |
| PP-PROFILE-U01 | Lưu thay đổi hồ sơ vào đúng shard | Update tại shard hiện tại |
| PP-PROFILE-U02 | Đổi shard key → **di chuyển toàn bộ bản ghi tài khoản**; login/hồ sơ vẫn tìm đúng | Shard migration [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-04 Shard migration\|SM-04]] |
| PP-SEARCH-U01 | Chỉ đọc shard **liên quan tới tiêu chí tìm kiếm** | `cityCode` mang tiền tố nước → 1 shard |

Mức Medium (Modular Monolith + DTO + **sharding** + Redis) đã có sharding; Ultimo **giữ** nó và thêm định tuyến chính xác (AGENTS §3b.1 - Ultimo không thay thế sharding).

## 6. Bản đồ shard của Provider Portal

Mỗi service sharded có **DB của riêng service** (BE-U03) gồm 3 phần: shard `vn`, shard `th`, phần `global`. Về vật lý (✅ PQ-22 sửa ở PQ-44, [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale|Rationale]]): **3 instance PostgreSQL** mỗi service, tất cả ở Máy 6; về logic thì code luôn chọn shard trước khi truy vấn.

```mermaid
flowchart TB
    subgraph ACC["Account DB (shard theo nước cư trú)"]
        A_VN["shard vn<br/>provider_account, provider_profile,<br/>sso_identity, refresh_token..."]
        A_TH["shard th<br/>cùng các bảng"]
        A_G["global (instance riêng)<br/>account_directory, country_shard_map,<br/>shard_migration"]
    end
    subgraph CAT["Catalogue DB (shard theo nước của branch)"]
        C_VN["shard vn<br/>branch, room_listing, room_image,<br/>+ copy country, city"]
        C_TH["shard th<br/>cùng các bảng"]
        C_G["global (instance riêng)<br/>room_directory, discount_package"]
    end
    subgraph SEA["Search DB (shard theo nước của branch)"]
        S_VN["shard vn<br/>*_search_doc, room_night_availability"]
        S_TH["shard th"]
        S_G["global (instance riêng)<br/>provider_shard_directory"]
    end
    subgraph BOK["Booking DB (shard theo nước của branch)"]
        B_VN["shard vn<br/>reservation, room_night_inventory,<br/>escrow_transaction..."]
        B_TH["shard th"]
        B_G["global (instance riêng)<br/>booking_directory,<br/>room_directory_replica"]
    end
    R1["Redis Login Routing Cache<br/>route:email / route:phone"] -.-> A_G
    R2["Redis Search Cache<br/>provider:{id}:shards"] -.-> S_G
    R3["Redis Booking Routing Cache<br/>booking:{id}:shard"] -.-> B_G
    style ACC fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style CAT fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style SEA fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style BOK fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    classDef vn fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    classDef th fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    classDef gl fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    classDef rd fill:#fadbd8,stroke:#c0392b,color:#1a1a1a
    class A_VN,C_VN,S_VN,B_VN vn
    class A_TH,C_TH,S_TH,B_TH th
    class A_G,C_G,S_G,B_G gl
    class R1,R2,R3 rd
```

| Service | Shard key | Bảng trong shard | Bảng global | Directory dùng để | Redis phía trước |
|---|---|---|---|---|---|
| Account | `country_of_residence` → `country_shard_map` → `shard_id` | `provider_account`, `provider_profile`, `sso_identity`, `activation_token`, `login_attempt`, `account_lock`, `refresh_token` | `account_directory`, `country_shard_map`, `shard_migration` | email/phone → shard; chặn email/phone trùng toàn hệ thống | Login Routing Cache, TTL 24 h |
| Catalogue | `branch.country_code` | `branch`, `room_listing`, `room_image`, `room_amenity`, `archived_room_listing` + copy `country`, `city` | `room_directory`, `discount_package` | `room_id` → shard (kể cả phòng đã archive) | - |
| Search | `country_code` của branch | `provider_search_doc`, `branch_search_doc`, `room_search_doc`, `room_night_availability`, `rating_summary_snapshot` | `provider_shard_directory` | `provider_id` → tập shard có branch của provider | Search Cache: trang kết quả + `provider:{id}:shards` |
| Booking | `country_code` của branch | `reservation`, `reservation_guest`, `room_night_inventory`, `booking_quote`, `escrow_transaction`, `payment_operation`, `room_replica`, `provider_replica`, `workflow_archive` | `booking_directory`, `room_directory_replica` (PQ-43) | `booking_id` → shard; `room_id` → shard | Booking Routing Cache |
| Rating, Event, PMS | **Không shard** | - | - | - | - |

Vì sao một số bảng ở global, không ở shard:

| Bảng global | Lý do |
|---|---|
| `account_directory` | Phải tra được **trước khi** biết shard; `UK email` chỉ có nghĩa toàn hệ thống khi nằm ở một chỗ (trong shard, `UK` chỉ chặn trùng trong shard đó) |
| `country_shard_map` | Là chính quy tắc chọn shard; rất nhỏ, đọc qua cache |
| `shard_migration` | Ghi lại quá trình chuyển giữa **hai** shard - không thuộc riêng shard nào |
| `discount_package` | Một provider có branch ở cả VN và TH, cùng một gói gán cho phòng ở shard nào cũng được |
| `room_directory`, `booking_directory`, `provider_shard_directory` | Như `account_directory`: tra ID → shard |

Vì sao `country`, `city` được **copy vào mọi shard** thay vì để global: để FK `branch.city_code → city` là FK thật (nét liền) **trong cùng shard**, PostgreSQL tự kiểm tra; đổi lại khi thêm city phải ghi vào cả hai shard (hiếm khi xảy ra).

Vì sao Rating, Event, PMS không shard: không phải Primary Resource, dữ liệu nhỏ, không có requirement định tuyến shard → shard chỉ thêm phức tạp.

## 7. Hai loại shard key - điểm hay nhầm nhất

PP có **hai** câu hỏi "dữ liệu này thuộc nước nào", trả lời bằng hai trường khác nhau:

| | Tài khoản provider (Account) | Dữ liệu chỗ ở (Catalogue, Search, Booking) |
|---|---|---|
| Câu hỏi | Chủ doanh nghiệp **cư trú** ở đâu | Chỗ ở (branch) **tọa lạc** ở đâu |
| Trường | `provider_account.country_of_residence` (A07) | `branch.country_code` = tiền tố `city_code` |
| Quy tắc | Tra bảng `country_shard_map` (vì danh sách cư trú có nhiều nước hơn VN, TH) | Trực tiếp: `VN` → `vn`, `TH` → `th` (chỉ 2 nước được đặt chỗ ở - Forum D02 §1a) |
| Đổi được không | Có (PP-PROFILE-S01) → có thể phải chuyển shard (PP-PROFILE-U02) | Branch không đổi nước sau khi tạo |
| Requirement | PP-REG-U03, PP-LOGIN-U03, PP-PROFILE-U02 | BE-M07, PP-SEARCH-U01, contract D2 |

**Ví dụ cụ thể.** Công ty "Saigon Stay" do một người cư trú ở **Việt Nam** làm chủ, có 2 branch: một ở **Đà Nẵng** (`VN-DAD`) và một ở **Phuket** (`TH-HKT`).

| Dữ liệu | Nằm ở | Vì sao |
|---|---|---|
| `provider_account`, `provider_profile` | Account shard `vn` | Cư trú VN → `country_shard_map` → `vn` |
| `account_directory` (email → `vn`) | Account global | Để login tìm được |
| Branch Đà Nẵng + các phòng | Catalogue shard `vn` | Branch ở VN |
| Branch Phuket + các phòng | Catalogue shard `th` | Branch ở TH |
| `provider_search_doc` | Search shard `vn` **và** `th` (mỗi shard một document) | Provider có branch ở cả hai → search theo city ở nước nào cũng chỉ đọc một shard mà vẫn có tên/logo provider |
| `provider_shard_directory` | Search global: `{vn: 1 branch, th: 1 branch}` | Tra theo `providerId` biết phải đọc shard nào |
| Booking phòng ở Phuket | Booking shard `th` + `booking_directory` | Booking theo nước của branch, không theo nước của chủ |

Nếu người chủ chuyển sang cư trú ở **Thái Lan**: chỉ phần **Account** chuyển từ `vn` sang `th` (SM-04). Branch, phòng, booking **không** di chuyển vì chúng shard theo nước của branch.

Bảng `country_shard_map` đề xuất ([[design-rationales/geography-design-rationales/03-administrative-division-model#5. Quy tắc chọn shard|Geo Model §5]], chờ chốt với CP ở D05):

| `country_code` cư trú | `shard_id` |
|---|---|
| `VN` | `vn` |
| `TH` | `th` |
| `LA`, `KH`, `MM` | `th` |
| `MY`, `SG`, `ID`, `PH`, `BN`, `TL` và nước ngoài SEA | `vn` |

Hệ quả demo: đổi cư trú VN → TH thì **chuyển shard**; đổi VN → SG thì **không chuyển** (cùng `vn`), chỉ update tại chỗ - đúng hai nhánh của PP-PROFILE-U02.

## 8. Các flow chi tiết

Nguyên tắc chung của **mọi** flow: (1) xác định shard **trước** khi chạm dữ liệu shard; (2) nguồn xác định là theo thứ tự **giá trị shard key có sẵn trong request** → **Redis cache** → **directory global**; (3) không bao giờ thử lần lượt các shard.

```mermaid
flowchart TD
    REQ["Request tới service"] --> Q1{"Request có sẵn<br/>shard key?<br/>(cityCode, countryCode)"}
    Q1 -- "Có" --> D1["Lấy 2 ký tự đầu<br/>→ shard_id"]
    Q1 -- "Không, chỉ có ID<br/>(email, bookingId, roomId)" --> Q2{"Redis routing cache<br/>có key?"}
    Q2 -- "Hit" --> D2["Dùng shard_id trong cache"]
    Q2 -- "Miss" --> D3["Đọc directory global<br/>rồi ghi lại cache"]
    D3 -- "Không có dòng" --> NF["404 / sai thông tin<br/>(không quét shard)"]
    D1 --> EXEC["Truy vấn đúng 1 shard"]
    D2 --> EXEC
    D3 --> EXEC
    style REQ fill:#eaecee,stroke:#5D6D7E,color:#1a1a1a
    style EXEC fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style NF fill:#fadbd8,stroke:#c0392b,color:#1a1a1a
    style D1 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style D2 fill:#fadbd8,stroke:#c0392b,color:#1a1a1a
    style D3 fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
```

### 8.1. Đăng ký tài khoản local (PP-REG-S02, PP-REG-U03)

```mermaid
sequenceDiagram
    autonumber
    participant FE as Provider FE
    participant ACC as Account Service
    participant G as Account DB global
    participant SH as Account DB shard vn
    FE->>ACC: POST /auth/register (email, phone, countryOfResidence = VN...)
    ACC->>G: SELECT shard_id FROM country_shard_map WHERE country_code = 'VN'
    G-->>ACC: vn
    ACC->>ACC: Sinh provider_id (UUID) ở ứng dụng
    ACC->>G: INSERT account_directory PENDING (provider_id, email, phone, shard_id = vn)
    Note over ACC,G: UK email / phone toàn hệ thống: trùng thì 409, dừng ở đây
    ACC->>SH: INSERT provider_account (shard_id = vn), outbox
    ACC->>G: account_directory PENDING sang ACTIVE, outbox gửi email
    ACC-->>FE: 201 PENDING_ACTIVATION, email kích hoạt gửi sau bước 7
```

| Bước | Giải thích |
|---|---|
| 2 | Quy tắc chọn shard Account = tra `country_shard_map` |
| 4 | UUID sinh ở ứng dụng để biết ID trước khi ghi vào hai nơi (directory và shard) |
| 5 | Directory ghi trước để **giữ chỗ** email/phone. Nếu bước 6 lỗi phải xóa dòng directory (bù trừ). Từ PQ-44 directory ở instance riêng nên **cả hai nước** đều cần `PENDING` + lease + bù trừ; bước 7 finalize (đề xuất, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.1. Định danh và `account_directory`\|D05 §5.1]]) |
| 6 | Bản ghi tài khoản nằm ở đúng shard - đây là "bằng chứng bắt buộc" của PP-REG-U03 |

### 8.2. Login bằng email hoặc phone (PP-LOGIN-U03, U04)

```mermaid
sequenceDiagram
    autonumber
    participant FE as Provider FE
    participant ACC as Account Service
    participant RC as Redis Login Routing Cache
    participant G as Account DB global
    participant SH as Account DB shard (vn hoặc th)
    FE->>ACC: POST /auth/login (email hoặc phone, password)
    ACC->>RC: GET route:email:{email} (hoặc route:phone:{phone})
    alt Cache hit
        RC-->>ACC: {shardId: vn, providerId}
    else Cache miss
        ACC->>G: SELECT shard_id, provider_id FROM account_directory WHERE email = ?
        G-->>ACC: vn, providerId
        ACC->>RC: SET route:email:{email} TTL 24 h
    end
    ACC->>SH: SELECT provider_account WHERE provider_id = ? (chỉ shard vn)
    ACC->>ACC: Kiểm tra status ACTIVE, verify password_hash
    ACC-->>FE: JWE access token + refresh token
```

| Điểm cần nói khi demo | Giải thích |
|---|---|
| Routing ≠ authentication | Cache chỉ nói "tài khoản ở shard nào". Mật khẩu vẫn kiểm tra với `password_hash` **trong shard** (PP-LOGIN-U04 ghi rõ) |
| Phone cũng không quét | `account_directory` có `UK phone_e164` nên phone miss cache vẫn tra được (G09) |
| Cache sai thì sao | Chỉ xảy ra sau chuyển shard; SM-04 T3 xóa mọi `route:*` của tài khoản ngay khi đổi directory. Phòng thủ thêm: nếu shard trả "không có dòng" thì đọc lại directory đúng một lần (PQ-26, D05 §4.2) |
| Redis chết | Đọc thẳng `account_directory` - chậm hơn nhưng vẫn đúng shard |
| Bộ đếm sai 5 lần | Key `login:fail:{providerId}` gắn với `providerId` (lấy từ bước route) nên email và phone dùng chung bộ đếm ([[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#2a. R11 - Bộ đếm login sai bằng Redis\|R11]]) |

### 8.3. Sửa hồ sơ - không đổi shard (PP-PROFILE-U01)

| Bước | Hành động |
|---|---|
| 1 | Access token có `providerId` → tra `account_directory` / cache ra shard hiện tại |
| 2 | Nếu `country_of_residence` không đổi, **hoặc** đổi sang nước có cùng `shard_id` (VN → SG đều `vn`) → `UPDATE` tại shard hiện tại, có `version` (optimistic lock) |
| 3 | Ghi outbox `pp.account.provider-changed` để Search / Booking cập nhật bản sao |

### 8.4. Sửa hồ sơ đổi shard - shard migration (PP-PROFILE-U02, SM-04)

Ví dụ: chủ "Saigon Stay" đổi cư trú VN → TH. `country_shard_map['TH'] = th` ≠ `vn` → phải chuyển.

```mermaid
sequenceDiagram
    autonumber
    participant ACC as Account Service
    participant G as Account DB global
    participant SRC as shard vn (nguồn)
    participant DST as shard th (đích)
    participant RC as Redis Login Routing Cache
    ACC->>G: Không có lần chuyển chưa xong, directory ACTIVE: INSERT shard_migration (STARTED), MIGRATING
    Note over ACC,G: Chặn sửa hồ sơ khác trong lúc chuyển
    ACC->>SRC: migrating_to = th và commit (đóng băng mọi ghi của tài khoản)
    Note over ACC,SRC: Login, refresh trả lỗi thử lại được trong vài giây
    ACC->>SRC: Đọc mọi bảng của tài khoản
    ACC->>DST: DELETE rồi INSERT provider_account, profile, sso_identity, tokens, lock, login_attempt (1 transaction)
    ACC->>G: shard_migration STARTED sang COPIED (có điều kiện)
    ACC->>G: 1 transaction: shard_id = th, ACTIVE, DIRECTORY_SWITCHED, outbox provider-changed
    ACC->>RC: DEL mọi route:* của tài khoản
    Note over ACC,RC: Từ giây này login đi tới shard th
    ACC->>G: Kiểm directory trỏ đích
    ACC->>DST: Kiểm đích có account
    ACC->>SRC: DELETE bản ghi cũ ở shard vn
    ACC->>G: migration = SOURCE_PURGED → COMPLETED
```

| Trạng thái `shard_migration` | Dữ liệu "đúng" đang ở | Login đi tới | Nếu lỗi |
|---|---|---|---|
| `STARTED` | Nguồn | Lỗi `retryable` khi đã đóng băng | Chuyển `ROLLING_BACK` |
| `COPIED` | Nguồn (đích là bản copy) | Lỗi `retryable` | Chuyển `ROLLING_BACK` |
| `ROLLING_BACK` | Nguồn | Lỗi `retryable` khi còn đóng băng | Chặn lần chuyển mới; hoàn tất cleanup rồi đặt `ROLLED_BACK` và directory `ACTIVE` trong cùng TX-G |
| `DIRECTORY_SWITCHED` | **Đích** | **Đích** | `FAILED`: job thử lại việc xóa nguồn; login không ảnh hưởng |
| `COMPLETED` | Đích | Đích | - |

Điểm mấu chốt: **cái công tắc là một dòng `account_directory`**. Trước khi bật, mọi thứ đọc nguồn; sau khi bật, mọi thứ đọc đích. Không có lúc nào login phải "thử cả hai shard" - đúng PP-LOGIN-U03. Đây cũng là lý do D03 R1 gộp Account + Profile vào **một** service: chuyển shard chỉ là việc trong một service, không cần saga liên service. Từ PQ-22 và PQ-44 các bước chạy trên **ba instance** nên phải đóng băng bằng `migrating_to` và chạy lại được sau crash ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.2. Chuyển shard tài khoản (SM-04, PP-PROFILE-U02)|D05 §5.2]]).

### 8.5. Tạo branch và phòng (Catalogue)

| Bước | Hành động | Shard |
|---|---|---|
| 1 | Lễ tân tạo branch với `city_code = TH-HKT` | `BranchShardResolver`: `TH` → `th` |
| 2 | Kiểm tra `country_code` = tiền tố `city_code`, FK `city_code` có trong bảng `city` **của shard `th`** | Reference data copy trong shard |
| 3 | `INSERT room_directory (room_id → th, ACTIVE)` ở global **trước**, rồi `INSERT room_listing`... + outbox vào shard `th` (branch tương tự với `branch_directory`, đề xuất) | Hai instance nên không chung transaction; dòng mồ côi do reconciler dọn (D05 §5.4) |
| 4 | Outbox `pp.catalogue.listing-changed` (có `country_code`) | Search, Booking, PMS nhận event và ghi bản sao vào **shard `th` của DB mình** |
| 5 | Xóa phòng (PP-ROOM-S04): chuyển dòng sang `archived_room_listing` **cùng shard** + outbox; applier đặt `room_directory.state = ARCHIVED` sau | Mở booking cũ vẫn tìm được phòng đã archive |

Event mang `country_code` nên mỗi service đích tự chọn shard của nó bằng cùng quy tắc - không service nào phải hỏi service khác "phòng này ở shard nào".

### 8.6. Search (PP-SEARCH-U01) - theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#R11 - Search không có city thì truy vấn shard nào (PP-SEARCH-U01)|D03 R11]]

| Request từ CP mang | Shard được đọc | Cách xác định |
|---|---|---|
| `cityCode = VN-DAD` (tìm phòng, sự kiện) | Chỉ `vn` | 2 ký tự đầu của `cityCode` (contract D2), không cần tra gì |
| `providerId` | Các shard có branch của provider | Search Cache `provider:{providerId}:shards`, miss → `provider_shard_directory` |
| Chỉ từ khóa tên provider, không city (**không xảy ra với CP**: `cityCode` bắt buộc ở PP-API-02) | `vn` và `th` **song song** | Tiêu chí không giới hạn nước nên cả 2 shard đều "liên quan"; fan-out bị chặn ở số nước squad phục vụ (2), không tăng theo số provider |

```mermaid
sequenceDiagram
    autonumber
    participant CP as Customer Portal
    participant K as Kafka
    participant S as Search Service
    participant SC as Redis Search Cache
    participant SV as Search DB shard vn
    CP->>K: rs.search.request (cityCode = VN-DAD, dates, filters)
    K->>S: consume
    S->>SC: GET ver:VN-DAD rồi GET search:VN-DAD:ver:hash
    alt Cache hit
        SC-->>S: trang kết quả
    else Cache miss
        S->>S: "VN-DAD" → "VN" → shard vn
        S->>SV: ALL bằng pg_trgm, hoặc ANY (Elasticsearch khớp chữ trước), lọc còn phòng + rating (chỉ shard vn)
        SV-->>S: rows
        S->>SC: SET page TTL 60 s
    end
    S->>K: response (correlation id)
```

Vì `rating_summary_snapshot` và `provider_search_doc` nằm **cùng shard** với phòng, một truy vấn có đủ tên, logo, rating - không phải đọc shard khác hay gọi CP (API Contract Rationale D3).

### 8.7. Booking - Primary Resource (BE-M07, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#R10 - Định tuyến `bookingId` tới đúng shard (BE-M07)|D03 R10]])

| Thao tác | Request mang | Shard | Ghi chú |
|---|---|---|---|
| Tạo booking (`rs.booking.create.request`) | Khóa nghiệp vụ và phòng / quote của một branch | Shard của branch ở lần ghi directory đầu tiên | Global cố định shard và fingerprint **trước** transaction giữ phòng. Retry khớp dùng shard đã ghi; request đổi phòng hoặc shard bị từ chối (D05 §5.3). |
| Xem / hủy / duyệt / outcome (`GET /bookings/{bookingId}`...) | Chỉ `bookingId` (UUID) | Redis `booking:{bookingId}:shard` → miss thì `booking_directory` | Không bao giờ quét mọi shard |
| Danh sách booking của lễ tân | `providerId` | Cả 2 shard song song (PQ-24) | Một shard lỗi thì trả lỗi thử lại được, không trả thiếu (D05 §4.2) |

Giữ phòng (`SELECT ... FOR UPDATE` trên `room_night_inventory`) là **transaction trong một shard** vì inventory, replica phòng và reservation của cùng một branch luôn nằm cùng shard - đây là lợi ích lớn của việc shard theo nước của branch: không bao giờ cần transaction xuyên shard cho việc giữ phòng.

## 9. Trade-off và rủi ro

| Được | Mất / rủi ro | Giảm thiểu |
|---|---|---|
| Search theo city, giữ phòng, booking chỉ đụng 1 shard | **Hot shard**: nếu đa số chỗ ở là VN, shard `vn` gánh phần lớn tải (API Contract Rationale đã ghi hạn chế này) | Chấp nhận ở quy mô assignment; mở rộng bằng cách tách theo city trong cùng nước (cần đổi quy tắc + directory) |
| Đổi shard tài khoản bằng một dòng directory | Directory global là **điểm phụ thuộc chung** của mọi login | Redis cache phía trước; bảng rất nhỏ, instance riêng nên lỗi của `vn` không kéo theo (PQ-44); không standby nào |
| Email duy nhất toàn hệ thống | Ghi 2 nơi (directory + shard) khi đăng ký | Cả hai shard khác instance với directory (PQ-44): `PENDING` + lease + bù trừ (D05 §5.1) |
| Giải thích dễ trong phỏng vấn (bảng tra, không có hàm băm) | Thêm nước mới = thêm shard / sửa map, phải migrate tài khoản bị đổi map | `shard_migration` dùng lại được cho migrate hàng loạt |
| FK thật cho `city` trong shard | Thêm city phải ghi mọi shard | Hiếm khi đổi |
| Không cần transaction xuyên shard cho nghiệp vụ cốt lõi | Báo cáo tổng (ví dụ tổng doanh thu mọi nước) phải gộp nhiều shard | Không có requirement như vậy; nếu cần, gộp ở tầng ứng dụng |

## 10. Điểm còn mở và chỗ chưa nhất quán

Đã chuyển O1 → O6 sang [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team|Pending Questions - Chốt ở D05]] (O2 ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/03-cp-team|PQ-10]]). Cả sáu điểm đã có lời giải ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Walkthrough]] (2026-11-25).

## 11. Cheat sheet trả lời phỏng vấn

| Câu hỏi | Trả lời ngắn |
|---|---|
| Primary Resource của PP là gì, shard thế nào? | `reservation` ở Booking DB, shard theo nước của branch (`vn`, `th`) - BE-M07 |
| Shard key của account là gì, vì sao? | `country_of_residence` qua `country_shard_map`: là trường người dùng sửa được nên demo được PP-PROFILE-U02; bảng tra dễ giải thích hơn hàm băm |
| Login bằng email tìm shard thế nào mà không quét? | Redis `route:email:*` → miss thì `account_directory` → đọc đúng 1 shard → verify password trong shard. Routing không phải xác thực |
| Login bằng phone? | `account_directory` có `UK phone_e164`, cùng cơ chế |
| Đổi nước cư trú thì sao? | Cùng shard → update tại chỗ; khác shard → SM-04: copy → bật công tắc directory → xóa cache → xóa nguồn; lỗi trước công tắc thì rollback |
| Vì sao không hash theo ID? | Search theo city sẽ phải quét mọi shard (vi phạm PP-SEARCH-U01) và không đổi shard được khi sửa dữ liệu |
| Vì sao không nhét mã nước vào UUID? | Contract chốt UUID; ID phải bất biến khi tài khoản đổi shard |
| Search không có city đọc shard nào? | Theo `providerId` → directory; theo `roomId` → directory. Tìm theo tên luôn kèm `cityCode` (PP-API-02) nên chỉ 1 shard |
| Giữ phòng có cần transaction phân tán không? | Không: inventory, replica và reservation của một branch luôn cùng shard |
| Rủi ro lớn nhất? | Hot shard `vn`; directory global là điểm phụ thuộc chung (giảm bằng Redis) |

## 🔗 Liên kết kiến thức
- [[design-rationales/geography-design-rationales/03-administrative-division-model#5. Quy tắc chọn shard|Geo Model §5 - Quy tắc chọn shard]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|D04 Data Model Rationale (R7 directory)]]
- [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side Rationale (D2, D3)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Service Decomposition (R1, R10, R11, R12)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/02-account-service-field-guide|Account Service Field Guide]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-04 Shard migration|SM-04 Shard migration]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/00-index|D05 Data Storage Strategy]]
- [[knowledge/w8/02-data-management/02-database-per-service|Database per Service (W8)]]
