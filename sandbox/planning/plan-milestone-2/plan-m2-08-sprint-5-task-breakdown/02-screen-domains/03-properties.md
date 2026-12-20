---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, domain, catalogue, search, pps]
aliases: [I03 Properties & Search, Sprint 5 Properties]
domain: I03
status: Draft
created: 2026-12-20
updated: 2026-12-20
---
# 🏨 I03 Properties & Search

> [!abstract] TL;DR
> Màn Properties và Room detail chạy trên Room Catalogue Service. Phần ẩn: event chi nhánh, listing; API thành phố dùng chung với CP; **Search Service** dựng từ chính dữ liệu phòng này để trả CP qua Kafka.
> **11 task · 38 h · PIC Tran Dinh Hai · Deadline 23/12 23:59 · Reviewer Luong Chi Bach**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/02-dashboard-notifications|I02 Tổng quan]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|I04 Discounts]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/00-index|PLAN-M2-13]] (người làm domain tự thêm note)

## 1. Luồng

```mermaid
flowchart LR
    UI["🖥️ Properties<br/>Room detail"] --> GW["Gateway"] --> CAT["Room Catalogue<br/>S5-28 → S5-33"]
    CAT --> R2["R2 pp-room-images"]
    CAT --> K["Kafka: chi nhánh,<br/>listing"]
    K --> SE["Search read model<br/>S5-34"]
    ACC["I01 ProviderChanged"] --> SE
    BK["I05 inventory"] --> SE
    RT["I06 rating summary"] --> SE
    CP["CP"] -- "request Kafka" --> SQ["Search trả lời<br/>S5-35 → S5-37"]
    SE --- SQ
    style UI fill:#1F618D,stroke:#154360,color:#ffffff
    style K fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style CP fill:#eaecee,stroke:#7f8c8d,color:#1a1a1a
```

## 2. Việc

Mức: 🔴 bắt buộc trước deadline domain (23/12 23:59) · 🟡 được trễ sang Sprint 6.

| ID | Việc | US | Loại | Mức | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-28 | Chi nhánh VN, TH; API thành phố; event chi nhánh | M2-05.1, M2-05.8 | Màn | 🔴 | 23/12 23:59 | 5 h |
| S5-29 | Tạo phòng có số lượng; event listing | M2-05.2 | Màn | 🔴 | 23/12 23:59 | 4 h |
| S5-30 | Danh sách, chi tiết, sửa phòng và số trống | M2-05.3 | Màn | 🔴 | 23/12 23:59 | 5 h |
| S5-31 | 4 tiện nghi | M2-05.6 | Màn | 🔴 | 23/12 23:59 | 2 h |
| S5-32 | Nhiều ảnh mỗi phòng lên R2, kiểm file | M2-05.5 | Màn | 🔴 | 23/12 23:59 | 4 h |
| S5-33 | Lưu trữ phòng | M2-05.4 | Màn | 🔴 | 23/12 23:59 | 3 h |
| S5-34 | Search: read model từ snapshot provider, listing, inventory, rating | M2-06.7 | Ẩn | 🔴 | 23/12 23:59 | 4 h |
| S5-35 | Search: tìm theo từ khóa, thành phố, loại qua Kafka | M2-06.1 | Ẩn | 🔴 | 23/12 23:59 | 4 h |
| S5-36 | Search: tóm tắt, chi tiết provider | M2-06.2 | Ẩn | 🟡 | 23/12 23:59 | 2 h |
| S5-37 | Search: listing còn trống kèm ảnh | M2-06.3 | Ẩn | 🔴 | 23/12 23:59 | 3 h |
| S5-38 | Infra + seed: topic chi nhánh, listing, search; seed chi nhánh, phòng, ảnh | M2-13.1 | Infra | 🔴 | 23/12 23:59 | 2 h |
| | **Tổng** | | | | | **38 h** |

Sau Sprint 5: M2-06.4 full-text search 🎁, M2-06.5 cursor cho kết quả, M2-06.6 đọc đúng shard và cache (Sprint 6).

## 3. API màn đang gọi

Tiền tố `/api/v1` (client tự ghép). Nguồn: `propertyService.ts`.

| Method               | Path                                                                     | Task  |
| -------------------- | ------------------------------------------------------------------------ | ----- |
| `GET`                | `/api/v1/cities`                                                         | S5-28 |
| `GET`, `POST`, `PUT` | `/api/v1/branches`, `/api/v1/branches/{id}`                              | S5-28 |
| `POST`               | `/api/v1/listings`                                                       | S5-29 |
| `GET`, `PUT`         | `/api/v1/listings`, `/api/v1/listings/{id}`                              | S5-30 |
| `PUT`                | `/api/v1/listings/{id}/amenities`                                        | S5-31 |
| `POST`, `DELETE`     | `/api/v1/listings/{id}/images`, `/api/v1/listings/{id}/images/{imageId}` | S5-32 |
| `POST`               | `/api/v1/listings/{id}/archive`                                          | S5-33 |

CP gọi city list qua `/api/v1/partner/...` theo contract (partner key ở S5-11). Search không có REST, chỉ Kafka.

## 4. Chi tiết task

### S5-28 Chi nhánh và thành phố

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Nút "+" → Chi nhánh mới; icon bút để sửa; chỉ chọn thành phố VN, TH |
| ⚙️ Backend | Chủ sở hữu lấy từ security context (S5-09); bảng theo shard quốc gia; outbox event chi nhánh. `GET /cities` cho màn (JWE) và CP (partner key) |
| 🔍 Kiểm | Tạo chi nhánh Hà Nội, Bangkok; thấy event trên topic |

### S5-29 Tạo phòng

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Hộp thoại phòng mới; bấm Tạo thì tải ảnh lần lượt rồi chuyển sang chi tiết |
| ⚙️ Backend | Một listing = một loại phòng có số lượng; chi nhánh phải thuộc provider đang đăng nhập; outbox event listing |
| 🔍 Kiểm | Tạo phòng số lượng 5; event đủ trường theo catalog |

### S5-30 Danh sách và chi tiết

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Bảng có ảnh, tìm tên, lọc chi nhánh và đã lưu trữ, sắp xếp, 10 dòng/trang; chi tiết sửa giá, số lượng, số trống |
| ⚙️ Backend | Lọc `branchId`, `status`, `q`, `sort` (danh sách cột cho phép, không ghép chuỗi SQL), cursor keyset; số trống > số lượng thì `400`; đổi số trống thì phát event |
| 🔍 Kiểm | Tài khoản khác sửa phòng bị `403` |

### S5-31 Tiện nghi

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Free Wifi, Kitchen, Washing Machine, Pets Allowed; không có tag tự do; có trong event listing. Loại hình provider ở S5-19 |
| 🔍 Kiểm | Bật 2 tiện nghi, tải lại vẫn giữ; event có 2 tiện nghi |

### S5-32 Ảnh phòng

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Kéo thả, thanh %, xóa bằng icon, tối đa 10, ảnh đầu là ảnh bìa |
| ⚙️ Backend | Luồng D19: WebP 1600 px + thumbnail 400 px, lưu object key |
| 🔒 Kiểm file | Tối đa 10 MB mỗi ảnh, 10 ảnh mỗi phòng; kiểm magic bytes (JPEG, PNG, WebP); giải mã lại nên bỏ EXIF (GPS); tên object do server sinh |
| 🔍 Kiểm | Mở `img-pp.roomscanner.me/<key>` thấy ảnh; file giả đổi đuôi bị `400` |

### S5-33 Lưu trữ phòng

| Phần       | Nội dung                                                                                                            |
| ---------- | ------------------------------------------------------------------------------------------------------------------- |
| ⚙️ Backend | Chuyển sang bảng archive, giữ ID; chặn khi còn booking active (inventory snapshot của S5-43); phát event gỡ listing |
| 🔍 Kiểm    | Không có booking: lưu trữ được · còn booking chờ duyệt: bị chặn                                                     |

### S5-34 Search read model

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Consumer 4 snapshot (provider, listing, inventory, rating) → bảng PostgreSQL + index Elasticsearch; idempotent theo ID + version; lệnh dựng lại index từ PostgreSQL |
| 🔍 Kiểm | Gửi lại cùng event 2 lần không nhân bản; xóa index rồi dựng lại ra cùng kết quả |

### S5-35 Search theo từ khóa

| Phần       | Nội dung                                                                                                                                                |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ⚙️ Backend | Consumer request của CP: lọc tên chứa từ khóa, thành phố, loại; trả reply topic kèm correlation ID; message sai schema vào DLT, không làm chết consumer |
| 🔍 Kiểm    | Message mẫu theo D06, reply đúng correlation ID                                                                                                         |

### S5-36, S5-37 Search trả chi tiết và phòng trống

| Task  | Nội dung                                                                       | Kiểm                                           |
| ----- | ------------------------------------------------------------------------------ | ---------------------------------------------- |
| S5-36 | Tóm tắt, chi tiết provider; chỉ trường trong contract                          | Response không có email, điện thoại            |
| S5-37 | Listing còn trống của một provider, URL ảnh R2, số trống từ inventory snapshot | Phòng có ảnh: response có ảnh và số trống đúng |

### S5-38 Infra + seed

Topic chi nhánh, listing, search request, reply; key R2 qua PR `pps-deploy`; seed giống dữ liệu mock của `owner.vn`, `owner.th`.

## 5. Phụ thuộc

| Hướng | Domain             | Cái gì                                                |
| ----- | ------------------ | ----------------------------------------------------- |
| ⬅ Cần | I01                | Route, security filter, `ProviderChanged` (cho S5-34) |
| ⬅ Cần | I05                | Inventory snapshot (S5-33, S5-34)                     |
| ⬅ Cần | I06                | Rating summary (S5-34)                                |
| ➡ Cho | I02, I04, I05, I07 | Phòng có thật                                         |
| ➡ Cho | I06 Event          | Search trả top 2 provider (S5-52)                     |

## 6. Xong khi

- [ ] Tạo chi nhánh, phòng, ảnh trên app-pp; lưu trữ bị chặn đúng khi còn booking
- [ ] Message search mẫu của CP nhận đúng kết quả từ read model
- [ ] Đủ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD]]; màn 4, 5 ở [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10]] tick cột API

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough|D20 Catalogue]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image Flow]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
