---
id: PLAN-M2-18-03-06
tags: [planning, milestone-2, cicd, guide, vm, disk, monitoring, pps]
aliases: [Guide R5 Dọn ổ đĩa runner, Rollout R5]
created: 2026-12-23
updated: 2026-12-24
---
# 🧹 Guide R5 - Dọn ổ đĩa và cảnh báo cho Máy 3

> [!abstract] TL;DR
> Runner tự host giữ lại mọi thứ giữa các job: image trung gian, cache build, `~/.m2`, Node và Java tải về. Ổ Máy 3 còn khoảng 17 GB lúc viết plan, lên 80% sau R4. Bước này thêm một script dọn chạy **mỗi giờ**, **không xóa image đang dùng hay image để rollback**, và kiểm Datadog có cảnh báo đĩa cho Máy 3 (dùng monitor có sẵn).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/05-guide-r4-service-repos|05 Guide R4]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/07-guide-r6-end-to-end|07 Guide R6]]

## Bước 1. Đo trước

```bash
ssh m3
df -h / | tail -1
sudo docker system df
sudo du -sh /home/ghrunner/.m2 /opt/actions-runner/_work 2>/dev/null
```

Ghi ba số này vào tracking R5-1.

## Bước 2. Script dọn mỗi giờ

```bash
sudo tee /etc/cron.hourly/pp-runner-prune >/dev/null <<'EOF'
#!/bin/bash
# PLAN-M2-18 R5: clean what the CI runner leaves on Machine 3 (pp-m3-runner). Runs every hour.
# Never touches running containers, never uses "system prune -a".
# Keeps every pps-provider-client image: remote-deploy.sh on this machine rolls back to them.
set -u
# A job is running (it may be building or pushing an image): skip this hour, run next hour
if pgrep -f "Runner.Worker" >/dev/null; then
  logger -t pp-runner-prune "job running, skipped"; exit 0
fi
# 1. untagged (dangling) images
docker image prune -f >/dev/null
# 2. service images built here by "publish" (D10): already in GHCR, not run on this machine.
#    docker rmi refuses an image a container uses, so a running one is never removed.
docker images --format "{{.Repository}}:{{.Tag}}" "ghcr.io/rmit-squad-9-system-architecture/*" \
  | grep -v "/pps-provider-client:" | while read -r img; do
    docker rmi "$img" >/dev/null 2>&1
  done
# 3. build cache: keep at most the newest 4 GB
docker builder prune -f --reserved-space 4GB >/dev/null 2>&1 || docker builder prune -f --keep-storage 4GB >/dev/null
# 4. still above 75%: drop the Maven repo and tool cache (the next job downloads them again)
use=$(df --output=pcent / | tail -1 | tr -dc "0-9")
if [ "$use" -gt 75 ]; then
  rm -rf /home/ghrunner/.m2/repository /opt/actions-runner/_work/_tool
  logger -t pp-runner-prune "disk ${use}%: removed maven repo and tool cache"
fi
logger -t pp-runner-prune "done, disk $(df --output=pcent / | tail -1 | tr -d " ")"
EOF
sudo chmod 755 /etc/cron.hourly/pp-runner-prune
bash -n /etc/cron.hourly/pp-runner-prune && sudo /etc/cron.hourly/pp-runner-prune && df -h / | tail -1
sudo journalctl -t pp-runner-prune -n 2 --no-pager
```

> [!note] Khác bản đầu của plan (chốt 2026-12-24, Luong Chi Bach)
> - Chạy **mỗi giờ** (`/etc/cron.hourly`, phút :01), không phải mỗi ngày: bản mỗi ngày chạy khoảng 10:05 → 10:50 giờ Việt Nam và chỉ xóa đồ cũ hơn 3 ngày, một ngày merge nhiều có thể đầy ổ trước lần dọn sau (R4 làm ổ tăng 11 GB trong một tối).
> - Đang có job chạy (`Runner.Worker`) thì bỏ qua giờ đó, để không xóa image đang push.
> - Image service do `publish` để lại (D10) xóa ngay khi không có container dùng: chúng đã ở GHCR, Máy 1, 2, 4 rollback bằng image kéo từ GHCR. Giữ mọi image `pps-provider-client` (rollback của chính Máy 3).
> - Cache build luôn giữ tối đa 4 GB. Ngưỡng xóa `.m2` 75%.

**Kiểm:**
1. Lệnh chạy không lỗi; `df` không tăng; journal có dòng `done, disk xx%`.
2. `sudo docker ps` vẫn đủ container như trước (script không đụng container).
3. `sudo run-parts --test /etc/cron.hourly` có `pp-runner-prune`; `/etc/cron.daily` không còn bản cũ.

> [!warning] Không dùng `docker system prune -a`
> Lệnh đó xóa cả image có tag mà không container nào đang dùng, trong đó có image cũ của provider-client mà `remote-deploy.sh` cần khi rollback. Script trên chỉ xóa image không tag.

## Bước 3. Cảnh báo đĩa trên Datadog

Không tạo monitor mới: monitor 3 của PLAN-M2-07 S7 (`max:system.disk.in_use{env:main} by {host}`, Warning `0.75`, Alert `0.85`, tên `[PPS] {{host.name}} đĩa gần đầy`) áp cho mọi máy có tag `env:main`, gồm Máy 3. Chỉ kiểm agent Máy 3 có tag và check `disk`:

```bash
ssh m3 'docker exec datadog-agent printenv DD_TAGS; docker exec datadog-agent agent status | grep -A3 -E "^    disk$"'
```

**Kiểm:** `DD_TAGS` có `env:main`; check `disk` `[OK]`. (Kiểm 2026-12-24: đúng cả hai.)

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/09-guide-s7-datadog|PLAN-M2-07 Guide S7 Datadog]]
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/05-technical-debt|Technical Debt]]
