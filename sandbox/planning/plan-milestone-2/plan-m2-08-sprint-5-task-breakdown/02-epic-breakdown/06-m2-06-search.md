---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, epic, search, pps]
aliases: [M2-06 Sprint 5, Search Service Sprint 5]
epic: M2-06
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# 🔎 M2-06 Search Service - Sprint 5

> [!abstract] TL;DR
> Read model dựng từ snapshot Kafka; trả kết quả tìm kiếm, chi tiết provider, phòng còn trống cho CP. **13.5 h.** PIC: **Tran Nhat Minh** làm trọn frontend, backend, infra của Epic này.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/00-index|Epic Breakdown]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/05-m2-05-catalogue|M2-05]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/07-m2-07-booking|M2-07]]

Plan của Epic: [[sandbox/planning/plan-milestone-2/plan-m2-14-epic-m2-06-search/00-index|PLAN-M2-14]] · Epic: [#150](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/150)

## 1. Việc

| Việc | US | Deadline | Giờ |
|---|---|---|---|
| Read model từ snapshot Kafka (provider, listing, inventory, rating) | M2-06.7 #197 | 27/12 | 4 h |
| Tìm provider theo từ khóa, thành phố, loại qua Kafka | M2-06.1 #191 | 29/12 12:00 | 4 h |
| Trả tóm tắt và chi tiết provider | M2-06.2 #192 | 29/12 12:00 | 2 h |
| Trả listing còn trống của provider kèm ảnh | M2-06.3 #193 | 29/12 12:00 | 3 h |
| Infra: topic request, reply tìm kiếm | - | theo task | 0.5 h |
| **Tổng** | | | **13.5 h** |

## 2. Mô tả chi tiết

> [!note] Đường dẫn API và tên topic dưới đây là gợi ý. Tên chính thức theo API contract và Kafka message catalog (D06); lệch thì sửa contract trước.

### Read model từ snapshot Kafka (provider, listing, inventory, rating)

US: M2-06.7 #197 · Deadline: 27/12 · 4 h

- **Backend:** Consumer 4 loại snapshot (provider, listing, inventory, rating) → bảng read model PostgreSQL + index Elasticsearch; idempotent theo ID + version; lệnh dựng lại index từ PostgreSQL.
- **Dữ liệu, infra:** Database `search_*`, Elasticsearch Máy 6
- **Acceptance criteria:**
  - [ ] Index dựng lại được từ PostgreSQL
  - [ ] Consumer idempotent
- **Kiểm:** Gửi lại cùng event 2 lần không nhân bản; xóa index rồi dựng lại ra cùng kết quả.

### Tìm provider theo từ khóa, thành phố, loại qua Kafka

US: M2-06.1 #191 · Deadline: 29/12 12:00 · 4 h

- **Backend:** Consumer topic request tìm kiếm của CP: lọc tên chứa từ khóa, thành phố, loại provider; trả lên reply topic kèm correlation ID.
- **Dữ liệu, infra:** Topic request, reply tìm kiếm
- **Acceptance criteria:**
  - [ ] Lọc tên chứa từ khóa, thành phố, loại provider
  - [ ] Response gắn correlation ID
  - [ ] Chạy được dù CP là monolith hay microservices
- **Kiểm:** Gửi message mẫu theo catalog D06, đọc reply topic đúng correlation ID.

### Trả tóm tắt và chi tiết provider

US: M2-06.2 #192 · Deadline: 29/12 12:00 · 2 h

- **Backend:** Trả tóm tắt (danh sách) và chi tiết provider theo request; chỉ các trường trong contract.
- **Acceptance criteria:**
  - [ ] Chỉ trả trường trong API contract
  - [ ] Không lộ dữ liệu riêng của provider
- **Kiểm:** So response với schema contract, không có email, số điện thoại riêng.

### Trả listing còn trống của provider kèm ảnh

US: M2-06.3 #193 · Deadline: 29/12 12:00 · 3 h

- **Backend:** Trả listing còn trống của một provider, kèm URL ảnh R2 hoặc object key theo contract; tình trạng trống lấy từ inventory snapshot.
- **Acceptance criteria:**
  - [ ] Ảnh là URL R2 công khai hoặc object key theo contract
  - [ ] Tình trạng trống từ inventory snapshot
- **Kiểm:** Tạo phòng có ảnh, gửi request, response có ảnh và số phòng trống đúng.


## 3. Phụ thuộc

| Hướng | Epic | Cái gì |
|---|---|---|
| ⬅ Cần | M2-02 | `ProviderChanged` |
| ⬅ Cần | M2-05 | Event listing, ảnh |
| ⬅ Cần | M2-07 | Inventory snapshot |
| ⬅ Cần | M2-08 | Rating summary |
| ⬅ Cần | CP | Request tìm kiếm qua Kafka (dùng message mẫu) |
| ➡ Cho | M2-09 | Snapshot cho top 2 provider |
| ➡ Cho | CP | Kết quả tìm kiếm |

## 4. Xong khi

- [ ] Gửi message tìm kiếm mẫu → nhận response đúng correlation ID, có phòng còn trống và ảnh
- [ ] Topic, biến môi trường, seed của Epic đã lên `main` (PIC tự mở PR `pps-deploy`)
- [ ] Đủ DoD ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|05 DoD]]

## 🔗 Liên kết kiến thức
- Design: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Storage]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Data Model]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]] (acceptance criteria)
