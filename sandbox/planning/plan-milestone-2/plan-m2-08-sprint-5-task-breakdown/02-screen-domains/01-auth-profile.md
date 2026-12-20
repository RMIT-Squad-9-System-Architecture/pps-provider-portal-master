---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, domain, account, gateway, pps]
aliases: [D01 Auth & Profile, Sprint 5 Auth Profile]
domain: D01
status: Draft
created: 2026-12-20
updated: 2026-12-20
---
# 🔐 D01 Auth & Profile

> [!abstract] TL;DR
> Màn đăng nhập, đăng ký, kích hoạt và Profile chạy bằng API thật. Phần ẩn: Discovery, Gateway, shard tài khoản, `ProviderChanged`.
> **16 task · 47 h · PIC `[CẦN ĐIỀN]`**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/02-dashboard-notifications|D02 Tổng quan]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-11-domain-auth-profile/00-index|PLAN-M2-11]] (người làm domain tự thêm note)

## 1. Luồng

```mermaid
flowchart LR
    UI["🖥️ Màn Auth, Profile"] --> GW["Gateway<br/>S5-07, S5-08"]
    GW --> ACC["Account Service<br/>S5-09 → S5-18"]
    GW -. "lb://" .-> DS["Discovery<br/>S5-06"]
    ACC --> RD["Redis<br/>routing, thu hồi"]
    ACC --> R2["R2 logo"]
    ACC --> K["Kafka<br/>ProviderChanged S5-19"]
    style UI fill:#1F618D,stroke:#154360,color:#ffffff
    style K fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style DS fill:#eaecee,stroke:#7f8c8d,color:#1a1a1a
```

## 2. Việc

| ID    | Việc                                                | US               | Loại  | Deadline    | Giờ      |
| ----- | --------------------------------------------------- | ---------------- | ----- | ----------- | -------- |
| S5-06 | Discovery 2 instance, heartbeat, loại instance chết | M2-10.1, M2-10.2 | Ẩn    | 24/12       | 2 h      |
| S5-07 | Gateway route tới 5 service có REST                 | M2-01.1          | Ẩn    | 24/12       | 3 h      |
| S5-08 | Gateway kiểm JWE, token thu hồi                     | M2-01.2          | Ẩn    | 24/12       | 4 h      |
| S5-09 | Đăng ký, shard, routing email/phone                 | M2-02.1, M2-02.8 | Màn   | 24/12       | 5 h      |
| S5-10 | Kích hoạt qua email, gửi lại link                   | M2-02.2          | Màn   | 27/12       | 3 h      |
| S5-11 | Đăng nhập email hoặc số điện thoại                  | M2-02.3          | Màn   | 24/12       | 4 h      |
| S5-12 | Khóa sau 5 lần sai trong 60 giây                    | M2-02.4          | Màn   | 27/12       | 2 h      |
| S5-13 | Đăng xuất, thu hồi token                            | M2-02.5          | Màn   | 27/12       | 2 h      |
| S5-14 | Refresh token                                       | M2-02.6          | Ẩn    | 27/12       | 3 h      |
| S5-15 | Đăng nhập Google                                    | M2-02.7          | Màn   | 27/12       | 4 h      |
| S5-16 | Xem, sửa profile, loại hình provider                | M2-02.9, M2-05.6 | Màn   | 27/12       | 3 h      |
| S5-17 | Chuyển shard khi đổi quốc gia                       | M2-02.11         | Ẩn    | 29/12 12:00 | 4 h      |
| S5-18 | Logo WebP 256 px lên R2                             | M2-02.10         | Màn   | 27/12       | 3 h      |
| S5-19 | `ProviderChanged` qua outbox                        | M2-02.12         | Ẩn    | 24/12       | 3 h      |
| S5-20 | Kiểm thật chuỗi đăng nhập trên `main`               | M2-02.5          | Kiểm  | 29/12 12:00 | 1 h      |
| S5-21 | Infra + seed 3 tài khoản mẫu                        | M2-13.1          | Infra | 27/12       | 1 h      |
|       | **Tổng**                                            |                  |       |             | **47 h** |

## 3. API màn đang gọi

| Method | Path | Task |
|---|---|---|
| `POST` | `/auth/register` | S5-09 |
| `POST` | `/auth/activation`, `/auth/activation/resend` | S5-10 |
| `POST` | `/auth/login` | S5-11, S5-12 |
| `POST` | `/auth/logout` | S5-13 |
| `POST` | `/auth/refresh` | S5-14 |
| `GET` | `/oauth2/authorization/google` | S5-15 |
| `GET`, `PUT` | `/providers/me` | S5-16, S5-17 |
| `PUT`, `DELETE` | `/providers/me/logo` | S5-18 |

Nguồn: `authService.ts`, `profileService.ts`. Lệch API contract thì sửa contract trước.

## 4. Chi tiết task

### S5-06 Discovery

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Kiểm 2 Eureka trên Máy 4: basic auth riêng mỗi service, khai báo cả 2 URL, bật eviction. Phần lớn đã có từ PLAN-M2-07 |
| 🔍 Kiểm | Dashboard Eureka thấy đủ service; `docker stop` một service thì nó biến khỏi danh sách |

### S5-07 Gateway route

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Route theo path contract tới Account, Catalogue, Booking, Rating, PMS Integration; URI `lb://<service>`. Không route Search, Event (chỉ Kafka) |
| 🔍 Kiểm | Gọi một endpoint mỗi service qua `api-pp.roomscanner.me`; tắt 1 instance vẫn gọi được |

### S5-08 Gateway kiểm JWE

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Global filter giải mã JWE, gắn header user ID, role; đọc `revoked:<jti>` bằng user `pp-gateway`. Route công khai: đăng ký, đăng nhập, kích hoạt, refresh, `/privacy` |
| ✅ AC | Redis thu hồi không trả lời thì `503 AUTH_STATE_UNAVAILABLE` |
| 🔍 Kiểm | Không token `401` · hợp lệ `200` · sau logout `401` |

### S5-09 Đăng ký và shard

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | `/register` nối API, lỗi server hiện đúng ô |
| ⚙️ Backend | Kiểm hợp lệ, BCrypt, chọn shard theo D05, trạng thái `PENDING_ACTIVATION`, ghi outbox; Redis map email/phone → shard (D14 WT-02) |
| ✅ AC | Email trùng `409` · luật kiểm ở cả client và server |
| 🔍 Kiểm | pgAdmin thấy bản ghi đúng shard |

### S5-10 Kích hoạt

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | `/activate?token=...` báo thành công hoặc hết hạn, nút gửi lại |
| ⚙️ Backend | Token có hạn, gửi qua Resend; chưa kích hoạt thì chặn đăng nhập mật khẩu |
| 🔍 Kiểm | Local xem Mailpit `:8025`; `main` gửi thật (giới hạn 100 mail/ngày) |

### S5-11 Đăng nhập

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Một ô email hoặc số điện thoại (`0905…` là +84, tiếng Thái mặc định +66) |
| ⚙️ Backend | Tìm shard qua routing, kiểm mật khẩu, cấp JWE. Account là nơi duy nhất cấp JWE |
| 🔍 Kiểm | Đăng nhập được bằng cả email và số điện thoại; payload token không đọc được |

### S5-12 Khóa sau 5 lần sai

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Bộ đếm Redis chung cho email và điện thoại, cửa sổ 60 giây; trả thời gian khóa |
| 🔍 Kiểm | Sai 5 lần trộn email và điện thoại thì màn báo khóa |

### S5-13 Đăng xuất

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Ghi `revoked:<jti>`, TTL bằng thời gian còn lại của token |
| 🔍 Kiểm | Token cũ sau đăng xuất bị `401` |

### S5-14 Refresh token

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Access token ngắn, refresh token dài (cookie `HttpOnly`); dùng lại refresh token thì thu hồi cả phiên |
| 🔍 Kiểm | Hạ hạn access token ở local, thao tác tiếp không phải đăng nhập lại |

### S5-15 Google

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | OAuth2 Google; lần đầu tạo tài khoản rồi hỏi trường còn thiếu; tài khoản Google không có đăng nhập mật khẩu; cấp JWE của app |
| 🧰 Infra | Thêm redirect URI `api-pp.roomscanner.me` vào Google Console; client secret vào env pool |
| 🔍 Kiểm | Bấm "Tiếp tục với Google" vào thẳng Tổng quan |

### S5-16 Profile

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Sửa điện thoại, quốc gia, địa chỉ, loại hình (Resort, Hotel, Motel/Hostel, Home Stay) |
| ⚙️ Backend | `GET`, `PUT` theo user ID từ Gateway, dùng lại luật kiểm của đăng ký, ghi outbox |
| 🔍 Kiểm | Tải lại trang vẫn giữ giá trị mới |

### S5-17 Chuyển shard

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Đổi quốc gia cư trú thì chuyển cả bản ghi sang shard mới, cập nhật routing (D14 WT-03) |
| 🔍 Kiểm | Đổi VN → TH, đăng nhập lại bằng email và điện thoại vẫn được |

### S5-18 Logo

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Luồng D19: WebP 256×256, bucket `pp-provider-logos`, chỉ lưu object key |
| 🔍 Kiểm | Mở URL R2 thấy logo; `ProviderChanged` có `logoObjectKey` |

### S5-19 `ProviderChanged`

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Outbox + publisher theo catalog D06, key là provider ID. Search, PMS, Event dùng event này |
| 🔍 Kiểm | Đăng ký, sửa profile thì consumer thử thấy event đúng schema |

### S5-20, S5-21 Kiểm thật và seed

| Task | Nội dung |
|---|---|
| S5-20 | Chạy đăng ký → kích hoạt → đăng nhập → route bảo vệ → đăng xuất → gọi lại trên `main`; ghi S11-7 ✅ vào tracker PLAN-M2-07 |
| S5-21 | Topic `ProviderChanged`, biến môi trường Account, Gateway qua PR `pps-deploy`; seed `owner.vn`, `owner.th`, `owner.global` |

## 5. Phụ thuộc

| Hướng | Domain | Cái gì |
|---|---|---|
| ➡ Cho | Mọi domain | Route bảo vệ, header danh tính |
| ➡ Cho | D07, Backlog không màn | `ProviderChanged` |

## 6. Xong khi

- [ ] Đăng ký, kích hoạt, đăng nhập (mật khẩu, Google), khóa, đăng xuất chạy trên app-pp
- [ ] Profile, logo lưu thật; đổi quốc gia vẫn đăng nhập được
- [ ] Topic, biến môi trường, seed đã lên `main`
- [ ] Đủ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/06-definition-of-done|DoD]]; màn 2, 3 ở [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10]] tick cột API

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Edge, Security]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Storage]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough|D14 Feature Flows]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image Flow]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]] (AC gốc)
