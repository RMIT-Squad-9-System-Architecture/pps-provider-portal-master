---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, epic, event-notification, pps]
aliases: [M2-09 Sprint 5, Event Notification Service Sprint 5]
epic: M2-09
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# 📣 M2-09 Event Notification Service - Sprint 5

> [!abstract] TL;DR
> Nhận dữ liệu sự kiện, thành phố từ CP; trả 2 provider điểm cao nhất của một thành phố. **5.5 h.** PIC: **Tran Dinh Hai** làm trọn frontend, backend, infra của Epic này.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/00-index|Epic Breakdown]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/08-m2-08-rating|M2-08]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/10-m2-10-discovery|M2-10]]

Plan của Epic: [[sandbox/planning/plan-milestone-2/plan-m2-17-epic-m2-09-event-notification/00-index|PLAN-M2-17]] · Epic: [#153](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/153)

## 1. Việc

| Việc | US | Deadline | Giờ |
|---|---|---|---|
| Nhận dữ liệu sự kiện và thành phố từ CP | M2-09.1 #210 | 27/12 | 2 h |
| Trả 2 provider điểm cao nhất của một thành phố | M2-09.2 #211 | 29/12 12:00 | 3 h |
| Infra: topic dữ liệu sự kiện | - | theo task | 0.5 h |
| **Tổng** | | | **5.5 h** |

## 2. Mô tả chi tiết

> [!note] Đường dẫn API và tên topic dưới đây là gợi ý. Tên chính thức theo API contract và Kafka message catalog (D06); lệch thì sửa contract trước.

### Nhận dữ liệu sự kiện và thành phố từ CP

US: M2-09.1 #210 · Deadline: 27/12 · 2 h

- **Backend:** Consumer dữ liệu sự kiện, thành phố từ CP theo thỏa thuận; lưu để dùng cho top provider.
- **Dữ liệu, infra:** Database `event_notification`; topic dữ liệu CP
- **Acceptance criteria:**
  - [ ] Chỉ nhận dữ liệu sự kiện của CP
- **Kiểm:** Gửi message sự kiện mẫu, xem bản ghi bằng pgAdmin.

### Trả 2 provider điểm cao nhất của một thành phố

US: M2-09.2 #211 · Deadline: 29/12 12:00 · 3 h

- **Backend:** Trả 2 provider điểm cao nhất của một thành phố từ snapshot Search và Account; trường theo API contract.
- **Acceptance criteria:**
  - [ ] Dữ liệu từ snapshot Search và Account
  - [ ] Trường theo API contract
- **Kiểm:** Seed 3 provider cùng thành phố, response trả đúng 2 điểm cao nhất.


## 3. Phụ thuộc

| Hướng | Epic | Cái gì |
|---|---|---|
| ⬅ Cần | M2-02, M2-06 | Snapshot provider và read model |
| ⬅ Cần | CP | Dữ liệu sự kiện (dùng message mẫu) |
| ➡ Cho | CP | Top 2 provider theo thành phố |

## 4. Xong khi

- [ ] Message sự kiện mẫu được lưu; gọi top 2 trả đúng trường theo API contract
- [ ] Topic, biến môi trường, seed của Epic đã lên `main` (PIC tự mở PR `pps-deploy`)
- [ ] Đủ DoD ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|05 DoD]]

## 🔗 Liên kết kiến thức
- Design: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Data Model]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough|D14 Feature Flows]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]] (acceptance criteria)
