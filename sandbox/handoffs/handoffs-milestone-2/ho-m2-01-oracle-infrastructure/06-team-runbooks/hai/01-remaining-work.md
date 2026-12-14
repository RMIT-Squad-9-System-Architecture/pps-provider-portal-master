---
id: HO-M2-01-06-HAI-01
tags: [handoffs, milestone-2, deployment, oracle, tailscale, runbook, pps]
aliases: [Việc còn lại Tran Dinh Hai]
created: 2026-12-15
updated: 2026-12-15
---
# 🧱 Việc còn lại của Tran Dinh Hai

> [!abstract] TL;DR
> Còn giữ: tailnet (chủ), 4 VM tài khoản PP (`pp-m1-services`, `pp-m2-services`, `pp-m3-frontend`, `cp-db`), Oracle Console tài khoản PP, kiểm chi phí hằng tuần. Đã xong W1, W2, W3, W7 và phần địa chỉ Máy 4 trong env pool.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/hai/00-index|hai/]]

## 1. Việc còn lại

| # | Việc | Chờ gì | Trạng thái |
|---|---|---|---|
| H1 | Revoke 3 auth key Tailscale (bị ghi vào log sudo khi nối máy); máy đã nối không bị ảnh hưởng | - | ⏳ |
| H2 | Mời anh Ngọc làm Admin tailnet (quản lý máy CP, key, ACL) | - | ⏳ |
| H3 | W4: user Oracle Console cho Lam (nhóm `squad9-admins`) | Email của Lam | ⏳ |
| H4 | W9: kiểm Cost Analysis tài khoản PP hằng tuần (mục tiêu 0 USD) | Hằng tuần | ⏳ |
| H5 | Đổi tên 4 VM trên Oracle Console cho khớp tên Tailscale | - | ⏳ không gấp |
| H6 | W10: env pool phần hạ tầng tài khoản PP | Theo §4.2 HO-M2-01 | 🟡 phần lớn đã điền |
| H7 | Thêm khóa `.pub` thiết bị mới cho `bach`, `minh`, `lam` khi được nhờ (không ghi đè dòng cũ) | Khi có yêu cầu | Khi cần |
| H8 | Thêm user hoặc mở cổng trên 4 VM tài khoản PP khi Luong Chi Bach cần (ví dụ user `deploy` khác, cổng mới) | Yêu cầu của Luong Chi Bach | Khi cần |

## 2. Đã xong

| Việc | Ngày |
|---|---|
| Dựng 4 VM tài khoản PP: IAM, quota, budget, Docker, user `bach` | 2026-12-13 |
| Tailnet, ACL 3 tag, 10/10 máy nối thẳng (W1, PQ-125) | 2026-12-14 |
| User `minh`, `lam` (W2), user `deploy` cho CI (W3) | 2026-12-14 |
| Đổi tên Tailscale và hostname 4 VM theo mẫu `<team>-<số máy>-<vai trò>` | 2026-12-14 |
| Mở 80, 443 cho `pp-m3-frontend` (security list và `firewalld`) | 2026-12-14 |
| Env pool: IP, user, host key cho CI; `TRUSTED_PROXY_CIDRS`, `EUREKA_URLS`, `PP_KAFKA_BOOTSTRAP_SERVERS` | 2026-12-14 |
| Giao khóa CA nội bộ PP, W6 và Máy 6 cho Luong Chi Bach | 2026-12-15 |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff|HO-M2-01]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/05-machine-access-guide|05 Tra cứu máy]]
