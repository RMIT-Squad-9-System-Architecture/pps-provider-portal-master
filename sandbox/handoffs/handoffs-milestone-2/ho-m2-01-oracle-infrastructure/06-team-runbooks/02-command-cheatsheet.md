---
id: HO-M2-01-06-02
tags: [handoffs, milestone-2, deployment, devops, runbook, cheatsheet, ssh, docker, pps]
aliases: [Cheatsheet lệnh M2, Command Cheatsheet M2]
created: 2026-12-15
updated: 2026-12-24
---
# ⌨️ Cheatsheet lệnh SSH, Docker, Tailscale

> [!abstract] TL;DR
> Lệnh copy-paste cho 6 máy PP và phần chung. Lệnh chỉ dùng **alias** `m1` → `m6` và tên Tailscale, không có IP: IP thật nằm trong `.local/` trên máy từng người (cài theo [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup|03 Setup secret cục bộ]]). Dựa trên cheatsheet Tran Dinh Hai gửi Luong Chi Bach ngày 2026-12-15, đã bỏ IP.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/00-index|06 Runbook]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/01-common-context|01 Context chung]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup|03 Setup secret cục bộ]]

> [!warning] Không dán IP vào repo
> Cần IP thì lấy từ `.local/hosts.env` (Git Bash: `source .local/hosts.env`, rồi dùng `$TS_M6`...) hoặc chạy `tailscale ip -4 <tên máy>` trong VM. Hook pre-commit chặn commit có IP public, IP Tailscale, khóa, token.

## 1. Alias

| Gõ | Tên máy | Chạy gì | User |
|---|---|---|---|
| `m1` | `pp-m1-services` | Account, Booking, Search, Catalogue, Rating | người (`bach`, `minh`, `hai`) |
| `m2` | `pp-m2-services` | Account, Booking, Search, Event Notification, PMS Integration | người |
| `m3` | `pp-m3-frontend` | Frontend PP; runner CI `pp-m3-runner` (từ 2026-12-23) | người |
| `m4` | `shared-m4-gateway` | Edge Proxy, Gateway, Eureka, Kafka (chung với CP) | người |
| `m5` | `shared-m5-pms` | Shared PMS | người |
| `m6` | `pp-m6-db` | PostgreSQL, Redis, Elasticsearch | người |
| `m1d`, `m2d`, `m3d` | Máy 1, 2, 3 PP | Thử user CI `deploy` | `deploy` (chỉ người giữ khóa `gha-pps-deploy`) |

SSH đi qua IP public. Service gọi nhau qua IP Tailscale `100.x`.

## 2. SSH và copy file

| Muốn | Lệnh |
|---|---|
| Vào máy | `ssh m1` |
| Chạy một lệnh rồi thoát | `ssh m1 "docker ps"` |
| Copy file lên máy | `scp compose.yaml m1:~/` |
| Copy thư mục lên máy | `scp -r ./deploy m1:~/` |
| Lấy file về | `scp m1:~/app.log .` |
| Thử user CI | `ssh m1d "hostname && docker ps"` |
| Mở DB Máy 6 trên laptop (khi DB đã dựng) | `source .local/hosts.env && ssh -L 5411:$TS_M6:5411 m6`, rồi nối `localhost:5411` |
| Xem alias trỏ đi đâu | `ssh -G m1 \| grep -E "^(hostname\|user\|identityfile) "` |

## 3. Docker

| Muốn | Lệnh |
|---|---|
| Container đang chạy | `docker ps` |
| Cả container đã chết | `docker ps -a` |
| Xem log | `docker logs -f --tail 100 <tên>` |
| CPU, RAM từng container | `docker stats --no-stream` |
| Vào trong container | `docker exec -it <tên> sh` |
| Restart một container | `docker restart <tên>` |
| Vì sao container chết | `docker inspect <tên> --format '{{.State.ExitCode}} OOM={{.State.OOMKilled}}'` |

Chạy trong thư mục có `compose.yaml`:

| Muốn | Lệnh |
|---|---|
| Bật hoặc cập nhật | `docker compose pull && docker compose up -d` |
| Trạng thái | `docker compose ps` |
| Log một service | `docker compose logs -f --tail 100 <service>` |
| Quay về bản cũ (compose dùng `IMAGE_TAG`) | `IMAGE_TAG=<SHA cũ> docker compose up -d` |
| Tắt (giữ dữ liệu) | `docker compose down` |

> [!danger] Đừng chạy `docker compose down -v`
> `-v` xóa luôn volume, mất dữ liệu DB.

## 4. Kiểm tra máy

| Muốn | Lệnh |
|---|---|
| RAM | `free -h` |
| Đĩa | `df -h /` |
| Cổng đang mở trong máy | `sudo ss -ltnp` |
| IP Tailscale của máy này | `tailscale ip -4` |
| Service còn sống | `curl -fsS http://$(tailscale ip -4):<port>/actuator/health` (đường dẫn **TBD**, T2) |
| Dọn image cũ | `docker image prune -f` |

## 5. Mạng

| Muốn | Lệnh (chạy trong VM) |
|---|---|
| 10 máy và IP Tailscale | `tailscale status` |
| IP Tailscale của máy khác | `tailscale ip -4 pp-m6-db` |
| Thử nối tới Máy 4 | `tailscale ping -c 3 shared-m4-gateway` |
| Cổng máy khác có mở không | `timeout 3 bash -c "</dev/tcp/$(tailscale ip -4 pp-m6-db)/5411" && echo mở` |

Chỉ lệnh `tailscale` hiểu tên máy. `curl`, `ping`, JDBC phải dùng IP `100.x`.

## 6. Lỗi hay gặp

| Báo lỗi | Làm gì |
|---|---|
| `Permission denied (publickey)` | Sai khóa hoặc sai user: kiểm tra `IdentityFile`, `User` trong `.local/ssh_config`. Máy 4, 5, 6 thì nhắn anh Ngọc hoặc Luong Chi Bach |
| `Connection timed out` khi SSH | Mạng đang dùng chặn cổng 22: thử 4G |
| `Could not resolve hostname m1` | `~/.ssh/config` thiếu dòng `Include`, xem [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup\|03 §2]] |
| `permission denied ... docker.sock` | `sudo usermod -aG docker $USER`, thoát ra rồi SSH lại |
| `docker: command not found` trên Máy 6 | Máy 6 chưa cài Docker: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/02-machine-6-database\|bach/02]] |
| Không vào được `/home/deploy` | Thư mục riêng của user CI: `sudo ls /home/deploy` |
| Cần mở cổng ra Internet | Máy 1, 2, 3: Tran Dinh Hai. Máy 4, 5, 6: anh Ngọc |

## 6b. Runner CI trên Máy 3 (PLAN-M2-18)

| Muốn | Lệnh |
|---|---|
| Runner có online, đang bận không | `gh api orgs/RMIT-Squad-9-System-Architecture/actions/runners --jq '.runners[]\|"\(.name) \(.status) busy=\(.busy)"'` |
| Trạng thái service trên máy | `ssh m3 'systemctl status "$(sudo cat /opt/actions-runner/.service)" \| head -5'` |
| Log runner | `ssh m3 'sudo journalctl -u "$(sudo cat /opt/actions-runner/.service)" -n 50 --no-pager'` |
| Khởi động lại runner | `ssh m3 "sudo bash -c 'cd /opt/actions-runner && ./svc.sh stop && ./svc.sh start'"` |
| Job đang xếp hàng của một repo | `gh run list -R RMIT-Squad-9-System-Architecture/<repo> --status queued` |
| Một repo về runner GitHub (Máy 3 hỏng) | `gh variable delete PP_RUNNER -R RMIT-Squad-9-System-Architecture/<repo>` (cả 13 repo: [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/09-runbook-switch-runner\|Runbook đổi runner]]) |
| Về lại Máy 3 | `gh variable set PP_RUNNER -R RMIT-Squad-9-System-Architecture/<repo> --body '["self-hosted","Linux","ARM64","pp-m3"]'` |
| Dọn đĩa ngay (không chờ giờ sau) | `ssh m3 'sudo /etc/cron.hourly/pp-runner-prune; df -h / \| tail -1'` |
| Lần dọn gần nhất | `ssh m3 'sudo journalctl -t pp-runner-prune -n 3 --no-pager'` |

## 7. Giữ an toàn

- Publish cổng container vào IP Tailscale của máy (`<IP Tailscale>:8081:8081`, lấy bằng `tailscale ip -4`), không viết `8081:8081`: viết vậy là mở trên mọi IP của máy.
- Máy 4: báo kênh squad trước 30 phút khi đổi; tránh cổng 8180, 9180, 9100, 8089 (CP dùng).

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/05-machine-access-guide|05 Tra cứu máy và cách truy cập]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/01-common-context|01 Context chung]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup|03 Setup secret cục bộ]]
