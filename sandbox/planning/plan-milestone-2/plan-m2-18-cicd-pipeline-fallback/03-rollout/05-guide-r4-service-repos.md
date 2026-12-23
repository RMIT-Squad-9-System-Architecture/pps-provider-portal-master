---
id: PLAN-M2-18-03-05
tags: [planning, milestone-2, cicd, guide, github-actions, pps]
aliases: [Guide R4 Repo service lên runner, Rollout R4]
created: 2026-12-23
updated: 2026-12-24
---
# 🧩 Guide R4 - 12 repo còn lại lên runner

> [!abstract] TL;DR
> Làm `pps-account-service` trước một mình, vì repo này có cả Testcontainers lẫn rolling hai máy, và đang có **một lỗi test thật** cần tách khỏi lỗi runner. Xanh rồi mới làm 11 repo còn lại, mỗi repo một PR. Trước khi merge một PR, xem `main` của repo đó đã có những gì chưa được deploy, vì merge này sẽ deploy luôn cả các thay đổi lọt vào trong lúc CI bị chặn.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/04-guide-r3-pps-deploy|04 Guide R3]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/06-guide-r5-disk-alert|06 Guide R5]]

**Cần trước:** R3 xong (`deploy.yml` đã chạy trên Máy 3).

## Thay đổi trong mỗi repo (Claude viết)

| Repo | Job đổi `runs-on` | QEMU | Tốc độ (D10, D11) |
|---|---|---|---|
| 9 repo service Java, `pms-service` | `verify`, `docker`, `publish` | `if: runner.arch != 'ARM64'` ở cả `docker` và `publish` | buildx driver `docker` và không `type=gha` khi self-hosted; job `docker` của PR chỉ build khi đổi input của image |
| `pps-provider-client` | `build`, `docker`, `publish` | như trên | như trên |
| `pps-security-lib` | `ci.yml`, `publish.yml` (một job mỗi file) | không có | không build image |

> [!note] D10, D11 thêm giữa R4 (2026-12-23)
> Bản đầu của R4 chỉ đổi `runs-on`. Lúc chạy, job build image trên Máy 3 mất khoảng 7 phút, trong đó khoảng 5 phút là upload cache lên GitHub. Luong Chi Bach chọn sửa ngay trên các PR còn mở: commit thứ hai trong mỗi PR. `pps-account-service` (đã merge trước đó) và `pps-security-lib` (không build image) không có commit này; Account được sửa bằng một PR nhỏ sau R4.

Nhánh `chore/self-hosted-runner`, PR theo template, mô tả link PLAN-M2-18. Không đổi gì khác (không nâng phiên bản action trong cùng PR).

## Bước 1. `pps-account-service`

```bash
ORG=RMIT-Squad-9-System-Architecture
gh variable set PP_RUNNER -R $ORG/pps-account-service --body '["self-hosted","Linux","ARM64","pp-m3"]'
```

Claude mở PR. Theo dõi:

```bash
R=pps-account-service
RUN=$(gh run list -R $ORG/$R --branch chore/self-hosted-runner --limit 1 --json databaseId --jq '.[0].databaseId')
gh run watch $RUN -R $ORG/$R
gh api repos/$ORG/$R/actions/runs/$RUN/jobs --jq '.jobs[]|"\(.name)\t\(.runner_name)\t\(.conclusion)\t\(.started_at)\t\(.completed_at)"'
```

**Kiểm:**
1. `verify`, `docker` chạy trên `pp-m3-runner`.
2. Nếu `verify` lỗi: so tên test lỗi với run 51247374053 (`gh run view 51247374053 -R $ORG/$R --log-failed | tail -50`). **Cùng test** thì đó là lỗi code có sẵn: báo người làm Account, không phải lỗi runner; PR runner vẫn merge được sau khi lỗi code được sửa. **Lỗi khác** (Docker socket, thiếu image ARM64, hết RAM): Claude xem log, sửa trong PR.
3. Trong lúc `verify` chạy: `ssh m3 'free -m | sed -n 2p; uptime'`, ghi RAM thấp nhất vào tracking R4-1.

## Bước 2. Xem `main` có gì chưa deploy, rồi merge `pps-account-service`

```bash
gh api repos/$ORG/$R/commits --jq '.[0:10][]|"\(.sha[0:7])\t\(.commit.author.date)\t\(.commit.message|split("\n")[0])"'
ssh m1 'docker ps --format "{{.Image}}" | grep account'
```

So `sha-xxxxxxx` đang chạy trên Máy 1 với các commit trên `main`. Các commit mới hơn tag đang chạy sẽ cùng lên máy khi merge. Nếu có commit chưa ai test: báo người làm repo trước khi merge.

Merge PR. CI `main` chạy `verify` → `publish` (đẩy GHCR, dispatch) → `deploy.yml` deploy Máy 1 rồi Máy 2, tất cả trên Máy 3.

**Kiểm:**

```bash
gh run list -R $ORG/$R --branch main --limit 1
gh run list -R $ORG/pps-deploy --workflow deploy.yml --limit 1
curl -s https://api-pp.roomscanner.me/actuator/health | head -c 200; echo
```

Cả hai run `success`; trong run deploy, `deploy first machine` (Máy 1) xong trước `deploy second machine` (Máy 2); health trả `UP`.

## Bước 3. 11 repo còn lại

Đặt biến cho cả 11 repo:

```bash
for r in pps-provider-client pps-discovery-service pps-gateway-service pps-catalogue-service \
         pps-search-service pps-booking-service pps-rating-service pps-event-notification-service \
         pps-pms-integration-service pps-security-lib pms-service; do
  gh variable set PP_RUNNER -R $ORG/$r --body '["self-hosted","Linux","ARM64","pp-m3"]' && echo "ok $r"
done
```

Claude mở 11 PR. Vì chỉ có một runner, các job sẽ **xếp hàng**; cả loạt có thể mất 1 → 2 giờ. Merge theo thứ tự, làm lại Bước 2 cho từng repo:

1. `pps-security-lib` (thư viện các service khác dùng)
2. `pps-discovery-service`, `pps-gateway-service` (Máy 4)
3. `pps-catalogue-service`, `pps-search-service`, `pps-booking-service`, `pps-rating-service`, `pps-event-notification-service`, `pps-pms-integration-service`
4. `pps-provider-client` (deploy lên chính Máy 3)
5. `pms-service`: PR chỉ chạy CI; deploy PMS vẫn chỉ khi đẩy tag `pms-v*` (R6 của PLAN-M2-07)

**Kiểm R4 xong:**

```bash
for r in $REPOS; do
  printf '%-34s %s\n' $r "$(gh api "repos/$ORG/$r/actions/runs?branch=main&per_page=1" --jq '.workflow_runs[0]|"\(.conclusion) \(.html_url)"')"
done
```

Mọi repo có run `main` mới nhất `success`. Ghi link vào tracking R4-3.

## Kết quả chạy 2026-12-23 → 2026-12-24

| Điều gặp | Cách xử lý |
|---|---|
| Bước `publish` gọi `gh api`, Máy 3 không có `gh` | Cài `gh` từ kho RPM chính thức (Guide R1 Bước 1 đã thêm) |
| `search` đỏ ở `contextLoads`: Elasticsearch chiếm nửa RAM máy, không khởi động kịp trên 1 lõi | Sửa `TestcontainersConfiguration` trong PR: `ES_JAVA_OPTS=-Xms512m -Xmx512m`, `withStartupTimeout(4 phút)`. Báo người làm Search |
| Build image trên Máy 3 mất khoảng 7 phút, 75% là upload cache lên GitHub | D10, D11; đo lại trên `discovery`: PR CI 82 s, build và push 131 s, deploy 41 s |
| Runner nhận job không theo thứ tự mở PR | Script merge chờ từng repo theo thứ tự; không ảnh hưởng kết quả |
| Ổ Máy 3 từ 43% lên 80% sau 13 repo | Làm R5 (cron dọn) ngay sau R4 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/01-problem-and-design#1. Bằng chứng hết quota (đo 2026-12-23)|Lỗi test có sẵn của Account]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/01-init-summary#2. Danh sách repo và port|Danh sách repo và máy]]
