---
id: HO-M1-03
tags: [handoff, milestone-1, erd, conventions, data-model, pps, cps]
aliases: [ERD Design Conventions, Quy ước thiết kế ERD squad]
status: Draft
created: 2026-11-24
---
# 📐 ERD & Database Design Conventions (dùng chung CP + PP)

> [!abstract] Tóm tắt
> Bộ quy ước PP đề xuất để **cả squad vẽ ERD giống nhau** (Forum D01 Q1, Q3: một ký hiệu, tham chiếu liên service nhất quán; CP K39 đã chọn crow's foot + nét đứt). Gồm 4 nhóm: ký hiệu crow's foot, cột khóa và kiểu dữ liệu (enum ghi `ENUM(A, B, C)`), quy ước đặt tên/thiết kế bảng (soft delete, archive, object key, outbox...), và cách bố cục trên Excalidraw. Sơ đồ mẫu để team CP copy: [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/03-erd-conventions-sample.excalidraw|ERD Conventions Sample]]. Trạng thái: **đề xuất, chờ CP đồng ý** (S1-14).

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index|HO-M1-03]] · ← Prev [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/01-d04-data-model-handoff|Handoff]] · Next → [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Sơ đồ mẫu]] |
| 2 | [[#2. Ký hiệu crow's foot]] |
| 3 | [[#3. Cột khóa]] |
| 4 | [[#4. Kiểu dữ liệu]] |
| 5 | [[#5. Đặt tên]] |
| 6 | [[#6. Mẫu thiết kế bảng bắt buộc]] |
| 7 | [[#7. Bố cục trên Excalidraw]] |
| 8 | [[#8. Checklist trước khi nộp ERD]] |

## 1. Sơ đồ mẫu

![[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/03-erd-conventions-sample.excalidraw]]

Bản áp dụng đầy đủ cho PP: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw|Provider Portal ERD per Service]].

## 2. Ký hiệu crow's foot

| Ký hiệu ở đầu đường | Tên | Nghĩa (đọc từ bảng chạm ký hiệu) | Ví dụ trong PP |
|---|---|---|---|
| `\|\|` hai vạch | exactly one | Đúng 1 dòng của bảng này ứng với 1 dòng ở đầu kia | `provider_account` → `provider_profile` (1 : 1) |
| `o\|` tròn + vạch | zero or one | 0 hoặc 1 | `reservation` → `escrow_transaction` |
| `\|<` vạch + chân chim | one or many | ≥ 1 | `rating_stats_result` → `rating_subcategory_stat` |
| `o<` tròn + chân chim | zero or many | ≥ 0 | `branch` → `room_listing` |

| Kiểu đường | Khi nào dùng |
|---|---|
| **Nét liền** | FK trong **cùng một database**, DB kiểm tra được (`REFERENCES`) |
| **Nét đứt** | Tham chiếu bằng ID, **không** có ràng buộc DB: sang service khác, sang database khác của cùng service (instance `global` ↔ shard), hoặc sang object storage |

- Đường vuông góc (orthogonal), đi ra từ **dòng PK** của bảng cha và đi vào **dòng FK** của bảng con; tuyến dọc chỉ khi hai bảng xếp chồng.
- Nhiều bảng con cùng phía của một bảng cha dùng chung một **trục (trunk)** rồi tách nhánh.
- Tham chiếu sang service khác: vẽ một **stub** (bảng viền đứt, nền xám, header `<tên bảng gốc>` + `ref only - <Service sở hữu>`, chỉ có một dòng khóa) rồi nối nét đứt từ stub tới cột `RF`.
- Stub đặt **bên ngoài** boundary của service đang vẽ. **Mỗi service được tham chiếu có đúng một khung đại diện** trong view: khung viền đứt mang tên service đó, chứa **tất cả** stub của service đó (màu của service đó; hệ thống ngoài như Customer Portal dùng xám `#5D6D7E`). Nét đứt đi thẳng xuyên qua cạnh boundary. Nhờ vậy nhìn boundary là biết bảng nào thuộc service nào, mỗi service vẽ được thành **một file riêng**, và ERD gộp squad (D16) chỉ cần thay stub bằng bảng thật.
- Đặt stub sát cạnh gần bảng con nhất và căn dòng khóa của stub thẳng hàng với cột `RF` để đường thẳng, không gấp khúc.

## 3. Cột khóa

| Ký hiệu | Nghĩa | Đường đi kèm |
|---|---|---|
| `PK` | Primary key (nhiều dòng `PK` = khóa ghép) | - |
| `FK` | Foreign key cùng database | Nét liền |
| `UK` | Unique (unique index) | - |
| `SK` | Shard key: cột quyết định bản ghi nằm ở shard nào | - |
| `RF` | Reference by ID sang nơi khác (service khác, database khác, object key) | **Bắt buộc** đúng một nét đứt |
| Ghép | `PK,FK`, `FK,UK`, `PK,RF`, `RF,UK` | Theo thành phần |

Quy tắc nhất quán: mỗi cột `RF` có **đúng một** nét đứt; mỗi nét đứt kết thúc ở một cột `RF`. ID chỉ được sao chép để hiển thị thì đặt trong `JSONB` snapshot, không phải `RF` (ví dụ `room_replica.branch_ref`).

## 4. Kiểu dữ liệu

| Kiểu | Quy tắc | Ví dụ |
|---|---|---|
| Enum | Ghi **đúng** `ENUM(V1, V2, ...)` liệt kê **mọi** giá trị, chữ hoa `SNAKE_CASE`, trùng tên enum trong API contract `01-shared-types.md`; dài quá ~38 ký tự thì xuống dòng sau dấu phẩy, thụt 5 khoảng | `ENUM(PENDING_APPROVAL, CONFIRMED, CANCELLED)` |
| Mảng enum | `ENUM(...)[]` | `room_search_doc.amenities` |
| Nullable | Thêm hậu tố ` NULL`; không ghi gì = `NOT NULL` | `TIMESTAMPTZ NULL` |
| ID | `UUID` (khớp contract); riêng log tăng nhanh dùng `BIGINT` | `login_attempt.attempt_id` |
| Thời điểm | `TIMESTAMPTZ`, lưu UTC; ngày lưu trú dùng `DATE` theo múi giờ của branch | `check_in DATE` |
| Tiền | `NUMERIC(10,2)` + `currency CHAR(3)`; không dùng `FLOAT` | `total_amount` |
| Phần trăm, rating | `NUMERIC(5,2)`, `NUMERIC(2,1)` | `percent_off` |
| Mã | `CHAR(2)` quốc gia ISO, `VARCHAR(6)` `cityCode` `VN-SGN` | |
| Snapshot | `JSONB` cho value object sao chép tại một thời điểm | `booking_quote.applied_discount` |
| Full-text | `TSVECTOR`; ở Search Service là đường lùi của Elasticsearch 🎁 (D05 §7.4) | `search_vector` |

## 5. Đặt tên

| Đối tượng | Quy tắc | Ví dụ |
|---|---|---|
| Bảng | `snake_case`, **số ít**, tiếng Anh | `reservation`, `room_image` |
| PK | `<thực thể>_id` | `booking_id` (giữ tên contract `bookingId`) |
| FK / RF | Trùng tên PK được tham chiếu | `room_id` |
| Thời điểm | Hậu tố `_at` | `archived_at` |
| Boolean | Mệnh đề đúng/sai | `succeeded`, `shared_to_pms` |
| Bản sao từ service khác | Hậu tố `_replica` (dùng để ghi) hoặc `_doc` (read model search) | `room_replica` |
| Thư mục shard / global | Ghi ở dòng 2 header: `shard: vn \| th`, `global (not sharded)`, `reference data, copied to every shard`, `single database` | |

## 6. Mẫu thiết kế bảng bắt buộc

| Mẫu | Cột / bảng | Dùng khi | Ví dụ PP |
|---|---|---|---|
| **Soft delete** | `deleted_at TIMESTAMPTZ NULL`; truy vấn active lọc `deleted_at IS NULL`; unique index có điều kiện `WHERE deleted_at IS NULL` | Xóa nhưng phải giữ tham chiếu và lịch sử | `branch`, `room_image`, `provider_account` |
| **Archive table** | Bảng `archived_<tên>` giữ nguyên PK, chuyển dòng trong một transaction | Requirement bắt "chuyển sang bảng riêng" | `archived_room_listing` (PP-ROOM-S04) |
| **Object key, không lưu file/URL** | `*_object_key VARCHAR(255)` (`RF`, nét đứt tới bucket); URL công khai ghép khi đọc (base URL + key, không hết hạn - CP P1) | Ảnh, logo | `room_image.object_key` → R2 `pp-room-images` |
| **Optimistic lock** | `version INT`, tăng mỗi lần update | Bảng nhiều instance cùng sửa | `reservation`, `room_listing` |
| **Audit** | `created_at`, `updated_at` | Aggregate root | |
| **Transactional outbox** | `outbox_message` | Mọi service publish Kafka | Vẽ một lần trong panel Common tables |
| **Idempotent consumer** | `processed_message (message_id, consumer_group)` | Mọi service consume Kafka | như trên |
| **Directory cho shard** | Bảng global `<thực thể>_directory (id → shard_id)` + Redis cache | Request chỉ mang ID, cần tìm shard | `account_directory`, `booking_directory`, `room_directory` |
| **Bảng tham chiếu nhân bản** | Copy vào mọi shard để FK vẫn là nét liền | Dữ liệu nhỏ, ít đổi | `country`, `city` |
| **Local replica (CQRS)** | Bảng `_replica` nạp từ Kafka, có `source_version` để bỏ event cũ | Service cần dữ liệu của service khác khi xử lý | `room_replica`, `provider_replica` |
| **State machine** | Cột `status ENUM(...)` + bảng chuyển trạng thái | Mọi vòng đời | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines\|State Machines]] |

## 7. Bố cục trên Excalidraw

| # | Quy tắc |
|---|---|
| B1 | Mỗi service một **boundary** chữ nhật viền đứt, màu riêng; tiêu đề = tên service, dòng phụ = DB engine + cách shard + vai trò |
| B2 | Bảng = header màu service (tên bảng + tag vị trí) + thân 3 cột key / name / type, chữ monospace để thẳng cột, dòng xen kẽ nền xám nhạt |
| B3 | Redis và object storage = hộp bo góc (không phải bảng ERD), ghi key pattern / value / TTL |
| B4 | Cha bên trái hoặc phía trên, con bên phải hoặc phía dưới; không đường nào cắt qua bảng |
| B5 | Có panel legend trên cùng sơ đồ; panel "Common tables" vẽ `outbox_message`, `processed_message` một lần |
| B6 | Không emoji/icon; sinh bằng script thì id text đúng 8 ký tự ([[obsidian-skills/05-excalidraw\|Excalidraw rules]]) |
| B7 | Màu đề xuất: Account `#1F618D`, Catalogue `#1E8449`, Search `#AF601A`, Booking `#6C3483`, Rating `#117A65`, Event `#922B21`, PMS `#2E4053`, stub `#D5D8DC`. CP chọn bảng màu riêng nhưng giữ stub xám để bản gộp đọc được |
| B8 | **Mỗi service một file ERD**, có legend ở trên cùng; thêm một file legend + Common tables. Bản tổng (nếu có) chỉ đặt các service cạnh nhau, không vẽ thêm gì |
| B9 | Stub đặt **ngoài** boundary; mỗi service được tham chiếu có **đúng một** khung viền đứt mang tên service đó, gom mọi stub của nó (ví dụ Booking: `order` và `customer` chung khung Customer Portal) (màu service đó, hệ thống ngoài màu xám `#5D6D7E`); khung cách boundary đủ rộng, không chạm nhau; dòng khóa stub thẳng hàng với cột `RF` |
| B10 | **Cả squad vẽ ERD bằng Excalidraw** theo đúng quy ước này (CP C3 / K46, 2026-11-24, [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#2b. R12 - R14: quyết định chốt từ D04 Pending Decisions\|Rationale R14]]); Mermaid chỉ dùng để nháp. Bản gộp squad: CP (Dat, T05) chép các file ERD của PP rồi thay stub bằng bảng thật; PP (Bach) review trên PR; task S2-04 của PP gắn vào cùng PR. Bản cũ (khác công cụ, cùng ký hiệu) không còn dùng |

## 8. Checklist trước khi nộp ERD

- [ ] Mỗi service một boundary, đúng database-per-service (BE-U03)
- [ ] Mọi cột enum ghi `ENUM(...)` đủ giá trị, khớp `01-shared-types.md`
- [ ] Mỗi `RF` có đúng một nét đứt tới stub / bảng global / store
- [ ] Stub nằm ngoài boundary; mỗi service được tham chiếu có đúng một khung đại diện chứa mọi stub của nó; không có bảng của service khác nằm trong boundary
- [ ] Mỗi service một file ERD
- [ ] Không có FK nét liền vượt boundary
- [ ] Bảng shard có cột `SK` và tag `shard: ...`
- [ ] Có legend; không emoji; 0 đường cắt bảng
- [ ] Mỗi cột `status` có state machine tương ứng

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Forum D01 Interpretation]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Data Model per Service Rationale]]
- [[obsidian-skills/05-excalidraw|Excalidraw rules]]
