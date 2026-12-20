---
id: HO-M2-01-06-BACH-01
tags: [handoffs, milestone-2, deployment, cicd, runbook, pps]
aliases: [CI/CD pipeline runbook]
created: 2026-12-15
updated: 2026-12-16
---
# 🚚 CI/CD pipeline (Luong Chi Bach)

> [!abstract] TL;DR
> Đường ống chạy từ 2026-12-16 (Rollout S4): merge vào `main` của repo service → CI publish `ghcr.io/<org>/<repo>:sha-<7>` → `repository_dispatch` sang `pps-deploy` → `deploy.yml` SSH bằng user `deploy`, đổi từng container, chờ `healthy`, đỏ thì tự quay về tag cũ. Deploy hay rollback tay: Actions → **deploy** → **Run workflow** (service, tag).

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/00-index|bach/]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/02-machine-6-database|02 Máy 6]]

## 1. GitHub Secrets của `pps-deploy`

| Secret | Lấy ở đâu | Trạng thái |
|---|---|---|
| `DEPLOY_SSH_HOST_M1` → `_M5` | Env pool STT 33 (Máy 4: máy mới 2026-12-16) | ✅ |
| `DEPLOY_SSH_KNOWN_HOSTS` | Host key 5 máy, đã đối chiếu trong máy | ✅ 2026-12-16 |
| `DEPLOY_SSH_KEY` | Khóa riêng `gha-pps-deploy` của Luong Chi Bach, nhập thẳng | ✅ |
| `GHCR_READ_USER`, `GHCR_READ_TOKEN` | Token `read:packages` (PQ-108) | ✅ |
| `ENV_M1` → `ENV_M5` | `scripts/build-env.sh m<n>` từ `.secrets/` và env pool, 0 biến thiếu | ✅ 2026-12-16 |

User `deploy`: chỉ nhóm `docker`, không sudo, thư mục `/home/deploy/pps` (`compose.yaml`, `.env`, `tags.env`).

## 2. Các bước workflow

| # | Bước | Ghi chú |
|---|---|---|
| 1 | Repo service: CI build `linux/arm64`, publish GHCR `sha-<7>` khi merge `main` | Máy A1 là ARM |
| 2 | `repository_dispatch` `deploy` {repo, tag} sang `pps-deploy` | |
| 3 | `deploy.yml`: chọn máy theo D03 (Account, Booking, Search: Máy 1, 2; Catalogue, Rating: Máy 1; Event Notification, PMS Integration: Máy 2; frontend: Máy 3; Eureka, Gateway: Máy 4) | Mỗi lần một máy |
| 4 | Chép `compose.yaml`, `remote-deploy.sh`, `.env`; `docker login ghcr.io` | |
| 5 | `remote-deploy.sh`: ghi tag vào `tags.env`, pull, đổi từng container, chờ `HEALTHCHECK` của image `healthy` (tối đa 240 s) | Kéo image hỏng: giữ nguyên `tags.env` (PR #7) |
| 6 | Đỏ: quay về tag trong `tags.prev.env`, run đỏ, job máy sau không chạy | Đã thử 2026-12-16 bằng frontend: tự quay về, `app-pp` không gián đoạn |
| 7 | Xanh: máy tiếp theo; bật Caddy nếu chưa chạy; xóa image cũ hơn 3 ngày | Gateway thử lại GET sang bản còn lại khi một bản đang khởi động lại (`pps-gateway-service` PR #4): deploy lại không lỗi request (S6-7: 1492/1492) |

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
| 1 | T1: Gateway PP deploy bằng CI | ✅ chốt CI |
| 2 | T2: health check là `HEALTHCHECK` của image (Spring: `/actuator/health`; frontend: `/` trên `127.0.0.1`) | ✅ |
| 3 | R4 thứ tự Máy 1 rồi Máy 2: matrix `max-parallel: 1` không giữ thứ tự, đổi sang 2 job `deploy-first`, `deploy-second` (`pps-deploy` PR #8) | ✅ 2026-12-16 |
| 4 | DNS `roomscanner.me`: `app-pp`, `api-pp`, `api-cp`, `pms` đã trỏ đúng; `kafka` chưa có bản ghi (chưa cần, client đi qua Tailscale) | ✅ |
| 5 | Tên job: GitHub không tính `name` của job bị bỏ qua, service một máy hiện nguyên biểu thức `${{ needs.plan.outputs.second }}`. Đổi sang tên cố định `deploy first machine`, `deploy second machine`; máy ở step `Deploy to M1` và summary của `plan` (`pps-deploy` PR #10; thử bằng tag sai, `plan` dừng trước SSH) | ✅ 2026-12-17 |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff|HO-M2-01 §4 (R1 → R9, C1 → C5, biến)]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/01-common-context|Context chung]]
