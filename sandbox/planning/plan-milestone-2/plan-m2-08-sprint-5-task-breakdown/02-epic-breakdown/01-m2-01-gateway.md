---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, epic, gateway, pps]
aliases: [M2-01 Sprint 5, API Gateway Sprint 5]
epic: M2-01
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# 🚪 M2-01 API Gateway - Sprint 5

> [!abstract] TL;DR
> Mọi request REST đi qua Gateway: route qua Discovery, kiểm JWE và token thu hồi, partner key cho CP. **9.5 h.** PIC: **Luong Chi Bach** làm trọn frontend, backend, infra của Epic này.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/00-index|Epic Breakdown]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/02-m2-02-account|M2-02]]

Plan của Epic: [[sandbox/planning/plan-milestone-2/plan-m2-09-epic-m2-01-gateway/00-index|PLAN-M2-09]] · Epic: [#145](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/145)

## 1. Việc

| Việc | US | Deadline | Giờ |
|---|---|---|---|
| Route tới Account, Catalogue, Booking, Rating, PMS Integration qua Discovery | M2-01.1 #159 | 24/12 | 3 h |
| Kiểm JWE và token đã thu hồi | M2-01.2 #160 | 27/12 | 4 h |
| Partner key cho REST của CP | M2-01.3 #161 | 27/12 | 2 h |
| Infra: biến môi trường, partner key trong `pps-deploy` | - | theo task | 0.5 h |
| **Tổng** | | | **9.5 h** |

## 2. Mô tả chi tiết

> [!note] Đường dẫn API và tên topic dưới đây là gợi ý. Tên chính thức theo API contract và Kafka message catalog (D06); lệch thì sửa contract trước.

### Route tới Account, Catalogue, Booking, Rating, PMS Integration qua Discovery

US: M2-01.1 #159 · Deadline: 24/12 · 3 h

- **Backend:** Cấu hình route Spring Cloud Gateway theo path trong API contract cho 5 service có REST; URI dạng `lb://<service>` để lấy instance qua Eureka (Gateway hiện chưa có route nào).
- **Acceptance criteria:**
  - [ ] Route tới Account, Catalogue, Booking, Rating, PMS Integration như D08
  - [ ] Instance resolved qua Discovery
  - [ ] Không route tới service không có REST trong D08 (Search, Event Notification chỉ Kafka)
- **Kiểm:** Gọi một endpoint của từng service qua `https://api-pp.roomscanner.me` trả đúng; tắt 1 instance trên Máy 1 vẫn gọi được.

### Kiểm JWE và token đã thu hồi

US: M2-01.2 #160 · Deadline: 27/12 · 4 h

- **Backend:** Global filter: giải mã JWE bằng khóa Account (HO-M2-07 06), lấy user ID, role, gắn header nội bộ cho service sau; tra `revoked:<jti>` trên Redis thu hồi bằng user `pp-gateway` (chỉ đọc). Danh sách route công khai: đăng ký, đăng nhập, kích hoạt, `/privacy`.
- **Dữ liệu, infra:** Redis Token Revocation Store (Máy 6)
- **Acceptance criteria:**
  - [ ] JWE kiểm trên mọi route bảo vệ
  - [ ] Chỉ đọc `revoked:*` từ Token Revocation Store
  - [ ] Store không trả lời thì `503 AUTH_STATE_UNAVAILABLE`
- **Kiểm:** Gọi route bảo vệ không token `401`; token hợp lệ `200`; sau logout `401`; tắt Redis revocation ở local thì `503`.

### Partner key cho REST của CP

US: M2-01.3 #161 · Deadline: 27/12 · 2 h

- **Backend:** Filter cho route CP (city list, booking status): kiểm header partner key: băm key nhận được, so với `PARTNER_CP_KEY_HASHES` (đã có trên Máy 4, key gốc đã gửi CP).
- **Dữ liệu, infra:** `PARTNER_CP_KEY_HASHES` trong `ENV_M4`
- **Acceptance criteria:**
  - [ ] Thiếu hoặc sai key trả `401`
  - [ ] Key là secret, không nằm trong repo
- **Kiểm:** `curl` route CP không key `401`, sai key `401`, đúng key `200`.


## 3. Phụ thuộc

| Hướng | Epic | Cái gì |
|---|---|---|
| ⬅ Cần | M2-10 | Discovery có danh sách instance sống |
| ⬅ Cần | M2-02 | JWE và khóa `revoked:*` |
| ➡ Cho | M2-11 | Endpoint thật cho API client |
| ➡ Cho | M2-05, M2-07, M2-08 | Route bảo vệ, header danh tính provider |
| ➡ Cho | M2-02 | Kiểm thật S11-7 |

## 4. Xong khi

- [ ] `curl https://api-pp.roomscanner.me/...` tới đủ 5 service
- [ ] Token sai, hết hạn hoặc đã logout bị `401`
- [ ] Partner key sai bị `401`
- [ ] Topic, biến môi trường, seed của Epic đã lên `main` (PIC tự mở PR `pps-deploy`)
- [ ] Đủ DoD ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|05 DoD]]

## 🔗 Liên kết kiến thức
- Design: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Edge, Security]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/01-backend-container-walkthrough|D08 Backend Container]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]] (acceptance criteria)
