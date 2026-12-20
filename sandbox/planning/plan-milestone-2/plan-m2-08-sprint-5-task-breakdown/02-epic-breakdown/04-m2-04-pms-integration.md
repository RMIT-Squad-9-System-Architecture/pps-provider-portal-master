---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, epic, pms-integration, pps]
aliases: [M2-04 Sprint 5, PMS Integration Service Sprint 5]
epic: M2-04
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# 🔌 M2-04 PMS Integration Service - Sprint 5

> [!abstract] TL;DR
> Giữ replica provider, branch, listing từ event để chuẩn bị chia phòng với Shared PMS (Sprint 6). **4.5 h.** PIC: **Tran Dinh Hai** làm trọn frontend, backend, infra của Epic này.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/00-index|Epic Breakdown]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/03-m2-03-i18n|M2-03]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/05-m2-05-catalogue|M2-05]]

Plan của Epic: [[sandbox/planning/plan-milestone-2/plan-m2-12-epic-m2-04-pms-integration/00-index|PLAN-M2-12]] · Epic: [#148](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/148)

## 1. Việc

| Việc | US | Deadline | Giờ |
|---|---|---|---|
| Giữ replica provider, branch, listing từ event | M2-04.2 #179 | 29/12 12:00 | 4 h |
| Infra: topic, biến môi trường của PMS Integration | - | theo task | 0.5 h |
| **Tổng** | | | **4.5 h** |

## 2. Mô tả chi tiết

> [!note] Đường dẫn API và tên topic dưới đây là gợi ý. Tên chính thức theo API contract và Kafka message catalog (D06); lệch thì sửa contract trước.

### Giữ replica provider, branch, listing từ event

US: M2-04.2 #179 · Deadline: 29/12 12:00 · 4 h

- **Backend:** Consumer `ProviderChanged`, event chi nhánh, listing; upsert replica theo ID, bỏ qua event cũ hơn (version); dựng lại được bằng cách đọc topic từ đầu.
- **Dữ liệu, infra:** Database `pms_integration`
- **Acceptance criteria:**
  - [ ] Nhận `ProviderChanged` và event catalogue
  - [ ] Replica dựng lại được từ event
- **Kiểm:** Tạo provider, chi nhánh, listing trên app-pp, xem bảng replica bằng pgAdmin.


## 3. Phụ thuộc

| Hướng | Epic | Cái gì |
|---|---|---|
| ⬅ Cần | M2-02 | `ProviderChanged` |
| ⬅ Cần | M2-05 | Event chi nhánh, listing |
| ➡ Cho | Sprint 6 | M2-04.3, M2-04.4 chia phòng, booking partner |

## 4. Xong khi

- [ ] Tạo provider, chi nhánh, listing trên app-pp → replica có trong database `pms_integration`
- [ ] Topic, biến môi trường, seed của Epic đã lên `main` (PIC tự mở PR `pps-deploy`)
- [ ] Đủ DoD ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|05 DoD]]

## 🔗 Liên kết kiến thức
- Design: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough|D11 PMS Integration]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/01-pms-shared-design-walkthrough|D18 Shared PMS]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]] (acceptance criteria)
