---
id: PLAN-M2-18-03-06
tags: [planning, milestone-2, cicd, guide, vm, disk, monitoring, pps]
aliases: [Guide R5 Dọn ổ đĩa runner, Rollout R5]
created: 2026-12-23
updated: 2026-12-23
---
# 🧹 Guide R5 - Dọn ổ đĩa và cảnh báo cho Máy 3

> [!abstract] TL;DR
> Runner tự host giữ lại mọi thứ giữa các job: image trung gian, cache build, `~/.m2`, Node và Java tải về. Ổ Máy 3 còn khoảng 17 GB. Bước này thêm một script dọn chạy mỗi ngày, **không xóa image đang dùng hay image để rollback**, và kiểm Datadog có cảnh báo đĩa cho Máy 3.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/05-guide-r4-service-repos|05 Guide R4]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/07-guide-r6-end-to-end|07 Guide R6]]

## Bước 1. Đo trước

```bash
ssh m3
df -h / | tail -1
sudo docker system df
sudo du -sh /home/ghrunner/.m2 /opt/actions-runner/_work 2>/dev/null
```

Ghi ba số này vào tracking R5-1.

## Bước 2. Script dọn hằng ngày

```bash
sudo tee /etc/cron.daily/pp-runner-prune >/dev/null <<'EOF'
#!/bin/bash
# PLAN-M2-18 R5: dọn đồ của runner trên Máy 3. Không xóa image có tag (image đang chạy, image rollback).
set -u
docker image prune -f --filter "until=72h" >/dev/null        # chỉ image không tag (dangling)
docker builder prune -f --filter "until=72h" >/dev/null      # cache build cũ hơn 3 ngày
use=$(df --output=pcent / | tail -1 | tr -dc '0-9')
if [ "$use" -gt 80 ]; then
  rm -rf /home/ghrunner/.m2/repository /opt/actions-runner/_work/_tool   # job sau tự tải lại
  logger -t pp-runner-prune "disk ${use}%: removed maven repo and tool cache"
fi
EOF
sudo chmod 755 /etc/cron.daily/pp-runner-prune
sudo /etc/cron.daily/pp-runner-prune && df -h / | tail -1
```

**Kiểm:**
1. Lệnh cuối chạy không lỗi; `df` không tăng.
2. `sudo docker ps` vẫn đủ container như trước (script không đụng container).
3. `sudo run-parts --test /etc/cron.daily` có `pp-runner-prune` trong danh sách.

> [!warning] Không dùng `docker system prune -a`
> Lệnh đó xóa cả image có tag mà không container nào đang dùng, trong đó có image cũ của provider-client mà `remote-deploy.sh` cần khi rollback. Script trên chỉ xóa image không tag.

## Bước 3. Cảnh báo đĩa trên Datadog

1. Datadog → **Monitors** → **Manage Monitors**, tìm monitor đĩa đã tạo ở PLAN-M2-07 S7.
2. Nếu monitor đó đã gồm mọi host hoặc có `host:pp-m3-frontend`: xong.
3. Nếu chưa: **New Monitor** → **Metric** → `system.disk.in_use`, from `host:pp-m3-frontend`, `device:/dev/mapper/ocivolume-root`, **Alert** > `0.85`, **Warning** > `0.8`, tên `PP Máy 3 disk (runner)`, gửi về kênh cảnh báo đang dùng.

**Kiểm:** monitor ở trạng thái **OK** và đúng host Máy 3. Ghi link monitor vào tracking R5-3.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/09-guide-s7-datadog|PLAN-M2-07 Guide S7 Datadog]]
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/05-technical-debt|Technical Debt]]
