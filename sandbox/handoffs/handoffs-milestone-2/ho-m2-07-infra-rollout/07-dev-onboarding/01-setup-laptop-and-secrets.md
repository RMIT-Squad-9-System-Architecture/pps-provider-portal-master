---
id: HO-M2-07-07
tags: [handoffs, milestone-2, onboarding, developer-guide, secrets, local, pps]
aliases: [Onboarding 01 setup laptop, Setup laptop và secret]
created: 2026-12-19
updated: 2026-12-19
---
# 💻 Onboarding 01 - Cài laptop, repo, SSH, `.local/`

> [!abstract] TL;DR
> Cài công cụ → clone repo → bật hook → cài alias SSH trong `.local/` → chạy local. `.local/` và `codebase/` bị Git ignore.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/00-index|Onboarding]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/02-datadog-logs|02 Datadog]]

## 1. Công cụ

Git for Windows, GitHub CLI (`gh auth login`), JDK **21**, Docker Desktop, Node 22 (frontend). Không cần cài Maven, PostgreSQL, Kafka. Chi tiết: [[technical-documents/devops/01-local-environment|Local Environment]].

## 2. Clone và cập nhật repo

Git Bash:

```bash
gh repo clone RMIT-Squad-9-System-Architecture/pps-provider-portal-master
cd pps-provider-portal-master/codebase
for r in pps-provider-client pps-discovery-service pps-gateway-service pps-account-service \
  pps-catalogue-service pps-search-service pps-booking-service pps-rating-service \
  pps-event-notification-service pps-pms-integration-service pps-deploy; do
  [ -d "$r" ] || gh repo clone "RMIT-Squad-9-System-Architecture/$r"; done
```

Sau đó dùng menu, trong **PowerShell** ở gốc repo master: `.\scripts\pps-repos.ps1`

- Lần đầu: chọn `3` (checkout, Enter = `main`) rồi `2` (update). Enter ở bước chọn repo = tất cả.
- Log mỗi lần chạy: `scripts\logs\` (menu `7` mở folder).
- Báo `running scripts is disabled`: chạy một lần `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, gõ `Y`.
- Không chạy file `.sh` trong PowerShell (cửa sổ tự tắt).

## 3. Bật hook chặn lộ secret

```bash
git config core.hooksPath .githooks                                   # trong pps-provider-portal-master
git -C codebase/pps-deploy config core.hooksPath .githooks
```

Bị hook chặn: thay giá trị bằng `<...>`, không dùng `--no-verify`.

## 4. Alias SSH (cần để xem database)

1. **Khóa:** `ls ~/.ssh/id_ed25519.pub`. Chưa có: `ssh-keygen -t ed25519`. Chưa có tài khoản máy: gửi file `.pub` cho Luong Chi Bach.
2. **Tạo** `.local/ssh_config` ở gốc repo master. IP lấy ở env pool (nhóm IP máy). User: Minh `minh` (Máy 1, 6), Hải `hai` (Máy 6).
   ```
   Host m6
     HostName <IP Máy 6>
     User <user của bạn>
   Host m1
     HostName <IP Máy 1>
     User <user của bạn>
   Host m1 m6
     IdentityFile ~/.ssh/id_ed25519
     IdentitiesOnly yes
     ServerAliveInterval 30
   ```
3. **Thêm vào đầu** `C:\Users\<tên>\.ssh\config` (sửa đường dẫn):
   ```
   Include /d/<đường dẫn>/pps-provider-portal-master/.local/ssh_config
   Include D:/<đường dẫn>/pps-provider-portal-master/.local/ssh_config
   ```
4. **Thử:** `ssh m6 hostname` → `pp-m6-db`.

| Lỗi | Sửa |
|---|---|
| `Permission denied (publickey)` | Gửi file `.pub` cho Bach |
| `Could not resolve hostname m6` | Sai đường dẫn ở dòng `Include` |

> [!warning] Mỗi người tự tạo `.local/`, không gửi bản của người khác (có token, user riêng). Không để trên laptop: mật khẩu superuser, khóa ký token, API key Resend, Google secret, key R2.

## 5. Chạy local

```bash
cd codebase/pps-deploy/local && cp .env.example .env
docker compose up -d                          # cả stack
COMPOSE_PROFILES=infra docker compose up -d   # chỉ DB, Kafka, Redis; service chạy trong IDE
```

Gateway `localhost:8080` · Frontend `localhost:3000` (`npm run dev`) · Mailpit (thư gửi ra) `localhost:8025`.

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/01-local-environment|Local Environment]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup|Thiết lập `.local/` (bản đầy đủ)]]
