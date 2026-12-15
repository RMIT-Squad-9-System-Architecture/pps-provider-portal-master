---
id: PLAN-M2-07-04-05
tags: [planning, milestone-2, deployment, guide, cicd, github-actions, pps]
aliases: [Guide S4 Máy 1 2 3, Rollout S4]
created: 2026-12-15
updated: 2026-12-15
---
# 🖥️ Guide S4 - Máy 1, 2, 3: deploy lần đầu và bật deploy tự động

> [!abstract] TL;DR
> Không SSH sửa tay trên Máy 1, 2, 3: mọi thứ đi qua workflow `deploy.yml` của `pps-deploy` bằng user `deploy`. Bạn ghép `.env` từng máy thành secret, chạy workflow cho từng service theo thứ tự, theo dõi run và trạng thái container. Xong thì mỗi lần merge vào `main` là tự deploy. Cần S2, S3 xong (service cần database, Kafka, Eureka để `healthy`).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/04-guide-s3-m4-shared|04 Máy 4]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/06-guide-s5-m5-pms|06 Máy 5]]

## Bước 1. User `deploy` còn dùng được

```bash
for h in m1d m2d m3d; do ssh $h 'hostname; docker ps --format x | wc -l'; done
```

**Kiểm:** in ra tên 3 máy, không báo `permission denied`.

## Bước 2. Ghép `.env` từng máy thành secret

Ở `codebase/pps-deploy`:

```bash
scripts/build-env.sh m1     # ghép machines/m1/env.example + .secrets/m4.env, m6.env → .secrets/env-m1
scripts/build-env.sh m2
scripts/build-env.sh m3
```

Script in danh sách biến còn thiếu (thường là `HOST_TS_IP`, khóa JWE, Google, PayPal, R2, SMTP). Điền phần thiếu vào `.secrets/env-mN` từ env pool; biến tính năng chưa làm (Google, PayPal) để trống. Chạy lại tới khi in `0 biến thiếu`, rồi:

```bash
for m in 1 2 3; do gh secret set ENV_M$m -R RMIT-Squad-9-System-Architecture/pps-deploy < .secrets/env-m$m; done
```

**Kiểm:** `gh secret list -R RMIT-Squad-9-System-Architecture/pps-deploy | grep ENV_M` có 3 dòng.

## Bước 3. Deploy lần đầu

Lấy tag mới nhất của một service:

```bash
ORG=RMIT-Squad-9-System-Architecture
gh api "/orgs/$ORG/packages/container/pps-account-service/versions" --jq '.[0].metadata.container.tags[0]'
```

Chạy workflow (hoặc trên web: `pps-deploy` → **Actions** → **deploy** → **Run workflow**):

```bash
gh workflow run deploy.yml -R $ORG/pps-deploy -f service=account -f tag=sha-xxxxxxx
gh run watch -R $ORG/pps-deploy $(gh run list -R $ORG/pps-deploy -w deploy.yml -L 1 --json databaseId -q '.[0].databaseId')
```

Thứ tự: `account` → `catalogue` → `search` → `booking` → `rating` → `event-notification` → `pms-integration` → `provider-client`.

**Kiểm sau mỗi service:**

| Xem | Lệnh | Đúng khi |
|---|---|---|
| Run | `gh run watch` | Mọi bước xanh; bước `m1` xong mới tới `m2` |
| Container | `ssh m1 'docker ps --format "{{.Names}} {{.Status}}"'` | `Up ... (healthy)` |
| RAM | `ssh m1 'free -h \| head -2'` | Còn trống ít nhất 600 MB sau cả 5 service |
| Eureka | Bảng Eureka (Guide S3 bước 5) | Service có 1 hoặc 2 instance, địa chỉ `100.x` |
| Log lỗi | `ssh m1 'docker logs --tail 50 <tên>'` | Không có `Connection refused`, `password authentication failed` |

Run đỏ ở bước healthcheck: workflow đã tự quay về tag cũ. Xem log container, gửi Claude 30 dòng cuối (bỏ IP, mật khẩu).

## Bước 4. Frontend `app-pp`

Sau khi `provider-client` deploy xanh:

```bash
curl -sSI https://app-pp.roomscanner.me | head -1                       # HTTP/2 200
echo | openssl s_client -connect app-pp.roomscanner.me:443 -servername app-pp.roomscanner.me 2>/dev/null | grep issuer
```

**Kiểm:** trình duyệt mở `https://app-pp.roomscanner.me`, không cảnh báo chứng chỉ, tab Network gọi `api-pp.roomscanner.me` không lỗi CORS.

## Bước 5. Bật và thử deploy tự động

1. Mở PR nhỏ ở `pps-rating-service` (sửa README) vào `develop`, merge; mở PR `develop` → `main`, merge.
2. Theo dõi: `gh run list -R $ORG/pps-rating-service -L 2` có `publish` xanh, sau đó `gh run list -R $ORG/pps-deploy -L 1` có `deploy` do `repository_dispatch` chạy.
3. Thử rollback tay: chạy `deploy.yml` với `service=rating`, tag cũ ở bước 3. Container chạy tag cũ, `healthy`.

**Kiểm:** `ssh m1 'grep RATING /home/deploy/pps/tags.env'` đổi đúng tag sau mỗi lần.

## Bước 6. Cập nhật

- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/01-cicd-pipeline|Runbook CI/CD]]: §1 secret ✅, §4 việc còn mở chốt T2 (PQ-808).
- Board (R9): cột **Deployment** là service đang chạy trên VM.
- Báo kênh squad: link `app-pp`, `api-pp`; từ giờ merge `main` là deploy (R7). Đổi S4-1 → S4-6 ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]]; báo Claude "S4 xong".

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/01-cicd-design|01 Thiết kế CI/CD]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/02-command-cheatsheet|Cheatsheet lệnh]]
