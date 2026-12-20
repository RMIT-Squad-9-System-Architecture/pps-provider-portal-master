---
id: HO-M2-07-07
tags: [handoffs, milestone-2, onboarding, developer-guide, database, pgadmin, pps]
aliases: [Onboarding 03 pgAdmin, Xem database server]
created: 2026-12-19
updated: 2026-12-19
---
# 🗄️ Onboarding 03 - Xem database bằng pgAdmin

> [!important] Mỗi lần xem database
> 1. Nhấp đúp **PPS DB tunnel** trên Desktop (chạy `scripts/db-tunnel.sh`). **Để nguyên cửa sổ, không đóng.**
> 2. Mở pgAdmin → nhóm **PPS Máy 6** → server.
> 3. Xem xong: đóng cửa sổ tunnel.
>
> pgAdmin hỏi mật khẩu server = tunnel đang tắt.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/00-index|Onboarding]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/02-datadog-logs|02 Datadog]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|04 CI/CD]]

## 1. Cài một lần

Cần trước: `ssh m6 hostname` chạy được ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/01-setup-laptop-and-secrets#4. Alias SSH (cần để xem database)|Note 01 §4]]), [pgAdmin 4](https://www.pgadmin.org/download/) đã mở một lần để đặt master password, mật khẩu `pp_readonly` từ env pool.

1. Đóng pgAdmin.
2. PowerShell:
   ```powershell
   cd <đường dẫn>\pps-provider-portal-master\codebase\pps-deploy
   .\scripts\setup-db-viewer.ps1
   ```
3. Dán mật khẩu `pp_readonly` khi được hỏi (gõ không hiện chữ). Thấy `Done.` là xong: có 15 server trong pgAdmin và shortcut **PPS DB tunnel** trên Desktop.

Báo `running scripts is disabled`: chạy một lần `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, gõ `Y`, rồi chạy lại bước 2.

## 2. Dùng

- Xem bảng: server (ví dụ `m6-booking-vn`) → Databases → `booking_vn` → Schemas → public → Tables → chuột phải → **View/Edit Data**.
- Viết SQL: chọn database → **Tools → Query Tool** → **F5**.
- Mất shortcut: Git Bash trong `pps-deploy`, gõ `scripts/db-tunnel.sh`.

## 3. Lỗi hay gặp

| Thấy | Làm |
|---|---|
| Hỏi mật khẩu khi bấm server, `timeout`, `refused` | Tunnel tắt: **Cancel**, mở **PPS DB tunnel**, chuột phải server → **Connect Server** |
| Hỏi mật khẩu ngay khi mở pgAdmin | Master password bạn tự đặt |
| Cửa sổ tunnel báo `Tunnel closed` | Mất mạng hoặc máy ngủ: mở lại shortcut |
| `permission denied` khi `UPDATE` | Đúng thiết kế, chỉ đọc. Sửa schema bằng migration Flyway trong repo service |

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/03-database-access|Database Access]] (bảng cổng, Redis, Elasticsearch)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/10-guide-db-viewer|Guide S8]]
