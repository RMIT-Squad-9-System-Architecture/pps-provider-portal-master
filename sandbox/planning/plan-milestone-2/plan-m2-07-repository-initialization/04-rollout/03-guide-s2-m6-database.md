---
id: PLAN-M2-07-04-03
tags: [planning, milestone-2, deployment, guide, database, postgresql, redis, elasticsearch, pps]
aliases: [Guide S2 Máy 6, Rollout S2]
created: 2026-12-15
updated: 2026-12-15
---
# 🗄️ Guide S2 - Máy 6 PP (`pp-m6-db`): database, cache, search

> [!abstract] TL;DR
> Dựng tay một lần: Docker, tường lửa, chứng chỉ TLS ký bằng CA nội bộ, 15 PostgreSQL (cổng 5411 → 5425), 4 Redis TLS (6381 → 6384), Elasticsearch (9200), tất cả chỉ nghe trên IP Tailscale. Bảng do Flyway của service tạo, không tạo tay (R5). Cần S0 xong và PR `pps-deploy` của S1 đã merge (có `machines/m6/`, `scripts/`). Phần backup làm khi có tài khoản R2 (T7).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/02-guide-s0-prepare|02 S0]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/04-guide-s3-m4-shared|04 Máy 4]]

> [!info] Cách đọc
> Lệnh có `ssh m6 '...'` chạy từ laptop (Git Bash, ở `codebase/pps-deploy`). Lệnh trong khối **Trên m6** chạy sau khi `ssh m6`. Mỗi bước có **Kiểm**.

> [!info] User SSH Máy 4, 5, 6 (kiểm 2026-12-15)
> Ba máy tài khoản anh Ngọc dùng user **`bachluong`** (không phải `bach` như Máy 1, 2, 3): sudo không hỏi mật khẩu, **chưa** thuộc nhóm `docker` (dùng `sudo docker` hoặc thêm nhóm ở bước Docker). Alias `m4`, `m5`, `m6` đã đặt `User bachluong` trong `.local/ssh_config`.

## Bước 1. Xem máy

```bash
ssh m6 'head -2 /etc/os-release; nproc; free -h | head -2; df -h /; lsblk | head'
```

**Kiểm:** Oracle Linux 9, 2 CPU, khoảng 12 GB RAM. Nếu `lsblk` thấy đĩa lớn hơn `/` (30 GB) thì: `ssh m6 'sudo /usr/libexec/oci-growfs -y && df -h /'`.

## Bước 2. Cài Docker

Trên m6:

```bash
sudo dnf -y install dnf-plugins-core
sudo dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
sudo dnf -y install docker-ce docker-ce-cli containerd.io docker-compose-plugin
sudo systemctl enable --now docker
sudo usermod -aG docker $(id -un)
exit
```

Nếu `dnf` báo xung đột với `runc` hoặc `podman`: chạy lại lệnh cài với `--allowerasing`.

**Kiểm** (SSH lại để nhận nhóm mới): `ssh m6 'docker version --format {{.Server.Arch}}; docker compose version; docker info --format "{{.SecurityOptions}}"'` ra `arm64`, `Docker Compose version v2...`/`v5...`, và **không** có `name=selinux` (Docker không bật SELinux cho container nên thư mục `tls`, `init` gắn vào đọc được; nếu có thì báo Claude thêm `:z`).

## Bước 3. Tường lửa và kernel

Trên m6:

```bash
sudo firewall-cmd --permanent --zone=trusted --add-interface=tailscale0
sudo firewall-cmd --permanent --add-port=41641/udp
sudo firewall-cmd --reload
echo 'vm.max_map_count=262144' | sudo tee /etc/sysctl.d/99-elasticsearch.conf
# Docker có thể khởi động trước khi Tailscale có IP (sau reboot): cho phép bind trước IP đó
echo 'net.ipv4.ip_nonlocal_bind=1' | sudo tee /etc/sysctl.d/98-nonlocal-bind.conf
sudo sysctl --system | grep -E 'max_map_count|ip_nonlocal_bind'
sudo install -d -o $(id -un) -g $(id -gn) /opt/pps/m6
```

**Kiểm:** `sudo firewall-cmd --get-active-zones` có `trusted` chứa `tailscale0`; `sysctl vm.max_map_count net.ipv4.ip_nonlocal_bind` ra `262144` và `1`. Không mở cổng DB nào ở zone `public`.

## Bước 4. Chứng chỉ TLS (trên laptop)

Khóa CA chỉ nằm trên laptop ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/04-internal-ca|04 CA]]). Ở `codebase/pps-deploy`:

```bash
TS_M6=$(ssh m6 'tailscale ip -4')
scripts/sign-cert.sh pp-m6-db "$TS_M6"     # ra .secrets/tls/pp-m6-db.crt, .key, ca.crt
# Chỉ chép 3 file của Máy 6 (thư mục .secrets/tls còn chứa khóa máy khác), khóa để quyền 600
ssh m6 'install -d -m 700 /opt/pps/m6/tls'
scp .secrets/tls/pp-m6-db.crt .secrets/tls/pp-m6-db.key .secrets/tls/ca.crt m6:/opt/pps/m6/tls/
ssh m6 'chmod 600 /opt/pps/m6/tls/pp-m6-db.key'
```

**Kiểm:** `openssl verify -CAfile .secrets/tls/ca.crt .secrets/tls/pp-m6-db.crt` ra `OK`; `openssl x509 -in .secrets/tls/pp-m6-db.crt -noout -ext subjectAltName` có IP Tailscale của Máy 6.

## Bước 5. Mật khẩu và file `.env`

```bash
scripts/gen-secrets.sh m6        # ra .secrets/m6.env: mật khẩu ngẫu nhiên cho 15 user DB, Redis, ES, user chỉ đọc
scripts/build-env.sh m6          # ra .secrets/env-m6; lần đầu báo thiếu HOST_TS_IP (exit 3)
# Điền IP mà không mở file (cùng shell với bước 4, đã có TS_M6):
sed -i "s/^HOST_TS_IP=.*/HOST_TS_IP=$TS_M6/" .secrets/env-m6 && scripts/build-env.sh m6   # ra "complete"
scp .secrets/env-m6 m6:/opt/pps/m6/.env
ssh m6 'chmod 600 /opt/pps/m6/.env'
scp -r machines/m6/compose.yaml machines/m6/init m6:/opt/pps/m6/
```

Chép từng dòng của `.secrets/m6.env` vào env pool (mục bí mật), STT 20, 24, 25. Không dán vào chat.

**Kiểm:** `ssh m6 'cd /opt/pps/m6 && docker compose config --quiet && echo valid'` ra `valid`.

## Bước 6. Bật từng nhóm, theo dõi RAM

Trên m6, `cd /opt/pps/m6`:

| Lượt | Lệnh | Kiểm |
|---|---|---|
| a | `docker compose up -d pg-account-vn` | `docker compose ps` ra `healthy` sau khoảng 30 giây; `docker compose logs pg-account-vn \| tail` không có `FATAL` |
| b | `docker compose up -d` (cả 15 PostgreSQL, 4 Redis, ES; có thể chờ tới 6 phút vì `es-init` đợi ES) | `docker compose ps -a --format 'table {{.Name}}\t{{.State}}\t{{.Health}}'`: 20 dòng `healthy`, `tls-init` và `es-init` `exited` (mã 0); `docker compose logs es-init` có 4 dòng `ok _security/...` |
| c | `free -h; docker stats --no-stream --format '{{.Name}} {{.MemUsage}}'` | Còn trống ít nhất 2 GB; ES dưới 1,5 GB |
| d | Lệnh ở khối dưới bảng | Mọi cổng nghe trên IP `100.x`, **không** `0.0.0.0` hay `[::]` |

Lượt d (gõ nguyên văn):

```bash
sudo ss -ltnp | grep -E ':54(1[1-9]|2[0-5])|:638[1-4]|:9200'
```

Lỗi hay gặp:
- PostgreSQL báo `private key file has group or world access` hoặc không đọc được `server.key`: chạy `docker compose up tls-init`. Lần khởi động đầu đã hỏng thì volume dữ liệu chỉ tạo dở (không có database, không có `pp_readonly`), phải xóa rồi bật lại: `docker compose rm -sf <service> && docker volume rm pps-m6_<service>-data && docker compose up -d <service>`.
- ES thoát mã 78 hoặc báo `max virtual memory areas`: bước 3 chưa áp dụng.
- ES báo `AccessDeniedException certs/...`: chạy lại `docker compose up tls-init`.

## Bước 7. Kiểm từ Máy 1 qua Tailscale

```bash
scripts/check-m6.sh m1     # chạy từ laptop; dùng .secrets/env-m6, chạy client trong container tạm trên m1
```

**Kiểm:** 15 dòng `OK pg <cổng> <database> verify-full`, 4 dòng `OK redis <cổng> tls`, 1 dòng `OK es 9200 green|yellow`. Dòng `FAIL` nào thì gửi Claude dòng đó.

## Bước 8. Cập nhật

- Env pool: STT 20, 24, 25 đổi trạng thái `Đã điền`.
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/02-machine-6-database|Runbook Máy 6]]: bước 2 → 9, 11, 12 ✅ kèm ngày.
- Đổi S2-1 → S2-8 ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]]; báo Claude "S2 xong".

## Bước 8: backup hằng ngày (W8, S2-9)

`pps-deploy` PR #6 thêm 2 service vào `machines/m6/`:
- `pg-backup`: `pg_dump -Fc` 15 database lúc 02:00 giờ Việt Nam, kiểm từng file bằng `pg_restore --list`, giữ 14 ngày trong volume `pg-backup-data`.
- `pg-backup-upload`: đẩy volume đó lên R2 (`PP_BACKUP_R2_BUCKET/m6/`) mỗi giờ. Biến R2 để trống thì đứng chờ, backup chỉ nằm trên Máy 6.

```bash
scp machines/m6/compose.yaml m6:/opt/pps/m6/ && scp -r machines/m6/backup m6:/opt/pps/m6/
bash scripts/build-env.sh m6 && scp .secrets/env-m6 m6:/opt/pps/m6/.env
ssh m6 'cd /opt/pps/m6 && docker compose up -d pg-backup pg-backup-upload && docker compose exec -T pg-backup bash /backup/backup.sh once'
```

**Kiểm:** dòng cuối in `15 ok, 0 failed`. Thử khôi phục một file vào container tạm `postgres:17.12` bằng `pg_restore --no-owner`.

**Khi có tài khoản R2 (T7):** điền `R2_ENDPOINT`, `PP_BACKUP_R2_ACCESS_KEY_ID`, `PP_BACKUP_R2_SECRET_ACCESS_KEY` vào `.secrets/m6.env`, chạy lại `build-env.sh m6`, chép `.env`, rồi `docker compose up -d pg-backup-upload`. Kiểm: log in dòng `Transferred`, R2 có thư mục `m6/<ngày>/` 15 file.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/02-machine-6-database|Runbook Máy 6]]
- [[technical-documents/devops/00-index|DevOps registry (`PP_DB_*`, `PP_REDIS_*`, `PP_SEARCH_ES_*`)]]
