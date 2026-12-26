---
id: PLAN-M2-07-04-15
tags: [planning, milestone-2, deployment, smtp, resend, paypal, google-oauth, guide, pps]
aliases: [Guide S12 dịch vụ ngoài, Rollout S12, External Services M2]
created: 2026-12-19
updated: 2026-12-19
---
# ✉️ Guide S12 - Dịch vụ ngoài: email (Resend), PayPal Sandbox, Google OAuth

> [!abstract] TL;DR
> Nối PP với 3 dịch vụ ngoài:
> - **Email** qua Resend (PQ-820 chốt 2026-12-19): xác thực `roomscanner.me` bằng SPF, DKIM, DMARC trên Cloudflare, Account và Event Notification gửi qua SMTP;
> - **PayPal Sandbox** cho escrow của Booking;
> - **Google OAuth client** cho đăng nhập Google (code chưa đọc, tạo sẵn).
>
> Người dùng tạo tài khoản và bấm trên dashboard; Claude kiểm bản ghi DNS, nối biến, mở PR, ghi env pool.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/14-guide-s11-secrets|14 Guide S11]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/16-guide-s13-backup-demo|16 Guide S13]]

## 📍 Tiến độ (cập nhật 2026-12-19)

| Bước | Việc | Ai | Trạng thái |
|---|---|---|---|
| 0 | Chốt PQ-820 | Luong Chi Bach | ✅ 2026-12-19: Resend (Brevo không xác thực được tài khoản) |
| 1 | Resend: tài khoản, thêm domain | Luong Chi Bach | ✅ 2026-12-19 (Tokyo) |
| 2 | Bản ghi DNS của Resend trên Cloudflare, DMARC | Luong Chi Bach, Claude kiểm | ✅ 2026-12-19, Verified |
| 3 | API key gửi mail, giá trị SMTP vào env pool | Luong Chi Bach, Claude ghi | ✅ 2026-12-19 |
| 4 | PR `pps-deploy`: STARTTLS (✅ #24); `PAYPAL_*` (TD-07) | Claude viết, Luong Chi Bach merge | ✅ email; PayPal ⏸ TD-07 |
| 5 | PayPal Sandbox app | Dev nhận escrow Booking | ⏸ TD-07 (2026-12-19) |
| 6 | Google OAuth client | Luong Chi Bach | ✅ 2026-12-19, In production (TD-08 trang `/privacy`) |
| 7 | `ENV_M1`, `ENV_M2`, deploy lại, gửi thử một email | Claude (người dùng cho phép) | ✅ email 2026-12-19; PayPal theo TD-07 |

Trạng thái chính thức: [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking|Plan Status Tracking]] (S12-1 → S12-5).

## 1. Hiện trạng

| Mục | Đang có |
|---|---|
| SMTP | `SMTP_HOST=smtp.invalid`, user, mật khẩu trống; Account, Event Notification đọc `SMTP_*`; Compose tắt mail health (`MANAGEMENT_HEALTH_MAIL_ENABLED=false`) |
| STARTTLS | Code chưa bật `mail.smtp.starttls.enable`, `mail.smtp.auth`: với cổng 587 phải bật, nếu không mật khẩu đi dạng rõ hoặc bị từ chối |
| PayPal | Booking đọc `PAYPAL_BASE_URL` (mặc định sandbox), `PAYPAL_CLIENT_ID`, `PAYPAL_CLIENT_SECRET`; Compose không truyền |
| Google | Registry có `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`; code chưa đọc |

## Bước 1: Resend, thêm domain

1. Đăng ký `https://resend.com` (GitHub nhanh nhất).
2. **Domains** → **Add Domain** → `roomscanner.me`; region gần nhất nếu có chọn.
3. Chụp bảng bản ghi DNS Resend đưa ra, gửi Claude. **Chưa thêm vào Cloudflare.**

## Bước 2: bản ghi DNS trên Cloudflare

Claude so bảng của Resend với zone hiện có trước khi thêm. Thường gồm:

Bản ghi thật đã thêm (2026-12-19, thêm tay, không dùng Auto configure vì nó xin quyền sửa DNS cả tài khoản Cloudflare):

| Bản ghi | Tên | Trỏ tới, giá trị |
|---|---|---|
| TXT (DKIM) | `resend._domainkey` | Khóa `p=MIGfMA...` của Resend |
| CNAME | `send` | `send.forge.rmta.net` (qua đó có SPF `include:_spf.forge.rmta.net` và MX nhận bounce) |
| CNAME | `rsend` | `rsend-apne1.forge.rmta.net` |
| TXT (DMARC) | `_dmarc` | `v=DMARC1; p=none;` (theo dõi trước, siết sau) |

Mọi bản ghi để **DNS only**. Không sửa 7 bản ghi A, CAA, `img-pp`, `logo-pp`.

**Kiểm:** Resend → Domains báo **Verified**; Claude tra DNS công khai thấy đủ bản ghi.

## Bước 3: API key và giá trị SMTP

1. Resend → **API Keys** → **Create API Key**: quyền **Sending access**, giới hạn domain `roomscanner.me`.
2. Giá trị SMTP (đối chiếu trang SMTP của Resend lúc làm):

| Biến | Giá trị |
|---|---|
| `SMTP_HOST` | `smtp.resend.com` |
| `SMTP_PORT` | `587` |
| `SMTP_USERNAME` | `resend` |
| `SMTP_PASSWORD` | API key vừa tạo |

Địa chỉ gửi: `no-reply@roomscanner.me` (Domain Strategy §5). Nếu code đặt địa chỉ gửi bằng biến thì thêm biến đó ở Bước 4.

## Bước 4: PR `pps-deploy`

| Máy | Service | Thêm |
|---|---|---|
| 1, 2 | Account; 2 Event Notification | `SPRING_MAIL_PROPERTIES_MAIL_SMTP_AUTH=true`, `SPRING_MAIL_PROPERTIES_MAIL_SMTP_STARTTLS_ENABLE=true`, `..._STARTTLS_REQUIRED=true`; bỏ `MANAGEMENT_HEALTH_MAIL_ENABLED=false` sau khi gửi thử được |
| 1, 2 | Booking | `PAYPAL_BASE_URL`, `PAYPAL_CLIENT_ID`, `PAYPAL_CLIENT_SECRET` |
| `env.example` | m1, m2 | `SMTP_*` thành bắt buộc, thêm `PAYPAL_*` |

Trước khi merge: kiểm cổng 587 ra ngoài từ Máy 1, 2 (Oracle chặn 25, không chặn 587, vẫn phải thử): `ssh m1d 'timeout 5 bash -c "</dev/tcp/smtp.resend.com/587" && echo open'`.

## Bước 5: PayPal Sandbox

> [!warning] ⏸ Ghi nợ TD-07 (2026-12-19)
> Đăng ký PayPal bị kẹt mã SMS. Dev nhận feature escrow của Booking làm bước này ở giai đoạn dev: tài khoản PayPal **Personal** là đủ (tài khoản business ảo PayPal tự tạo trong Sandbox); đăng ký ở trang PayPal Việt Nam (`country.x=VN`) để có mã `+84`; gặp "can't send a new code" thì đợi rồi thử lại một lần. Xong gửi Client ID, Secret cho PP infra để nối `PAYPAL_*`.

1. `https://developer.paypal.com` → đăng nhập → **Apps & Credentials**, chế độ **Sandbox**.
2. **Create App**: tên `pps-booking-sandbox`, loại **Merchant**.
3. Chép **Client ID**, **Secret** vào env pool (dòng PayPal, đổi tên theo registry). `PAYPAL_BASE_URL` giữ `https://api-m.sandbox.paypal.com`.
4. **Testing Tools → Sandbox Accounts**: ghi lại tài khoản buyer thử để demo (env pool, ghi chú).

## Bước 6: Google OAuth client

1. `https://console.cloud.google.com` → tạo project `roomscanner-pp`.
2. **Google Auth Platform** (OAuth consent screen): External. Đã **Publish** (In production) 2026-12-19: Branding điền homepage `https://app-pp.roomscanner.me`, privacy `https://app-pp.roomscanner.me/privacy` (trang chưa có, TD-08), authorized domain `roomscanner.me`, không logo (có logo thì Google bắt xét duyệt thương hiệu).
3. **Clients → Create client**: Web application; Authorized JavaScript origins `https://app-pp.roomscanner.me`, `http://localhost:3000`. Authorized redirect URIs (thêm 2026-12-22, Google trả về trang web theo D09 §7.3; Account dùng `PP_FE_ORIGIN` + `/auth/google/callback`, phải khớp từng ký tự): `https://app-pp.roomscanner.me/auth/google/callback`, `http://localhost:3000/auth/google/callback`, `http://localhost:5173/auth/google/callback`. Hai URI cũ `/api/v1/auth/sso/google/callback` (cổng API) xóa sau khi luồng mới lên `main`.
4. `GOOGLE_CLIENT_ID` (không bí mật, dùng cả ở frontend), `GOOGLE_CLIENT_SECRET` vào env pool. Compose truyền khi code đọc.

## Bước 7: secret, deploy lại, gửi thử

`build-env.sh m1`, `m2` → `gh secret set ENV_M1`, `ENV_M2` → deploy lại Account, Event Notification, Booking cùng tag.

| Kiểm | Mong đợi |
|---|---|
| Account, Event Notification `healthy` khi đã bật lại mail health | Kết nối SMTP được |
| Gửi thử một email (luồng kích hoạt tài khoản hoặc endpoint test) | Tới hộp thư, không vào spam; header có `dkim=pass`, `spf=pass` |
| Resend → **Emails** | Thấy email, trạng thái Delivered |
| Booking gọi PayPal sandbox (khi feature escrow có trên `main`) | Lấy được access token sandbox |

## Lỗi thường gặp

| Lỗi | Nguyên nhân | Cách xử lý |
|---|---|---|
| `530 Must issue a STARTTLS command first` | Chưa bật STARTTLS | Biến `SPRING_MAIL_PROPERTIES_MAIL_SMTP_STARTTLS_*` ở Bước 4 |
| `535 Authentication failed` | Sai API key hoặc key không có quyền domain | Tạo lại key, cập nhật env pool, `ENV_M*` |
| Mail vào spam | Thiếu DKIM, DMARC hoặc domain chưa Verified | Bước 2 |
| Hết 100 email/ngày | Gói Free Resend | Resend tạm dừng gửi tới hôm sau; tránh test gửi hàng loạt |

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/02-domain-strategy|Domain Strategy]] §5 Email
- [[technical-documents/devops/00-index|DevOps registry]] (`SMTP_*`, `PAYPAL_*`, `GOOGLE_*`)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/02-pending-questions/02-closed-history|PQ-820 (đã chốt)]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/12-infra-gap-review|Rà soát infra]] §3 S12
