---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, epic, web-app, pps]
aliases: [M2-11 Sprint 5, Web app foundation Sprint 5]
epic: M2-11
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# 🖥️ M2-11 Web app foundation - Sprint 5

> [!abstract] TL;DR
> App shell, route bảo vệ, API client và state layer; trang `/privacy` cho Google. **8 h.** PIC: **Tran Dinh Hai** làm trọn frontend, backend, infra của Epic này.

> [!success] Trạng thái 2026-12-19
> PIC: **Luong Chi Bach** (đổi từ đề xuất Hai). App shell, router, chặn route, HttpUtil, state đã có trên `main` từ trước; [pps-provider-client#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/5) thêm responsive (drawer trên điện thoại) và 9 test. Đã merge và deploy lên app-pp 2026-12-19 (image sha-d63c510); còn kiểm trên điện thoại rồi đóng US #216, #217. Còn lại cho Sprint 6: component dùng chung, rà soát Nielsen.


**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/00-index|Epic Breakdown]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/10-m2-10-discovery|M2-10]]

Plan của Epic: [[sandbox/planning/plan-milestone-2/plan-m2-19-epic-m2-11-web-app/00-index|PLAN-M2-19]] · Epic: [#155](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/155)

## 1. Việc

| Việc | US | Deadline | Giờ |
|---|---|---|---|
| App shell, routing, auth guard, responsive | M2-11.1 #216 | 24/12 | 4 h |
| API client và state layer (tầng D09, gắn token) | M2-11.2 #217 | 24/12 | 4 h |
| **Tổng** | | | **8 h** |

## 2. Mô tả chi tiết

> [!note] Đường dẫn API và tên topic dưới đây là gợi ý. Tên chính thức theo API contract và Kafka message catalog (D06); lệch thì sửa contract trước.

### App shell, routing, auth guard, responsive

US: M2-11.1 #216 · Deadline: 24/12 · 4 h

- **Frontend:** Layout (header, menu, nội dung) responsive; router với route công khai và route bảo vệ; thiếu token chuyển `/login`; dùng branding token.
- **Acceptance criteria:**
  - [ ] Responsive mobile, desktop
  - [ ] Thiếu token chuyển về trang đăng nhập
- **Kiểm:** Mở app-pp trên điện thoại và desktop; vào route bảo vệ khi chưa đăng nhập bị chuyển về login.

### API client và state layer (tầng D09, gắn token)

US: M2-11.2 #217 · Deadline: 24/12 · 4 h

- **Frontend:** Tầng UI / hook / service / state theo D09; một API client gắn token, xử lý `401` (về login), `503`, lỗi mạng; state đăng nhập dùng chung.
- **Acceptance criteria:**
  - [ ] Tầng UI / hook / service / state như D09
  - [ ] Một API client gắn token, xử lý lỗi chung
- **Kiểm:** Trang mẫu gọi health qua Gateway; token hết hạn tự về login.


## 3. Phụ thuộc

| Hướng | Epic | Cái gì |
|---|---|---|
| ⬅ Cần | M2-01 | Endpoint thật qua Gateway |
| ➡ Cho | M2-02, M2-03, M2-05, M2-07, M2-08 | Mọi trang FE |

## 4. Xong khi

- [ ] app-pp có layout, chưa đăng nhập thì về trang login
- [ ] Topic, biến môi trường, seed của Epic đã lên `main` (PIC tự mở PR `pps-deploy`)
- [ ] Đủ DoD ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|05 DoD]]

## 🔗 Liên kết kiến thức
- Design: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough|D09 Frontend]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough|D12 FE Business]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]] (acceptance criteria)
