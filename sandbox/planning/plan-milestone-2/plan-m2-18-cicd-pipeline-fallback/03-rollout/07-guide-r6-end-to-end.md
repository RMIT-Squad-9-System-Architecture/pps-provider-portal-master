---
id: PLAN-M2-18-03-07
tags: [planning, milestone-2, cicd, guide, testing, pps]
aliases: [Guide R6 Kiểm đầu cuối runner, Rollout R6]
created: 2026-12-23
updated: 2026-12-24
---
# ✅ Guide R6 - Kiểm đầu cuối

> [!abstract] TL;DR
> Năm phép thử trên pipeline thật: (1) một thay đổi nhỏ ở frontend đi hết đường merge → GHCR → deploy Máy 3; (2) service hai máy deploy đúng thứ tự Máy 1 rồi Máy 2; (3) rollback về tag cũ rồi về lại; (4) tắt runner thì job chờ, bật lại thì job chạy; (5) đo thời gian job và RAM Máy 3. Claude ghi số liệu vào tracking; số liệu này cũng là bằng chứng cho report.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/06-guide-r5-disk-alert|06 Guide R5]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/08-guide-r7-docs-handoff|08 Guide R7]]

```bash
ORG=RMIT-Squad-9-System-Architecture
jobs_of() { gh api "repos/$ORG/$1/actions/runs/$2/jobs" --jq '.jobs[]|"\(.name)\t\(.runner_name)\t\(.conclusion)\t\(.started_at)\t\(.completed_at)"'; }
```

## Phép thử 1. Frontend đi hết đường

1. Claude mở PR nhỏ ở `pps-provider-client` (ví dụ sửa một dòng README). Bạn merge.
2. Theo dõi:

```bash
RUN=$(gh run list -R $ORG/pps-provider-client --branch main --limit 1 --json databaseId --jq '.[0].databaseId')
gh run watch $RUN -R $ORG/pps-provider-client; jobs_of pps-provider-client $RUN
sleep 20
DEP=$(gh run list -R $ORG/pps-deploy --workflow deploy.yml --limit 1 --json databaseId --jq '.[0].databaseId')
gh run watch $DEP -R $ORG/pps-deploy; jobs_of pps-deploy $DEP
ssh m3 'docker ps --format "{{.Image}}" | grep provider-client'
```

**Kiểm:** image trên Máy 3 có tag `sha-` bằng 7 ký tự đầu của commit merge; `https://app-pp.roomscanner.me` mở được.

## Phép thử 2. Service hai máy đúng thứ tự

Dùng run deploy của `pps-account-service` ở R4 Bước 2 (hoặc merge thêm một thay đổi nhỏ):

```bash
DEP=<id run deploy của account>; jobs_of pps-deploy $DEP
```

**Kiểm:** `completed_at` của `deploy first machine` sớm hơn `started_at` của `deploy second machine`; cả hai `success`.

## Phép thử 3. Rollback

```bash
gh api "orgs/$ORG/packages/container/pps-account-service/versions?per_page=3" \
  --jq '.[]|"\(.metadata.container.tags|join(","))\t\(.created_at)"'
gh workflow run deploy.yml -R $ORG/pps-deploy -f service=account -f tag=<tag cũ hơn>
# chờ xanh, kiểm, rồi về lại tag mới nhất
gh workflow run deploy.yml -R $ORG/pps-deploy -f service=account -f tag=<tag mới nhất>
```

**Kiểm:** sau lần đầu, `ssh m1 'docker ps --format "{{.Image}}" | grep account'` ra tag cũ; sau lần hai ra tag mới; health `UP` sau mỗi lần.

## Phép thử 4. Runner tắt rồi bật

```bash
ssh m3 "sudo bash -c 'cd /opt/actions-runner && ./svc.sh stop'"
gh workflow run deploy.yml -R $ORG/pps-deploy -f service=provider-client -f tag=<tag đang chạy>
sleep 30; gh run list -R $ORG/pps-deploy --workflow deploy.yml --limit 1
ssh m3 "sudo bash -c 'cd /opt/actions-runner && ./svc.sh start'"
sleep 60; gh run list -R $ORG/pps-deploy --workflow deploy.yml --limit 1
```

**Kiểm:** lúc runner tắt, run ở trạng thái `queued` (không lỗi); bật lại thì run chạy tiếp và `success`. Đây là hành vi Runbook dựa vào khi Máy 3 khởi động lại.

## Phép thử 5. Thời gian và tài nguyên

1. Lấy thời gian job trên Máy 3 từ các lệnh `jobs_of` ở trên.
2. Lấy thời gian job cùng loại trên runner GitHub trước ngày 2026-12-23 để so:

```bash
gh api "repos/$ORG/pps-account-service/actions/runs?branch=main&status=success&per_page=5" \
  --jq '.workflow_runs[]|"\(.id)\t\(.created_at)"'
# chọn một run cũ, chạy jobs_of pps-account-service <id>
```

3. Trong lúc một job `verify` chạy: `ssh m3 'free -m | sed -n 2p; uptime'` hai, ba lần.

**Kiểm:** ghi vào tracking R6-5: thời gian `verify`, `publish`, deploy trên Máy 3 so với runner GitHub; RAM `available` thấp nhất của Máy 3. RAM dưới 800 MB thì hạ giới hạn theo PQ-1804 (`MemoryMax=2G`, `MaxRAMPercentage=15`). Mở `https://app-pp.roomscanner.me` trong lúc build: trang chậm thấy rõ thì báo để xem lại.

**R6 xong:** năm phép thử đạt, số liệu đã ghi.

> [!success] Kết quả 2026-12-24
> Năm phép thử đạt (tracking R6-1 → R6-5). Phép 1 dùng merge thật của `pps-provider-client` ở R4 thay vì PR README riêng. Phép 3 không đọc danh sách tag bằng API (cần scope `read:packages`); dùng hai tag Account đã biết từ R4.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/09-runbook-switch-runner|Runbook]]
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/04-plan-status-tracking|Plan Status Tracking]]
