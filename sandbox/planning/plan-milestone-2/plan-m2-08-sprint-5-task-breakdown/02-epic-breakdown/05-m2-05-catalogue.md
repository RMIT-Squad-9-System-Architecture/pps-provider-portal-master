---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, epic, catalogue, pps]
aliases: [M2-05 Sprint 5, Room Catalogue Service Sprint 5]
epic: M2-05
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# 🏨 M2-05 Room Catalogue Service - Sprint 5

> [!abstract] TL;DR
> Provider tạo chi nhánh VN, TH, listing có số lượng, ảnh R2; CP lấy danh sách thành phố. **22.5 h.** PIC: **Tran Nhat Minh** làm trọn frontend, backend, infra của Epic này.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/00-index|Epic Breakdown]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/04-m2-04-pms-integration|M2-04]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/06-m2-06-search|M2-06]]

Plan của Epic: [[sandbox/planning/plan-milestone-2/plan-m2-13-epic-m2-05-catalogue/00-index|PLAN-M2-13]] · Epic: [#149](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/149)

## 1. Việc

| Việc | US | Deadline | Giờ |
|---|---|---|---|
| Tạo chi nhánh VN, TH, phát event chi nhánh | M2-05.1 #183 | 24/12 | 4 h |
| Tạo listing có số lượng, phát event listing | M2-05.2 #184 | 24/12 | 4 h |
| Danh sách, chi tiết, cập nhật phòng và tình trạng trống | M2-05.3 #185 | 27/12 | 4 h |
| Lưu trữ phòng (archive) | M2-05.4 #186 | 27/12 | 3 h |
| Upload nhiều ảnh mỗi phòng lên R2 | M2-05.5 #187 | 27/12 | 4 h |
| API danh sách thành phố cho CP | M2-05.8 #190 | 27/12 | 2 h |
| Infra + seed: topic chi nhánh, listing; seed chi nhánh, phòng, ảnh VN, TH | - | theo task | 1.5 h |
| **Tổng** | | | **22.5 h** |

## 2. Mô tả chi tiết

> [!note] Đường dẫn API và tên topic dưới đây là gợi ý. Tên chính thức theo API contract và Kafka message catalog (D06); lệch thì sửa contract trước.

### Tạo chi nhánh VN, TH, phát event chi nhánh

US: M2-05.1 #183 · Deadline: 24/12 · 4 h

- **Frontend:** Trang quản lý chi nhánh: danh sách, form tạo (tên, địa chỉ, thành phố, quốc gia chỉ VN, TH).
- **Backend:** `POST`, `GET /api/catalogue/branches`; chỉ chủ sở hữu (user ID từ Gateway); ghi outbox event chi nhánh.
- **Dữ liệu, infra:** Bảng branch theo shard quốc gia; topic event chi nhánh
- **Acceptance criteria:**
  - [ ] Thành phố, quốc gia chỉ trong VN, TH
  - [ ] Event chi nhánh phát lên Kafka
- **Kiểm:** Tạo chi nhánh ở Hà Nội và Bangkok trên app-pp; thấy event trên topic.

### Tạo listing có số lượng, phát event listing

US: M2-05.2 #184 · Deadline: 24/12 · 4 h

- **Frontend:** Form tạo listing trong chi nhánh: loại phòng, số lượng, giá, sức chứa.
- **Backend:** `POST /api/catalogue/listings`: một listing = một loại phòng có số lượng; ghi outbox event listing.
- **Dữ liệu, infra:** Bảng listing; topic event listing
- **Acceptance criteria:**
  - [ ] Một listing = một loại phòng có số lượng
  - [ ] Event listing phát lên Kafka
- **Kiểm:** Tạo listing số lượng 5; event có đủ trường theo catalog.

### Danh sách, chi tiết, cập nhật phòng và tình trạng trống

US: M2-05.3 #185 · Deadline: 27/12 · 4 h

- **Frontend:** Trang danh sách phòng, trang chi tiết, form sửa và cập nhật số phòng trống.
- **Backend:** `GET` danh sách, chi tiết; `PUT` cập nhật; kiểm chủ sở hữu.
- **Dữ liệu, infra:** Bảng listing, availability
- **Acceptance criteria:**
  - [ ] Có trang danh sách và chi tiết
  - [ ] Chỉ chủ sở hữu được sửa
- **Kiểm:** Sửa phòng bằng tài khoản khác bị `403`.

### Lưu trữ phòng (archive)

US: M2-05.4 #186 · Deadline: 27/12 · 3 h

- **Frontend:** Nút lưu trữ trên chi tiết phòng, hộp xác nhận, báo lỗi khi còn booking active.
- **Backend:** Chuyển bản ghi sang bảng archive giữ ID và tham chiếu; chặn khi còn booking active (hỏi Booking hoặc dùng snapshot); phát event gỡ phòng cho Search, PMS.
- **Dữ liệu, infra:** Bảng archive; event gỡ listing
- **Acceptance criteria:**
  - [ ] Chuyển sang bảng archive, giữ ID và tham chiếu
  - [ ] Bị chặn khi còn booking active
  - [ ] Báo Search và PMS gỡ phòng
- **Kiểm:** Archive phòng không có booking: biến khỏi danh sách; có booking pending: bị chặn.

### Upload nhiều ảnh mỗi phòng lên R2

US: M2-05.5 #187 · Deadline: 27/12 · 4 h

- **Frontend:** Upload nhiều ảnh, xem thumbnail, xóa ảnh trên trang chi tiết phòng.
- **Backend:** Luồng D19: nhận ảnh, chuyển WebP 1600 px + thumbnail 400 px, lưu R2 `pp-room-images`, lưu object key.
- **Dữ liệu, infra:** R2 bucket `pp-room-images` (đã có), key R2 trong env pool
- **Acceptance criteria:**
  - [ ] Ảnh ở `pp-room-images`, WebP 1600 px + thumbnail 400 px
  - [ ] Ảnh trả kèm chi tiết phòng
  - [ ] Luồng như D19
- **Kiểm:** Upload 3 ảnh trên app-pp, mở `img-pp.roomscanner.me/<key>` thấy ảnh.

### API danh sách thành phố cho CP

US: M2-05.8 #190 · Deadline: 27/12 · 2 h

- **Backend:** `GET /api/catalogue/cities` qua Gateway với partner key; trả thành phố có chi nhánh, đúng API contract.
- **Acceptance criteria:**
  - [ ] REST qua Gateway với partner key
  - [ ] Khớp API contract
- **Kiểm:** `curl` với partner key trả danh sách đúng schema contract.


## 3. Phụ thuộc

| Hướng | Epic | Cái gì |
|---|---|---|
| ⬅ Cần | M2-11 | API client |
| ⬅ Cần | M2-01 | Route bảo vệ, partner key |
| ⬅ Cần | M2-07 | Booking active để chặn archive |
| ➡ Cho | M2-06 | Event chi nhánh, listing, ảnh |
| ➡ Cho | M2-07 | Listing để đặt |
| ➡ Cho | M2-04 | Event cho replica |

## 4. Xong khi

- [ ] Tạo chi nhánh, phòng, ảnh trên app-pp; ảnh có trong bucket `pp-room-images`
- [ ] CP gọi city list bằng partner key
- [ ] Topic, biến môi trường, seed của Epic đã lên `main` (PIC tự mở PR `pps-deploy`)
- [ ] Đủ DoD ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|05 DoD]]

## 🔗 Liên kết kiến thức
- Design: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough|D20 Catalogue]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Data Model]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image Flow]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]] (acceptance criteria)
