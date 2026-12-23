---
id: HO-M2-07-07
tags: [handoffs, milestone-2, onboarding, developer-guide, security, faq, pps]
aliases: [Onboarding 05 quy tắc, Dev FAQ]
created: 2026-12-19
updated: 2026-12-19
---
# 📏 Onboarding 05 - Quy tắc, địa chỉ, hỏi đáp

> [!abstract] TL;DR
> Năm quy tắc không được sai: không commit secret và IP, không in secret ra log, merge là deploy nên CI xanh mới merge, không sửa tay trên máy, biến hay topic mới phải báo infra trước. Kèm bảng địa chỉ, dịch vụ ngoài và câu hỏi hay gặp.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/00-index|Onboarding]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|04 CI/CD]]

## 1. Năm quy tắc

| # | Quy tắc | Vì sao |
|---|---|---|
| 1 | Không commit secret, IP, file `.env`; bật hook (note 01 §3), không dùng `--no-verify` | Repo sẽ public; lộ một lần là phải đổi khóa cả hệ thống |
| 2 | Không in mật khẩu, token, khóa, dữ liệu cá nhân ra log | Log nằm trên Datadog, nhiều người đọc |
| 3 | CI xanh + 1 review mới merge; merge xong báo kênh squad | Merge là deploy lên môi trường duy nhất |
| 4 | Không SSH vào máy sửa tay, không đổi dữ liệu database bằng tay | Deploy sau ghi đè; database chỉ đổi qua API hoặc Flyway |
| 5 | Biến môi trường, topic Kafka mới: báo infra **trước khi merge** | Thiếu biến hay topic thì service không lên, deploy đỏ |

## 2. Địa chỉ

| Gì | Server | Local |
|---|---|---|
| Web PP | `https://app-pp.roomscanner.me` | `http://localhost:3000` |
| API (Gateway) | `https://api-pp.roomscanner.me` | `http://localhost:8080` |
| Health | `https://api-pp.roomscanner.me/actuator/health` | `http://localhost:8080/actuator/health` |
| Ảnh khách sạn, logo | `https://img-pp.roomscanner.me`, `https://logo-pp.roomscanner.me` (R2) | RustFS trong Compose |
| Mail | Resend (thật) | Mailpit `http://localhost:8025` |
| Log, số đo | Datadog `https://<DD_SITE>` | `docker compose logs -f` |

## 3. Dịch vụ ngoài đã sẵn

| Dịch vụ | Trạng thái | Dev cần biết |
|---|---|---|
| Email Resend | ✅ Account, Event Notification đã có cấu hình SMTP, gửi từ `no-reply@roomscanner.me` | Gói Free **100 mail/ngày**: test gửi hàng loạt ở local (Mailpit), đừng test trên server |
| Google OAuth | ✅ Client `pp-web`, mọi tài khoản Google đăng nhập được | Redirect URI đã có từ 2026-12-22: `https://app-pp.roomscanner.me/auth/google/callback`, `http://localhost:3000/auth/google/callback`, `http://localhost:5173/auth/google/callback` (Google trả về trang web). Đổi đường dẫn callback thì phải thêm URL mới trên Google Console. Frontend phải có trang `/privacy` (TD-08) |
| PayPal Sandbox | ⏸ Chưa có (TD-07) | Dev nhận escrow Booking tự tạo app Sandbox (tài khoản PayPal Personal là đủ), gửi Client ID, Secret cho infra |
| Ảnh R2 | ✅ 4 bucket | Upload qua service, không ghi thẳng bucket |
| Khóa token JWE, JWT | ✅ Đã sinh, Account, Gateway đọc | Định dạng khóa: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/06-token-keys/00-index\|HO-M2-07 06]] |

## 4. Hỏi đáp

| Hỏi | Đáp |
|---|---|
| Lấy mật khẩu chỉ đọc, IP máy ở đâu? | Env pool Luong Chi Bach chia sẻ. Chép vào `.local/`, không dán vào chat chung |
| Laptop không chạy nổi cả stack? | `COMPOSE_PROFILES=infra docker compose up -d`, chạy service đang làm trong IDE |
| Test chạy lâu vì Testcontainers? | Bình thường lần đầu (tải image). Docker Desktop phải đang chạy |
| Merge rồi mà server chưa đổi? | Xem `pps-deploy` → Actions → deploy. Chưa có lượt mới: CI `publish` của repo mình đỏ |
| Service trên server lỗi mà local chạy được? | Datadog Live Tail (note 02). Hay gặp: thiếu biến môi trường (note 04 §5), migration Flyway lỗi |
| Muốn xem dữ liệu nhưng không có SSH? | Báo Luong Chi Bach xin tài khoản SSH một máy PP |
| Cần đổi dữ liệu trên server để test? | Gọi API. Trường hợp đặc biệt: nhờ infra, ghi câu lệnh vào issue |
| Datadog báo "no account"? | Đăng nhập ở `<DD_SITE>`, không phải `app.datadoghq.com` |

## 5. Hỏi ai

| Việc | Người |
|---|---|
| CI/CD, deploy, rollback, secret, env pool, Datadog, Máy 6 | Luong Chi Bach |
| Tailscale, 4 VM tài khoản PP, thêm user SSH Máy 1, 2, 3 | Tran Dinh Hai |
| Shared PMS Máy 5 | Tran Nhat Minh |

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/00-index|DevOps registry]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt|Technical Debt]]
- [[technical-documents/devops/02-domain-strategy|Domain Strategy]]
