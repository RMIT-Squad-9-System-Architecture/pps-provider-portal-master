---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, domain, catalogue, pps]
aliases: [D03 Properties, Sprint 5 Properties]
domain: D03
status: Draft
created: 2026-12-20
updated: 2026-12-20
---
# 🏨 D03 Properties

> [!abstract] TL;DR
> Màn Properties và Room detail chạy trên Room Catalogue Service. Phần ẩn: event chi nhánh, listing cho Search và PMS; API thành phố dùng chung với CP.
> **7 task · 24.5 h · PIC `[CẦN ĐIỀN]`**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/02-dashboard-notifications|D02 Tổng quan]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|D04 Discounts]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-13-domain-properties/00-index|PLAN-M2-13]] (người làm domain tự thêm note)

## 1. Luồng

```mermaid
flowchart LR
    UI["🖥️ Properties<br/>Room detail"] --> GW["Gateway"] --> CAT["Room Catalogue<br/>S5-24 → S5-29"]
    CAT --> R2["R2 pp-room-images<br/>S5-28"]
    CAT --> K["Kafka<br/>event chi nhánh, listing"]
    K --> S["Search"]
    K --> PMS["PMS replica"]
    BK["Booking<br/>inventory snapshot"] -. "chặn lưu trữ" .-> CAT
    style UI fill:#1F618D,stroke:#154360,color:#ffffff
    style K fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 2. Việc

| ID | Việc | US | Loại | Deadline | Giờ |
|---|---|---|---|---|---|
| S5-24 | Chi nhánh VN, TH; API thành phố; event chi nhánh | M2-05.1, M2-05.8 | Màn | 24/12 | 5 h |
| S5-25 | Tạo phòng có số lượng; event listing | M2-05.2 | Màn | 24/12 | 4 h |
| S5-26 | Danh sách, chi tiết, sửa phòng và số trống | M2-05.3 | Màn | 27/12 | 5 h |
| S5-27 | 4 tiện nghi | M2-05.6 | Màn | 27/12 | 2 h |
| S5-28 | Nhiều ảnh mỗi phòng lên R2 | M2-05.5 | Màn | 27/12 | 4 h |
| S5-29 | Lưu trữ phòng | M2-05.4 | Màn | 27/12 | 3 h |
| S5-30 | Infra + seed chi nhánh, phòng, ảnh | M2-13.1 | Infra | 27/12 | 1.5 h |
| | **Tổng** | | | | **24.5 h** |

## 3. API màn đang gọi

| Method | Path | Task |
|---|---|---|
| `GET` | `/cities` | S5-24 |
| `GET`, `POST`, `PUT` | `/branches`, `/branches/{id}` | S5-24 |
| `POST` | `/listings` | S5-25 |
| `GET`, `PUT` | `/listings`, `/listings/{id}` | S5-26 |
| `PUT` | `/listings/{id}/amenities` | S5-27 |
| `POST`, `DELETE` | `/listings/{id}/images`, `/listings/{id}/images/{imageId}` | S5-28 |
| `POST` | `/listings/{id}/archive` | S5-29 |

Nguồn: `propertyService.ts`.

## 4. Chi tiết task

### S5-24 Chi nhánh và thành phố

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Nút "+" → Chi nhánh mới; icon bút để sửa; chỉ chọn thành phố VN, TH |
| ⚙️ Backend | Chỉ chủ sở hữu; bảng theo shard quốc gia; outbox event chi nhánh. `GET /cities` dùng cho màn (JWE) và CP (partner key, S5-46) |
| 🔍 Kiểm | Tạo chi nhánh Hà Nội, Bangkok; thấy event trên topic |

### S5-25 Tạo phòng

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Hộp thoại phòng mới; bấm Tạo thì tải ảnh lần lượt rồi chuyển sang chi tiết |
| ⚙️ Backend | Một listing = một loại phòng có số lượng; outbox event listing |
| 🔍 Kiểm | Tạo phòng số lượng 5; event đủ trường theo catalog |

### S5-26 Danh sách và chi tiết

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Bảng có ảnh, tìm tên, lọc chi nhánh và đã lưu trữ, sắp xếp, 10 dòng/trang; chi tiết sửa giá, số lượng, số trống |
| ⚙️ Backend | Lọc `branchId`, `status`, `q`, `sort`, cursor keyset; số trống > số lượng thì `400`; đổi số trống thì phát event |
| 🔍 Kiểm | Tài khoản khác sửa phòng bị `403` |

### S5-27 Tiện nghi

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Free Wifi, Kitchen, Washing Machine, Pets Allowed; không có tag tự do; có trong event listing. Loại hình provider ở S5-16 |
| 🔍 Kiểm | Bật 2 tiện nghi, tải lại vẫn giữ; event có 2 tiện nghi |

### S5-28 Ảnh phòng

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Kéo thả, thanh %, xóa bằng icon, tối đa 10, ảnh đầu là ảnh bìa |
| ⚙️ Backend | Luồng D19: WebP 1600 px + thumbnail 400 px, lưu object key |
| 🔍 Kiểm | Mở `img-pp.roomscanner.me/<key>` thấy ảnh |

### S5-29 Lưu trữ phòng

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Chuyển sang bảng archive, giữ ID; chặn khi còn booking active (inventory snapshot của S5-35); phát event gỡ listing |
| 🔍 Kiểm | Không có booking: lưu trữ được · còn booking chờ duyệt: bị chặn |

### S5-30 Infra + seed

Topic chi nhánh, listing; key R2 qua PR `pps-deploy`; seed giống dữ liệu mock của `owner.vn`, `owner.th`.

## 5. Phụ thuộc

| Hướng | Domain | Cái gì |
|---|---|---|
| ⬅ Cần | D01 | Route bảo vệ |
| ⬅ Cần | D05 | Booking active (chặn lưu trữ) |
| ➡ Cho | D02, D04, D05, D07 | Phòng có thật |
| ➡ Cho | Backlog không màn | Event cho Search |

## 6. Xong khi

- [ ] Tạo chi nhánh, phòng, ảnh trên app-pp; ảnh có trong `pp-room-images`
- [ ] Lưu trữ bị chặn đúng khi còn booking
- [ ] Đủ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/06-definition-of-done|DoD]]; màn 4, 5 ở [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10]] tick cột API

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough|D20 Catalogue]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image Flow]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
