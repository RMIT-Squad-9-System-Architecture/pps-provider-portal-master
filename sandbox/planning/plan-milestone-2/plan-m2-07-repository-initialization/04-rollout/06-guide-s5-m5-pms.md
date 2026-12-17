---
id: PLAN-M2-07-04-06
tags: [planning, milestone-2, deployment, guide, pms, pps]
aliases: [Guide S5 Máy 5, Rollout S5]
created: 2026-12-15
updated: 2026-12-15
---
# 🏨 Guide S5 - Máy 5 (`shared-m5-pms`): Shared PMS

> [!abstract] TL;DR
> PMS thuộc phạm vi PP (người dùng chốt 2026-12-15), Tran Nhat Minh là PIC. Design chưa chốt (PQ-804) nhưng **deploy skeleton ngay** (người dùng yêu cầu 2026-12-15) để Squad 10, Squad 4 và PMS Integration gọi thử: `pms-1`, `pms-2` sau Caddy ở `https://pms.roomscanner.me`. Nghiệp vụ thêm khi PQ-804 chốt. PMS chỉ deploy khi ra version (v1.0, v1.1), báo Squad 10, Squad 4 trước (R6).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/05-guide-s4-app-machines|05 Máy 1, 2, 3]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/07-monitoring|07 Theo dõi]]

## Bước 1. Quyền và Docker

- `minh` có SSH và sudo trên `m5` (S0 bước 2).
- User SSH là `bachluong` (sudo, chưa nhóm `docker`); Oracle Linux 9.8, **chưa có Docker** (kiểm 2026-12-15).
- Xem hệ điều hành, cài Docker, tường lửa Tailscale như [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/03-guide-s2-m6-database#Bước 2. Cài Docker|Guide Máy 6 bước 1 → 3]] (bỏ `max_map_count`); `sudo install -d -o bach -g bach /opt/pps/m5`.

**Kiểm:** `ssh m5 'docker version --format {{.Server.Arch}}'` ra `arm64`; máy có khoảng 6 GB, dự kiến dùng 2,6 GB (Final Plan §2).

## Bước 2. PostgreSQL, Redis cho PMS

```bash
scripts/gen-secrets.sh m5
scripts/build-env.sh m5          # .secrets/env-m5; lần đầu điền HOST_TS_IP rồi chạy lại
scp -r machines/m5/. m5:/opt/pps/m5/ && scp .secrets/env-m5 m5:/opt/pps/m5/.env && ssh m5 'chmod 600 /opt/pps/m5/.env'
ssh m5 'cd /opt/pps/m5 && docker compose up -d pms-postgres pms-redis && docker compose ps'
```

**Kiểm:** hai container `healthy`, cổng chỉ nghe trên IP `100.x` (`sudo ss -ltnp`).

## Bước 3. User `deploy` và secret cho CI

Trên m5 (giống C1 ở Máy 1, 2, 3):

```bash
sudo useradd -m -s /bin/bash -G docker deploy
sudo install -d -m 700 -o deploy -g deploy /home/deploy/.ssh
echo '<dòng .pub của gha-pps-deploy>' | sudo tee /home/deploy/.ssh/authorized_keys >/dev/null
sudo chown deploy:deploy /home/deploy/.ssh/authorized_keys && sudo chmod 600 /home/deploy/.ssh/authorized_keys
command -v restorecon && sudo restorecon -R /home/deploy/.ssh
```

Trên laptop: thêm dòng host key Máy 5 vào `.local/known_hosts_ci` rồi đặt lại `DEPLOY_SSH_KNOWN_HOSTS`; thêm secret `DEPLOY_SSH_HOST_M5`, `ENV_M5` (`scripts/build-env.sh m5`), và `PPS_DEPLOY_DISPATCH_TOKEN` cho repo `pms-master`.

**Kiểm:** `ssh -i ~/.ssh/pps_gha_deploy deploy@<IP Máy 5> 'docker ps'` chạy được.

## Bước 4. Mở cổng 443 (PQ-812)

Nhờ anh Ngọc mở `443/tcp` ở security list Máy 5; trong máy mở `443/tcp` ở tường lửa. Đợt skeleton mở cho mọi IP vì chưa có dữ liệu; khi PMS có dữ liệu thật, Tran Nhat Minh chốt danh sách IP đối tác (T5) và giới hạn lại.

**Kiểm:** từ laptop `nc -vz -w 3 pms.roomscanner.me 443` báo `refused` (cổng mở, chưa có gì nghe).

## Bước 5. Deploy skeleton `pms-v0.1.0`

Sau khi PR merge vào `main`, báo kênh chung các squad, rồi đẩy tag. Bản `pms-v0.1.0` (2026-12-16) phát hành từ `pms-master`; từ 2026-12-17 mã ở repo `pms-service` (PQ-818), các bản sau đẩy tag ở đó:

```bash
cd ../pms-master/codebase/pms-service && git pull && git tag pms-v<x.y.z> && git push origin pms-v<x.y.z>
gh run list -R RMIT-Squad-9-System-Architecture/pms-service -L 1       # publish
gh run list -R RMIT-Squad-9-System-Architecture/pps-deploy -L 1        # deploy, pms-1 rồi pms-2
```

Repo mới đẩy vào package GHCR đã có thì admin org cấp quyền trước: package `pms-service` → **Package settings** → **Manage Actions access** → **Add Repository** → role **Write**; thiếu bước này job publish báo `denied: permission_denied`. Đã cấp cho repo `pms-service` 2026-12-17; `pms-v0.1.1` là bản đầu từ repo mới, `pms-1`, `pms-2` trả `0.1.1`.

**Kiểm:**

- `ssh m5 'docker ps --format "{{.Names}} {{.Status}}"'`: `pms-1`, `pms-2`, `caddy-pms` đều `Up`, hai PMS `healthy`.
- `curl -sS https://pms.roomscanner.me/api/v1/status` gọi vài lần thấy `instance` đổi giữa `pms-1` và `pms-2`.
- `https://pms.roomscanner.me/swagger-ui.html` mở được; gửi link cho Squad 10, Squad 4.
- Từ Máy 2: `ssh m2 'curl -sS http://$(tailscale ip -4 shared-m5-pms):9000/actuator/health'` ra `UP` (đường PMS Integration gọi qua Tailscale).

Bản sau: Tran Nhat Minh hoặc Luong Chi Bach đẩy tag `pms-v0.2.0`..., báo các squad trước (R6).

Xong bước nào đổi S5-1 → S5-4 ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]].

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/minh/01-machine-5-pms|Runbook Máy 5 (Tran Nhat Minh)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 PMS Shared Design]]
