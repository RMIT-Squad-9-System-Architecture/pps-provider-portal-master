---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, epic, booking, pps]
aliases: [M2-07 Sprint 5, Booking Service Sprint 5]
epic: M2-07
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# 📅 M2-07 Booking Service - Sprint 5

> [!abstract] TL;DR
> Booking tạo từ CP qua Kafka, giữ phòng, lễ tân duyệt, từ chối, hủy. **14 h.** PIC: **Tran Dinh Hai** làm trọn frontend, backend, infra của Epic này.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/00-index|Epic Breakdown]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/06-m2-06-search|M2-06]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/08-m2-08-rating|M2-08]]

Plan của Epic: [[sandbox/planning/plan-milestone-2/plan-m2-15-epic-m2-07-booking/00-index|PLAN-M2-15]] · Epic: [#151](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/151)

## 1. Việc

| Việc | US | Deadline | Giờ |
|---|---|---|---|
| Tạo booking từ CP qua Kafka (quote, eligibility, create) | M2-07.1 #198 | 27/12 | 5 h |
| Giữ phòng tới khi lễ tân quyết định, gửi inventory snapshot | M2-07.2 #199 | 27/12 | 3 h |
| Duyệt, từ chối, hủy, lưu trữ booking (trang lễ tân + API) | M2-07.3 #200 | 29/12 12:00 | 5 h |
| Infra + seed: topic booking; seed booking mẫu | - | theo task | 1 h |
| **Tổng** | | | **14 h** |

## 2. Mô tả chi tiết

> [!note] Đường dẫn API và tên topic dưới đây là gợi ý. Tên chính thức theo API contract và Kafka message catalog (D06); lệch thì sửa contract trước.

### Tạo booking từ CP qua Kafka (quote, eligibility, create)

US: M2-07.1 #198 · Deadline: 27/12 · 5 h

- **Backend:** Consumer request quote, eligibility, create từ CP; lưu reservation với khách và thành viên; trả reply topic kèm correlation ID.
- **Dữ liệu, infra:** Database `booking_*`; topic booking request, reply
- **Acceptance criteria:**
  - [ ] Khách và thành viên lưu cùng reservation
  - [ ] Response lên reply topic kèm correlation ID
- **Kiểm:** Gửi message create mẫu, xem bản ghi bằng pgAdmin và reply trên topic.

### Giữ phòng tới khi lễ tân quyết định, gửi inventory snapshot

US: M2-07.2 #199 · Deadline: 27/12 · 3 h

- **Backend:** Giữ phòng không hết hạn tới khi lễ tân quyết định; kiểm số phòng ≤ người lớn + trẻ em; phát inventory snapshot cho Search, Catalogue.
- **Dữ liệu, infra:** Topic inventory snapshot
- **Acceptance criteria:**
  - [ ] Số phòng yêu cầu ≤ người lớn + trẻ em
  - [ ] Inventory snapshot gửi Search và Catalogue
- **Kiểm:** Tạo booking 2 phòng, số trống giảm 2 ở Search.

### Duyệt, từ chối, hủy, lưu trữ booking (trang lễ tân + API)

US: M2-07.3 #200 · Deadline: 29/12 12:00 · 5 h

- **Frontend:** Trang lễ tân: danh sách pending mới nhất lên đầu, nút duyệt, từ chối, hủy, lưu trữ.
- **Backend:** API đổi trạng thái theo D10, chỉ role lễ tân được duyệt; báo CP mỗi quyết định qua topic.
- **Dữ liệu, infra:** Topic outcome cho CP
- **Acceptance criteria:**
  - [ ] Pending mới nhất lên đầu
  - [ ] Chỉ lễ tân được duyệt
  - [ ] CP được báo mỗi quyết định
- **Kiểm:** Duyệt booking trên app-pp, thấy event outcome trên topic CP.


## 3. Phụ thuộc

| Hướng | Epic | Cái gì |
|---|---|---|
| ⬅ Cần | M2-05 | Listing có thật |
| ⬅ Cần | M2-11 | API client |
| ⬅ Cần | M2-01 | Route bảo vệ |
| ⬅ Cần | CP | Request booking qua Kafka (dùng message mẫu) |
| ➡ Cho | M2-06 | Inventory snapshot |
| ➡ Cho | M2-05 | Booking active (chặn archive) |

## 4. Xong khi

- [ ] Message tạo booking mẫu → booking pending → lễ tân duyệt trên app-pp → CP nhận quyết định trên reply topic
- [ ] Topic, biến môi trường, seed của Epic đã lên `main` (PIC tự mở PR `pps-deploy`)
- [ ] Đủ DoD ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|05 DoD]]

## 🔗 Liên kết kiến thức
- Design: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Data Model]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough|D14 Feature Flows]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough|D12 FE Business]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]] (acceptance criteria)
