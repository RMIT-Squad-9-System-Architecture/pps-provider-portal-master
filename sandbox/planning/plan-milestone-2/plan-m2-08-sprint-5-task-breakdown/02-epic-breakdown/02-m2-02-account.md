---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, epic, account, pps]
aliases: [M2-02 Sprint 5, Account Service Sprint 5]
epic: M2-02
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# 👤 M2-02 Account Service - Sprint 5

> [!abstract] TL;DR
> Provider đăng ký, kích hoạt qua email, đăng nhập lấy JWE, đăng xuất, sửa profile; phát `ProviderChanged`. **24 h.** PIC: **Luong Chi Bach** làm trọn frontend, backend, infra của Epic này.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/00-index|Epic Breakdown]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/01-m2-01-gateway|M2-01]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/03-m2-03-i18n|M2-03]]

Plan của Epic: [[sandbox/planning/plan-milestone-2/plan-m2-10-epic-m2-02-account/00-index|PLAN-M2-10]] · Epic: [#146](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/146)

## 1. Việc

| Việc | US | Deadline | Giờ |
|---|---|---|---|
| Đăng ký email, mật khẩu (trang + API) | M2-02.1 #164 | 24/12 | 5 h |
| Kích hoạt tài khoản qua email (Resend) | M2-02.2 #165 | 27/12 | 3 h |
| Đăng nhập email hoặc số điện thoại, cấp JWE | M2-02.3 #166 | 24/12 | 4 h |
| Đăng xuất, ghi token vào Redis thu hồi | M2-02.5 #168 | 27/12 | 2 h |
| Xem, sửa profile | M2-02.9 #172 | 27/12 | 3 h |
| Phát `ProviderChanged` qua outbox | M2-02.12 #175 | 24/12 | 3 h |
| Kiểm thật đăng nhập, đăng xuất trên `main` | M2-02.5 #168 | 29/12 12:00 | 1 h |
| Trang `/privacy` và homepage cho Google OAuth (TD-08) | Epic M2-11 #155 | 27/12 | 2 h |
| Infra + seed: topic `ProviderChanged`, biến môi trường, seed tài khoản mẫu | - | theo task | 1 h |
| **Tổng** | | | **24 h** |

## 2. Mô tả chi tiết

> [!note] Đường dẫn API và tên topic dưới đây là gợi ý. Tên chính thức theo API contract và Kafka message catalog (D06); lệch thì sửa contract trước.

### Đăng ký email, mật khẩu (trang + API)

US: M2-02.1 #164 · Deadline: 24/12 · 5 h

- **Frontend:** Trang `/register`: email, mật khẩu, số điện thoại có mã quốc gia, quốc gia cư trú (select), tên doanh nghiệp; kiểm hợp lệ phía client; thông báo lỗi từ server.
- **Backend:** `POST /api/account/register`: kiểm hợp lệ, băm mật khẩu (BCrypt), chọn shard theo D05, lưu trạng thái `PENDING_ACTIVATION`, ghi outbox.
- **Dữ liệu, infra:** Bảng provider theo shard (`account_vn`, `account_th`, `account_global`), Flyway migration
- **Acceptance criteria:**
  - [ ] Mọi trường bắt buộc; quốc gia cư trú là select
  - [ ] Email trùng bị từ chối (`409`)
  - [ ] Luật mật khẩu, email, số điện thoại kiểm cả client và server
- **Kiểm:** Đăng ký trên app-pp, xem bản ghi bằng pgAdmin đúng shard; đăng ký lại cùng email bị từ chối.

### Kích hoạt tài khoản qua email (Resend)

US: M2-02.2 #165 · Deadline: 27/12 · 3 h

- **Frontend:** Trang `/activate?token=...` báo thành công hoặc hết hạn, nút gửi lại.
- **Backend:** Sinh token kích hoạt có hạn, gửi mail qua SMTP Resend (đã cấu hình), endpoint kích hoạt đổi trạng thái `ACTIVE`; chặn đăng nhập mật khẩu khi chưa kích hoạt.
- **Dữ liệu, infra:** Bảng token kích hoạt
- **Acceptance criteria:**
  - [ ] Link kích hoạt có hạn, gửi qua SMTP
  - [ ] Chưa kích hoạt thì đăng nhập mật khẩu bị từ chối
- **Kiểm:** Local: mail hiện ở Mailpit `:8025`. `main`: mail thật tới hộp thư (Resend giới hạn 100 mail/ngày, đừng test lặp).

### Đăng nhập email hoặc số điện thoại, cấp JWE

US: M2-02.3 #166 · Deadline: 24/12 · 4 h

- **Frontend:** Trang `/login`: email hoặc số điện thoại (có mã quốc gia) + mật khẩu; lưu token theo D09; chuyển về trang chủ.
- **Backend:** `POST /api/account/login`: tìm tài khoản qua routing email/phone → shard, kiểm mật khẩu, cấp JWE (user ID, role mã hóa) bằng khóa ở HO-M2-07 06.
- **Dữ liệu, infra:** Redis account routing (Máy 6)
- **Acceptance criteria:**
  - [ ] Đăng nhập số điện thoại dùng mã quốc gia
  - [ ] Account Service là nơi duy nhất cấp JWE
  - [ ] User ID, role mã hóa trong token
- **Kiểm:** Đăng nhập trên app-pp bằng cả email và số điện thoại; payload token bị mã hóa, không đọc được.

### Đăng xuất, ghi token vào Redis thu hồi

US: M2-02.5 #168 · Deadline: 27/12 · 2 h

- **Frontend:** Nút đăng xuất trên app shell: gọi API, xóa token phía client, về `/login`.
- **Backend:** `POST /api/account/logout`: ghi `revoked:<jti>` với TTL bằng thời gian còn lại của token, dùng user `pp-account` trên Redis thu hồi.
- **Dữ liệu, infra:** Redis Token Revocation Store
- **Acceptance criteria:**
  - [ ] Logout ghi token vào Redis thu hồi riêng
  - [ ] Token đã thu hồi hoặc hết hạn bị từ chối
- **Kiểm:** Đăng xuất, dùng lại token cũ gọi route bảo vệ bị `401`.

### Xem, sửa profile

US: M2-02.9 #172 · Deadline: 27/12 · 3 h

- **Frontend:** Trang `/profile`: xem và sửa liên hệ, quốc gia cư trú; dùng lại validation của đăng ký.
- **Backend:** `GET`, `PUT /api/account/profile` theo user ID từ header Gateway; ghi outbox để phát `ProviderChanged`.
- **Dữ liệu, infra:** Bảng provider
- **Acceptance criteria:**
  - [ ] Kiểm hợp lệ giống đăng ký
  - [ ] Giá trị đã lưu hiện lại ở lần đọc sau, đúng shard
- **Kiểm:** Sửa profile trên app-pp, tải lại trang thấy giá trị mới.

### Phát `ProviderChanged` qua outbox

US: M2-02.12 #175 · Deadline: 24/12 · 3 h

- **Backend:** Outbox table + publisher định kỳ gửi `ProviderChanged` theo schema trong Kafka message catalog (có `logoObjectKey`); key message là provider ID.
- **Dữ liệu, infra:** Topic `ProviderChanged` (PIC tự thêm vào `pps-deploy`)
- **Acceptance criteria:**
  - [ ] Schema theo Kafka message catalog, có `logoObjectKey`
  - [ ] Phát qua outbox
- **Kiểm:** Đăng ký, sửa profile → đọc topic bằng consumer thử thấy event đúng schema.

### Kiểm thật đăng nhập, đăng xuất trên `main`

US: M2-02.5 #168 · Deadline: 29/12 12:00 · 1 h

- **Backend:** Không code mới: chạy chuỗi đăng ký, kích hoạt, đăng nhập, gọi route bảo vệ, đăng xuất, gọi lại trên `main`.
- **Acceptance criteria:**
  - [ ] Cả chuỗi chạy trên `main`
  - [ ] Kết quả ghi vào PLAN-M2-07 tracker (S11-7 ✅)
- **Kiểm:** Theo đúng các bước trên app-pp, chụp kết quả gắn vào issue.

### Trang `/privacy` và homepage cho Google OAuth (TD-08)

US: Epic M2-11 #155 · Deadline: 27/12 · 2 h

- **Frontend:** Trang tĩnh `/privacy` (dữ liệu Google dùng: email, tên; mục đích; liên hệ) và homepage giới thiệu sản phẩm ở `/`.
- **Acceptance criteria:**
  - [ ] `https://app-pp.roomscanner.me/privacy` và homepage trả 200
  - [ ] Nội dung nói rõ dữ liệu Google dùng gì
- **Kiểm:** Mở 2 trang trên app-pp; đóng TD-08 trong PLAN-M2-07.


## 3. Phụ thuộc

| Hướng | Epic | Cái gì |
|---|---|---|
| ⬅ Cần | M2-11 | Shell và API client cho trang đăng ký, đăng nhập |
| ⬅ Cần | M2-01 | Gateway kiểm token để kiểm thật đăng nhập, đăng xuất |
| ➡ Cho | M2-01 | JWE, `revoked:*` |
| ➡ Cho | M2-06, M2-09 | Snapshot provider |
| ➡ Cho | M2-04 | `ProviderChanged` cho replica |

## 4. Xong khi

- [ ] Đăng ký → mail kích hoạt (Resend) → đăng nhập → đăng xuất chạy trên app-pp
- [ ] `/privacy` trả 200
- [ ] Event `ProviderChanged` thấy trên topic
- [ ] Topic, biến môi trường, seed của Epic đã lên `main` (PIC tự mở PR `pps-deploy`)
- [ ] Đủ DoD ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|05 DoD]]

## 🔗 Liên kết kiến thức
- Design: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Data Model]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Storage]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Edge, Security]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]] (acceptance criteria)
