---
id: HO-M2-01-06-BACH-02
tags: [handoffs, milestone-2, deployment, database, runbook, pps]
aliases: [Máy 6 PP runbook, pp-m6-db runbook]
created: 2026-12-15
updated: 2026-12-27
---
# 🗄️ Dựng Máy 6 PP `pp-m6-db` (Luong Chi Bach)

> [!abstract] TL;DR
> Máy 6 là kho dữ liệu của PP: 15 PostgreSQL, 4 Redis, 1 Elasticsearch, chỉ nhận kết nối qua Tailscale, TLS ký bằng CA nội bộ PP. Dựng tay một lần, không qua CI. Không cần chờ chốt cột: chỉ tạo DB rỗng và user, bảng do Flyway của từng service tạo.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/00-index|bach/]] · ← [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/01-cicd-pipeline|01 CI/CD]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/03-machine-4-shared|03 Máy 4]]

## 1. Máy

| Mục | Giá trị |
|---|---|
| Tài khoản | Ngọc B |
| Cấu hình | 2 OCPU ARM, 12 GB, Oracle Linux 9.8 |
| Đĩa | `/` 30 GB, trống khoảng 20 GB (2026-12-15) |
| Docker | Chưa cài |
| User | `bachluong`, `hai`, `minh` (đều sudo) |
| IP | Tailscale: `tailscale status`; public: hỏi Tran Dinh Hai hoặc anh Ngọc |

## 2. Các bước

| # | Bước | Ghi chú | Trạng thái |
|---|---|---|---|
| 1 | Cấp sudo `hai`, `minh` nếu cần (`/etc/sudoers.d/91-hai`, `93-minh`, `visudo -cf`) | T8 | ✅ 2026-12-27 |
| 2 | Cài Docker và Compose từ `download.docker.com` (`dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo`, `dnf install docker-ce docker-ce-cli containerd.io docker-compose-plugin`, `systemctl enable --now docker`), thêm user vào nhóm `docker` | Giống 4 máy tài khoản Hải | ✅ 2026-12-15 |
| 3 | `lsblk`; nếu boot volume lớn hơn 30 GB thì `sudo /usr/libexec/oci-growfs -y` | Image và dữ liệu cần chỗ | ✅ 2026-12-15 |
| 4 | Tường lửa: `tailscale0` ở zone `trusted`, `41641/udp` mở; không mở cổng DB ra ngoài | `firewall-cmd --get-active-zones` | ✅ 2026-12-15 |
| 5 | Ký chứng chỉ cho Máy 6 ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/04-internal-ca\|04 CA]]), SAN có IP Tailscale của Máy 6; copy cert, key, CA cert lên máy (ví dụ `/opt/pps/m6/tls/`) | Key PostgreSQL quyền `600`, chủ là uid postgres trong image (thường 999, kiểm lại) | ✅ 2026-12-15 |
| 6 | 15 PostgreSQL: mỗi datasource [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05 §2.1]] một container và một volume, cổng `5411` → `5425` publish vào IP Tailscale, `ssl=on`, giới hạn RAM theo D05 | Image `postgres:17.12`, `redis:7.4.12-alpine` (cả hai có arm64) | ✅ 2026-12-15 |
| 7 | 4 Redis TLS và ACL user (`ACCOUNT_ROUTING`, `SEARCH_CACHE`, `BOOKING_ROUTING`, Token Revocation), cổng `6381` → `6384`, `--port 0 --tls-port ...` | | ✅ 2026-12-15 |
| 8 | Elasticsearch 1 node, security và TLS HTTP, heap khoảng 1 GB, cổng `9200`; `vm.max_map_count=262144` ghi vào `/etc/sysctl.d/` | `elasticsearch:9.3.3` | ✅ 2026-12-15 |
| 9 | Mật khẩu sinh ngẫu nhiên, ghi env pool (mục bí mật) | Không ghi repo | ✅ 2026-12-15 |
| 10 | Backup hằng ngày theo D15 V1: `pg_dump` từng DB lên bucket R2 `pp-db-backups` (biến `PP_BACKUP_R2_*`) | Luong Chi Bach (tài khoản R2, token `pp-m6-backup` chỉ quyền bucket này) | ✅ 2026-12-16: `pg-backup` 02:00, giữ 14 ngày trên máy (pps-deploy PR #6); `pg-backup-upload` sync lên R2 mỗi giờ, `rclone check` 15/15 khớp |
| 11 | Kiểm từ `pp-m1-services`: `psql "... sslmode=verify-full sslrootcert=<CA cert>"`, `redis-cli --tls --cacert ...`, `curl --cacert ... https://<IP Tailscale Máy 6>:9200` | Phải qua `verify-full` | ✅ 2026-12-15 |
| 12 | Điền env pool STT 20, 24, 25 (URL, user, mật khẩu), đổi trạng thái | Dạng URL ghi sẵn trong cột Ghi chú | ✅ 2026-12-16 |

## 3. Không làm ở máy này

- Không tạo bảng hay cột bằng tay: Flyway của service tạo (R5: migration chỉ thêm).
- Không mở cổng DB ra Internet, không publish `0.0.0.0`.
- Không để khóa CA trên máy.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage Strategy]]
- [[technical-documents/devops/00-index|DevOps registry (`PP_BACKUP_R2_*`, `PP_DB_*`)]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/01-common-context|Context chung]]
