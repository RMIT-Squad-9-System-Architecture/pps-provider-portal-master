---
id: HO-M2-01-06-BACH-01
tags: [handoffs, milestone-2, deployment, cicd, runbook, pps]
aliases: [CI/CD pipeline runbook]
created: 2026-12-15
updated: 2026-12-15
---
# 🚚 CI/CD pipeline (Luong Chi Bach)

> [!abstract] TL;DR
> Đủ đầu vào để dựng đường ống ngay: user `deploy` trên Máy 1, 2, 3 PP, IP và host key trong env pool, Docker và Compose có sẵn. Test bằng frontend hoặc image chỉ có `/health`; service backend thật chờ Máy 6 và Máy 4.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/00-index|bach/]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/02-machine-6-database|02 Máy 6]]

## 1. GitHub Secrets của `pps-deploy`

| Secret | Lấy ở đâu | Trạng thái |
|---|---|---|
| `DEPLOY_SSH_HOST_M1`, `_M2`, `_M3` | Env pool STT 33 | ✅ có giá trị |
| `DEPLOY_SSH_USER` | `deploy` (env pool STT 34) | ✅ |
| `DEPLOY_SSH_KNOWN_HOSTS` | Env pool STT 34 (3 dòng `ssh-ed25519`, đã đối chiếu với máy) | ✅ |
| `DEPLOY_SSH_KEY` | Khóa riêng `gha-pps-deploy` của Luong Chi Bach | ⏳ nhập thẳng, không qua pool |
| `GHCR_READ_TOKEN` (tên đề xuất) | Token `read:packages` (PQ-108) | ⏳ TBD tên và người tạo |
| Biến runtime của service | Env pool (DB, Redis, Kafka, Eureka, TLS) | ⏳ chờ Máy 6, Máy 4 |

Cổng SSH 22. User `deploy`: chỉ nhóm `docker`, không sudo, home `/home/deploy`.

## 2. Các bước workflow

| # | Bước | Ghi chú |
|---|---|---|
| 1 | Build `linux/arm64` bằng `docker buildx`, tag commit SHA | Máy A1 là ARM; image amd64 không chạy |
| 2 | Đẩy lên GHCR private | |
| 3 | SSH Máy 1 (`deploy`), `docker login ghcr.io`, ghi `.env`, `docker compose pull && up -d` | Thư mục `/home/deploy/pps/` (đề xuất) |
| 4 | Health check qua SSH trên `localhost` | Đường dẫn: **TBD** (T2) |
| 5 | Đỏ: `IMAGE_TAG=<SHA cũ> docker compose up -d`, dừng workflow | R3 |
| 6 | Xanh: lặp bước 3 → 5 cho Máy 2 | R4 |
| 7 | Máy 3 (frontend): deploy riêng, publish 80, 443 | Cổng đã mở 2026-12-14 |
| 8 | `docker image prune -f`, báo kênh squad | R7; đĩa còn khoảng 19 GB mỗi máy |

## 3. Thử nhanh

```bash
# Từ máy cá nhân (IP: env pool STT 33)
ssh bach@<IP Máy 1>
ssh -i <khóa deploy> deploy@<IP Máy 1> 'hostname && docker ps'

# Trong Máy 1
tailscale status
tailscale ping -c 3 shared-m4-gateway   # "via <IP>:41641" là nối thẳng
```

## 4. Còn mở

| # | Việc | Trạng thái |
|---|---|---|
| 1 | Chốt T1: Gateway PP trên Máy 4 deploy bằng CI hay tay | TBD |
| 2 | Chốt T2: đường dẫn health check | TBD |
| 3 | Tên và người tạo token đọc GHCR | TBD |
| 4 | DNS `roomscanner.me` (W5): `app-pp` → Máy 3 PP; `api-pp`, `api-cp`, `kafka` → Máy 4; `app-cp` → Máy 3 CP; `pms` → Máy 5. IP trong env pool hoặc hỏi Tran Dinh Hai | ⏳ |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff|HO-M2-01 §4 (R1 → R9, C1 → C5, biến)]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/01-common-context|Context chung]]
