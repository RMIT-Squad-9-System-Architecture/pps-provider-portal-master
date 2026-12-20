---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, epic, discovery, pps]
aliases: [M2-10 Sprint 5, Discovery Service Sprint 5]
epic: M2-10
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# 🧭 M2-10 Discovery Service - Sprint 5

> [!abstract] TL;DR
> 2 Discovery instance có credential, service đăng ký và heartbeat, instance chết bị loại. **2 h.** PIC: **Tran Dinh Hai** làm trọn frontend, backend, infra của Epic này.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/00-index|Epic Breakdown]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/09-m2-09-event-notification|M2-09]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/11-m2-11-web-app|M2-11]]

Plan của Epic: [[sandbox/planning/plan-milestone-2/plan-m2-18-epic-m2-10-discovery/00-index|PLAN-M2-18]] · Epic: [#154](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/154)

## 1. Việc

| Việc | US | Deadline | Giờ |
|---|---|---|---|
| Discovery: 2 instance có credential, đăng ký, heartbeat, loại instance chết (gồm M2-10.1) | M2-10.2 #215 | 24/12 | 2 h |
| **Tổng** | | | **2 h** |

## 2. Mô tả chi tiết

> [!note] Đường dẫn API và tên topic dưới đây là gợi ý. Tên chính thức theo API contract và Kafka message catalog (D06); lệch thì sửa contract trước.

### Discovery: 2 instance có credential, đăng ký, heartbeat, loại instance chết (gồm M2-10.1)

US: M2-10.2 #215 · Deadline: 24/12 · 2 h

- **Backend:** Kiểm 2 Eureka trên Máy 4 có basic auth riêng mỗi service; mọi service khai báo cả 2 URL, heartbeat mặc định; bật eviction để loại instance chết. Phần lớn đã dựng ở PLAN-M2-07: việc chính là kiểm và sửa cấu hình còn thiếu.
- **Dữ liệu, infra:** Credential từng service trong env pool
- **Acceptance criteria:**
  - [ ] Mỗi service một credential, lưu là secret
  - [ ] Đủ service đăng ký và heartbeat
  - [ ] Instance chết bị loại sau khi lỡ heartbeat
  - [ ] Gateway dùng danh sách sống
- **Kiểm:** Dashboard Eureka (qua tunnel) thấy đủ service ở cả 2 instance; `docker stop` một service, sau vài chu kỳ heartbeat biến mất khỏi danh sách.


## 3. Phụ thuộc

| Hướng | Epic | Cái gì |
|---|---|---|
| Cần | - | Không chờ ai |
| ➡ Cho | M2-01 | Danh sách instance sống cho Gateway |

## 4. Xong khi

- [ ] Eureka trên Máy 4 thấy đủ service ở cả 2 instance; tắt một service thì bị loại
- [ ] Topic, biến môi trường, seed của Epic đã lên `main` (PIC tự mở PR `pps-deploy`)
- [ ] Đủ DoD ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|05 DoD]]

## 🔗 Liên kết kiến thức
- Design: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Edge, Security]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/01-backend-container-walkthrough|D08 Backend Container]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]] (acceptance criteria)
