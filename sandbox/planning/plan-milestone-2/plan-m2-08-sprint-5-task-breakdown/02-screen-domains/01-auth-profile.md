---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, domain, account, gateway, security, pps]
aliases: [I01 Auth & Profile, Sprint 5 Auth Profile]
domain: I01
status: Draft
created: 2026-12-20
updated: 2026-12-22
---
# 🔐 I01 Auth & Profile

> [!abstract] TL;DR
> Màn đăng nhập, đăng ký, kích hoạt, Profile chạy bằng API thật. Phần ẩn: Discovery, Gateway, bảo mật hai lớp (Gateway và từng service), rate limit, partner key cho CP, Kafka ACL, `ProviderChanged`.
> **20 task · 58.5 h · PIC Tran Nhat Minh · Deadline 23/12 23:59 · Reviewer Luong Chi Bach** · PR sớm trước 22/12 23:59

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/02-dashboard-notifications|I02 Tổng quan]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/00-index|PLAN-M2-11]] (người làm domain tự thêm note)

## 1. Luồng

```mermaid
flowchart LR
    UI["🖥️ Màn Auth, Profile"] --> GW["Gateway<br/>route, CORS, JWE,<br/>rate limit"]
    CP["CP"] -- "partner key" --> GW
    GW -- "header + secret Gateway" --> SF["Security filter<br/>từng service"]
    SF --> ACC["Account Service"]
    GW -. "lb://" .-> DS["Discovery x2"]
    ACC --> RD["Redis: routing,<br/>thu hồi, đếm sai"]
    ACC --> K["Kafka ProviderChanged<br/>principal riêng"]
    style UI fill:#1F618D,stroke:#154360,color:#ffffff
    style SF fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style CP fill:#eaecee,stroke:#7f8c8d,color:#1a1a1a
```

## 2. Việc

Mức: 🔴 bắt buộc trước deadline domain (23/12 23:59) · 🟡 được trễ sang Sprint 6.

| ID | Việc | US | Loại | Mức | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-06 | Discovery 2 instance, heartbeat, loại instance chết | M2-10.1, M2-10.2 | Ẩn | 🔴 | 23/12 23:59 | 2 h |
| S5-07 | Gateway route `/api/v1/*`, CORS cho `app-pp` | M2-01.1 | Ẩn | 🔴 | 23/12 23:59 | 3.5 h |
| S5-08 | Gateway kiểm JWE, token thu hồi | M2-01.2 | Ẩn | 🔴 | 23/12 23:59 | 4 h |
| S5-09 | Security filter dùng chung cho 7 service, secret Gateway → service | M2-01.2 | Ẩn | 🔴 | 23/12 23:59 | 4 h |
| S5-10 | Rate limit theo IP, partner key, provider | M2-01.4 | Ẩn | 🔴 | 23/12 23:59 | 3 h |
| S5-11 | Partner key cho route `/api/v1/partner` của CP | M2-01.3 | Ẩn | 🔴 | 23/12 23:59 | 2 h |
| S5-12 | Đăng ký, shard, routing email/phone | M2-02.1, M2-02.8 | Màn | 🔴 | 23/12 23:59 | 5 h |
| S5-13 | Kích hoạt qua email, gửi lại link | M2-02.2 | Màn | 🔴 | 23/12 23:59 | 3 h |
| S5-14 | Đăng nhập email hoặc số điện thoại | M2-02.3 | Màn | 🔴 | 23/12 23:59 | 4 h |
| S5-15 | Khóa sau 5 lần sai trong 60 giây | M2-02.4 | Màn | 🔴 | 23/12 23:59 | 2 h |
| S5-16 | Đăng xuất, thu hồi cả phiên | M2-02.5 | Màn | 🔴 | 23/12 23:59 | 2 h |
| S5-17 | Refresh token trong cookie an toàn | M2-02.6 | Ẩn | 🔴 | 23/12 23:59 | 3 h |
| S5-18 | Đăng nhập Google | M2-02.7 | Màn | 🟡 | 23/12 23:59 | 4 h |
| S5-19 | Xem, sửa profile, loại hình provider | M2-02.9, M2-05.6 | Màn | 🔴 | 23/12 23:59 | 3 h |
| S5-20 | Chuyển shard khi đổi quốc gia | M2-02.11 | Ẩn | 🟡 | 23/12 23:59 | 4 h |
| S5-21 | Logo WebP 256 px lên R2, kiểm file | M2-02.10 | Màn | 🔴 | 23/12 23:59 | 3 h |
| S5-22 | `ProviderChanged` qua outbox | M2-02.12 | Ẩn | 🔴 | 23/12 23:59 | 3 h |
| S5-23 | Kafka: một principal mỗi service, ACL theo topic | M2-12.1 | Infra | 🟡 | 23/12 23:59 | 2 h |
| S5-24 | Kiểm thật chuỗi đăng nhập và checklist bảo mật trên `main` | M2-02.5 | Kiểm | 🔴 | 23/12 23:59 | 1 h |
| S5-25 | Infra + seed 3 tài khoản mẫu | M2-13.1 | Infra | 🔴 | 23/12 23:59 | 1 h |
| | **Tổng** | | | | | **58.5 h** |

Sau Sprint 5: M2-01.5 circuit breaker mỗi instance, retry một lần (PP-LOGIN-U06, BE-U07), Sprint 6.

## 3. API màn đang gọi

Client ghép `VITE_API_BASE_URL` + `/api/v1` (`urlConfig.ts`), nên mọi path dưới đây có tiền tố `/api/v1`. Route của CP là `/api/v1/partner` (contract `00-conventions`).

| Method | Path | Task |
|---|---|---|
| `POST` | `/api/v1/auth/register` | S5-12 |
| `POST` | `/api/v1/auth/activation`, `/api/v1/auth/activation/resend` | S5-13 |
| `POST` | `/api/v1/auth/login` | S5-14, S5-15 |
| `POST` | `/api/v1/auth/logout` | S5-16 |
| `POST` | `/api/v1/auth/refresh` | S5-17 |
| `POST` | `/api/v1/auth/sso/google` (gửi `code`, `codeVerifier`, `nonce`), `/api/v1/auth/sso/google/register` (form bổ sung) | S5-18 |
| `GET`, `PUT` | `/api/v1/providers/me` | S5-19, S5-20 |
| `PUT`, `DELETE` | `/api/v1/providers/me/logo` | S5-21 |

## 4. Chi tiết task

### S5-06 Discovery

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Kiểm 2 Eureka trên Máy 4: basic auth riêng mỗi service, khai báo cả 2 URL, bật eviction. Phần lớn đã có từ PLAN-M2-07 |
| 🔍 Kiểm | Dashboard Eureka thấy đủ service; `docker stop` một service thì nó biến khỏi danh sách |

### S5-07 Gateway route và CORS

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Route `/api/v1/auth/**`, `/api/v1/providers/**` → Account; `/branches`, `/listings`, `/cities`, `/discounts` → Catalogue; `/bookings` → Booking; `/ratings` → Rating; `/pms` → PMS Integration; `/api/v1/partner/**` → theo contract. URI `lb://<service>`. Không route Search, Event |
| 🔒 CORS | Chỉ origin `https://app-pp.roomscanner.me` (và `localhost:5173` ở local), `allowCredentials: true`, không dùng `*` |
| 🔍 Kiểm | Gọi một endpoint mỗi service qua `api-pp`; preflight từ origin lạ bị từ chối |

### S5-08 Gateway kiểm JWE

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Global filter giải mã JWE, kiểm chữ ký trong (E3), gắn header user ID, role; đọc `revoked:<jti>`, `revoked:sid:<sid>` bằng user `pp-gateway`. Route công khai: đăng ký, đăng nhập, kích hoạt, refresh, `/privacy`, `/api/v1/partner/**` (dùng partner key) |
| ✅ AC | Redis thu hồi không trả lời thì `503 AUTH_STATE_UNAVAILABLE`; token hết hạn bị từ chối bằng `exp` |
| 🔍 Kiểm | Không token `401` · hợp lệ `200` · sau logout `401 TOKEN_REVOKED` |

### S5-09 Security filter từng service

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Một module dùng chung (thư viện hoặc package copy giống nhau) cho 7 service: chỉ nhận request có header `GATEWAY_SERVICE_SECRET_<SERVICE>` đúng (E12); tự kiểm lại chữ ký token; đưa `providerId`, role vào security context để tầng service kiểm sở hữu |
| 📌 Ghi chú | Làm sớm (24/12): mọi domain cần filter này trước khi viết API của mình. Tới khi xong, service dùng profile `local` với token test |
| 🔍 Kiểm | Gọi thẳng `http://<service>:<port>` (bỏ qua Gateway) với header user giả → `401` |

### S5-10 Rate limit

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Bộ đếm trong bộ nhớ Gateway (D07 §5): mỗi IP trên `/api/v1/auth/**` (20 request / 60 s), mỗi `providerId` (30 request/s), mỗi partner key theo contract (50 và 10 request/s) |
| ✅ AC | Vượt ngưỡng `429 RATE_LIMITED` kèm `Retry-After` |
| 🔍 Kiểm | Script gửi 25 lần login trong 60 s, lần 21 bị `429` |

### S5-11 Partner key

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Filter cho `/api/v1/partner/**` (city list, booking status): băm key nhận được, so với `PARTNER_CP_KEY_HASHES` (đã có trên Máy 4) |
| 🔍 Kiểm | Không key `401` · sai key `401` · đúng key `200` |

### S5-12 Đăng ký và shard

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | `/register` nối API, lỗi server hiện đúng ô |
| ⚙️ Backend | Kiểm hợp lệ, BCrypt, chọn shard theo D05, trạng thái `PENDING_ACTIVATION`, ghi outbox; Redis map email/phone → shard (D14 WT-02) |
| ✅ AC | Email trùng `409` · luật kiểm ở cả client và server |
| 🔍 Kiểm | pgAdmin thấy bản ghi đúng shard |

### S5-13 Kích hoạt

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | `/activate?token=...` báo thành công hoặc hết hạn, nút gửi lại |
| ⚙️ Backend | Token ngẫu nhiên có hạn, chỉ lưu hash; gửi qua Resend; chưa kích hoạt thì chặn đăng nhập mật khẩu |
| 🔍 Kiểm | Local xem Mailpit `:8025`; `main` gửi thật (100 mail/ngày) |

### S5-14 Đăng nhập

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Một ô email hoặc số điện thoại (`0905…` là +84, tiếng Thái mặc định +66) |
| ⚙️ Backend | Tìm shard qua routing, kiểm mật khẩu, cấp JWE 15 phút. Sai email hay sai mật khẩu đều trả cùng một lỗi (không lộ email có tồn tại) |
| 🔍 Kiểm | Đăng nhập bằng cả email và số điện thoại; payload token không đọc được |

### S5-15 Khóa sau 5 lần sai

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Bộ đếm Redis chung cho email và điện thoại, 60 giây, khóa 15 phút (D04 R11); Redis lỗi thì đếm ở DB. Khóa không đá phiên đang mở (E13) |
| 🔍 Kiểm | Sai 5 lần trộn email và điện thoại thì màn báo khóa |

### S5-16 Đăng xuất

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Thu hồi cả phiên: ghi `revoked:sid:<sid>` và `revoked:<jti>`, TTL bằng thời gian còn lại; xóa cookie refresh |
| 🔍 Kiểm | Token cũ sau đăng xuất bị `401`; refresh bằng cookie cũ bị từ chối |

### S5-17 Refresh token

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Refresh token ngẫu nhiên 7 ngày, chỉ lưu hash SHA-256, xoay vòng theo `family_id`; bị thay trong 10 s → `409 REFRESH_IN_PROGRESS`; dùng lại sau 10 s → thu hồi cả family (D07 §6.4) |
| 🔒 Cookie | `HttpOnly`, `Secure`, `SameSite=Strict`, `Path=/api/v1/auth`; access token chỉ giữ trong bộ nhớ JS, không `localStorage` |
| 🔍 Kiểm | Hạ hạn access token ở local, thao tác tiếp không phải đăng nhập lại; dùng lại refresh token cũ thì mất phiên |

### S5-18 Google

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | OAuth2 Google có `state`; lần đầu tạo tài khoản rồi hỏi trường còn thiếu; tài khoản Google không có đăng nhập mật khẩu; cấp JWE của app |
| 🧰 Infra | Redirect URI `https://app-pp.roomscanner.me/auth/google/callback`, `http://localhost:3000/auth/google/callback`, `http://localhost:5173/auth/google/callback` (trang web nhận kết quả, D09 §7.3): ✅ đã đăng ký trong Google Console ngày 2026-12-22; client secret vào env pool |
| 🔍 Kiểm | Bấm "Tiếp tục với Google" vào thẳng Tổng quan |

### S5-19 Profile

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Sửa điện thoại, quốc gia, địa chỉ, loại hình (Resort, Hotel, Motel/Hostel, Home Stay) |
| ⚙️ Backend | `GET`, `PUT` theo `providerId` trong security context (không nhận ID từ body), dùng lại luật kiểm của đăng ký, ghi outbox |
| 🔍 Kiểm | Tải lại trang vẫn giữ giá trị mới |

### S5-20 Chuyển shard

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Đổi quốc gia cư trú thì chuyển cả bản ghi sang shard mới, cập nhật routing (D14 WT-03) |
| 🔍 Kiểm | Đổi VN → TH, đăng nhập lại bằng email và điện thoại vẫn được |

### S5-21 Logo

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Luồng D19: WebP 256×256, bucket `pp-provider-logos`, chỉ lưu object key |
| 🔒 Kiểm file | Tối đa 5 MB; kiểm loại thật bằng magic bytes (JPEG, PNG, WebP), không tin đuôi file; giải mã lại ảnh nên bỏ EXIF; tên object do server sinh |
| 🔍 Kiểm | Upload file `.exe` đổi đuôi `.png` bị `400`; logo mới có trong `ProviderChanged` |

### S5-22 `ProviderChanged`

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Outbox + publisher theo catalog D06, key là provider ID. Search, PMS, Event dùng event này |
| 🔍 Kiểm | Đăng ký, sửa profile thì consumer thử thấy event đúng schema |

### S5-23 Kafka ACL

| Phần | Nội dung |
|---|---|
| 🧰 Infra | Mỗi service một SCRAM principal (`pp-account`, `pp-catalogue`…), ACL chỉ đọc, ghi topic của mình (D07 §10, D06 §8); đổi biến `PP_KAFKA_<SERVICE>_SASL_USERNAME` trong `pps-deploy` |
| 📌 Ghi chú | Không kịp thì giữ user chung `pp` và ghi technical debt ở PLAN-M2-07 |
| 🔍 Kiểm | Principal của Rating ghi vào topic booking bị từ chối |

### S5-24, S5-25 Kiểm thật và seed

| Task | Nội dung |
|---|---|
| S5-24 | Chạy đăng ký → kích hoạt → đăng nhập → route bảo vệ → đăng xuất → gọi lại trên `main`; chạy checklist bảo mật ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done#4. Checklist bảo mật\|DoD §4]]; ghi S11-7 ✅ vào tracker PLAN-M2-07 |
| S5-25 | Topic `ProviderChanged`, biến môi trường Account, Gateway qua PR `pps-deploy`; seed `owner.vn`, `owner.th`, `owner.global` |

## 5. Phụ thuộc

| Hướng | Domain | Cái gì |
|---|---|---|
| ➡ Cho | Mọi domain | Route, security filter (S5-09), header danh tính |
| ➡ Cho | I03, I06, I07 | `ProviderChanged` cho Search, Event, replica |

## 6. Xong khi

- [ ] Đăng ký, kích hoạt, đăng nhập, khóa, đăng xuất, refresh chạy trên app-pp
- [ ] Gọi thẳng service bỏ qua Gateway bị `401`; vượt rate limit bị `429`; CP đúng partner key mới gọi được
- [ ] Profile, logo lưu thật
- [ ] Đủ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD]]; màn 2, 3 ở [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10]] tick cột API

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Edge, Security]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Storage]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough|D14 Feature Flows]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image Flow]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]] (AC gốc)
