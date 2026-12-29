---
id: PLAN-M2-07-05
tags: [planning, milestone-2, status-tracking, deployment, cicd, pps]
aliases: [PLAN-M2-07 Status Tracking, Plan Status Tracking M2-07]
created: 2026-12-15
updated: 2026-12-25
---
# ✅ PLAN-M2-07 - Plan Status Tracking

> [!abstract] Tóm tắt
> **Nơi duy nhất** ghi trạng thái từng mục của PLAN-M2-07: phần khởi tạo repo còn sót, các bước rollout S0 → S13 (mỗi bước trong guide một dòng; S9 → S13 thêm 2026-12-18) và PQ. Guide và note khác không giữ cột trạng thái riêng mà trỏ về đây. Làm xong một mục: đổi trạng thái, ghi ngày và bằng chứng (link PR, run, issue; không ghi IP, mật khẩu); không xóa dòng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/00-index|PLAN-M2-07]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/00-index|Rollout]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt|06 Technical Debt]]

**Ký hiệu:** ⬜ Chưa làm · 🟡 Đang làm · ✅ Xong · ⛔ Bị chặn (ghi chặn bởi gì) · ⚫ Bỏ (ghi lý do)

## 📊 Tổng quan (2026-12-18)

| Nhóm | Xong / tổng | Trạng thái | Đang chặn |
|---|---|---|---|
| P1 Khởi tạo repo | 7 / 9 | ✅ | P1-07, P1-09 bỏ 2026-12-17 |
| S0 Chuẩn bị | 5 / 5 | ✅ | S0-3 chuyển sang S0b |
| S0b Domain, DNS | 7 / 7 | ✅ | - |
| S1 Code pipeline | 15 / 15 | ✅ | Mọi PR đã merge 2026-12-15; `deploy` chờ secret `ENV_M*` (S2 → S5) |
| S2 Máy 6 | 9 / 9 | ✅ | - |
| S3 Máy 4 | 8 / 8 | ✅ | - |
| S4 Máy 1, 2, 3 | 6 / 6 | ✅ | - |
| S5 Máy 5 | 5 / 5 | ✅ | - |
| S6 Kiểm đầu cuối | 8 / 8 | ✅ | Bằng chứng [#251](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/251) |
| S7 Datadog | 9 / 9 | ✅ | Cấu hình xong 2026-12-17; DD-1, DD-9 xong 2026-12-29 (TD-05, PLAN-M2-33); số đo nghiệp vụ là future works (TD-04) |
| S8 Xem DB (desktop) | 6 / 6 | ✅ | pgAdmin xong 2026-12-17; Redis, ES xong 2026-12-18 (sửa cấu hình Redis Máy 6, pps-deploy#18); Redis Insight tùy chọn |
| S9 Kho ảnh R2 | 9 / 9 | ✅ | PQ-819 chốt cách A; xong 2026-12-18 (zone, bucket, URL, token, PR #17, `ENV_M*`, deploy lại, `check-r2.sh` toàn `OK`, tài liệu); handoff [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/02-r2-image-storage/00-index\|HO-M2-07 02]]; thêm 2026-12-18 theo [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/12-infra-gap-review\|Rà soát]] |
| S10 Topic Kafka | 1 / 4 | ⚫ | Người dùng bỏ 2026-12-19: chưa có feature nào dùng Kafka trên deploy, CP chưa xong infra. Khi feature Kafka đầu tiên sắp lên `main` thì làm theo Guide 13 |
| S11 Secret, bảo mật nội bộ | 6 / 7 | 🟡 | S11-1 → S11-6 xong 2026-12-19 (pps-deploy#20 → #23); S11-7 còn kiểm đăng nhập thật khi feature token lên `main` |
| S12 Dịch vụ ngoài | 4 / 5 | ✅ | Xong 2026-12-19: email Resend (pps-deploy#24), Google OAuth client; PayPal ghi nợ TD-07, trang `/privacy` TD-08 |
| S13 Backup, trước demo | 0 / 4 | ⚫ | Người dùng bỏ 2026-12-19: 15 database trên Máy 6 chưa có dòng dữ liệu nào (chỉ bảng Flyway tạo), mất thì Flyway dựng lại. Job backup hằng đêm lên R2 vẫn chạy. Khi có dữ liệu demo thì mở lại guide S13 (khóa bucket, cảnh báo, chụp ổ đĩa Máy 6 trước demo) |
| PQ | 19 / 21 | 🟡 | PQ-804 (chỉ nghiệp vụ PMS); PQ-821 để mở, ghi nợ TD-06 |

## P1. Khởi tạo repo

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| P1-01 | Tạo 11 repo private, `develop` mặc định, PR template, chỉ merge commit | Claude, người dùng | ✅ | 2026-12-12 | PR #1 mỗi repo |
| P1-02 | Scaffold 9 repo Spring (Initializr, L1, Feign, security nền) | Claude | ✅ | 2026-12-12 | PR #1 |
| P1-03 | Init frontend `pps-provider-client` (Vite, branding, i18n, mock auth) | Claude | ✅ | 2026-12-12 | Commit `fcda3d2` |
| P1-04 | Dockerfile, healthcheck, user không root | Claude | ✅ | 2026-12-12 | CI `docker build` xanh |
| P1-05 | CI trên PR và khi merge (11 repo) | Claude | ✅ | 2026-12-12 | 11/11 run `success` |
| P1-06 | Compose local `pps-deploy` | Claude | ✅ | 2026-12-12 | `pps-deploy` PR #1 |
| P1-07 | Chặn push thẳng `main` (bỏ `develop`, PQ-817) | Người dùng | ⚫ | 2026-12-17 | Người dùng bỏ: không xin được gói Team, không tốn công cho việc này; giữ quy ước không push thẳng (cách C, [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/03-branch-protection\|03]] §2). Org kiểm 2026-12-17 vẫn gói Free |
| P1-08 | Merge `chore/split-config-profiles` (9 repo, `pps-deploy`) | Claude PR, người dùng merge | ✅ | 2026-12-15 | Gộp vào PR S1 (9 repo #3/#4, `pps-deploy` #4), đã merge |
| P1-09 | Chạy cả stack Compose local trên laptop | Người dùng | ⚫ | 2026-12-17 | Người dùng bỏ: laptop không chạy nổi (ổ C đầy, WSL 4 GB). Cả stack đã chạy trên 6 VM (S6 8/8, #251); CI kiểm Compose ở mỗi PR |

## S0. Chuẩn bị ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/02-guide-s0-prepare\|Guide]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S0-1 | SSH được `m4`, `m5`, `m6` (fingerprint đã so) | Người dùng | ✅ | 2026-12-15 | User `bachluong` (sudo không mật khẩu, chưa nhóm `docker`); host key `m5`, `m6` so qua tailnet; 10 máy online trên tailnet |
| S0-2 | User, sudo `minh` trên `m5` (T8) | Người dùng | ✅ | 2026-12-17 | Làm ở S5-1: `minh` có SSH, sudo, nhóm `docker` trên Máy 5 (trả TD-01) |
| S0-3 | DNS: chuyển sang bước S0b (SD-1 → SD-7) | Người dùng | ⚫ | 2026-12-15 | Tách bước riêng |
| S0-4 | Token GHCR đọc, token dispatch (PQ-810) | Người dùng | ✅ | 2026-12-15 | `pps-ghcr-read` (classic, chỉ `read:packages`, hết hạn 2027-02-28): GHCR cấp quyền pull OK. `pps-deploy-dispatch` (fine-grained, chỉ `pps-deploy`, Contents RW, hết hạn 2027-03-31): đọc `pps-deploy` OK, repo khác 404. Cả hai ở `.local/secrets.env` |
| S0-5 | GitHub Secrets `pps-deploy` (7) và 10 repo service (1) | Người dùng | ✅ | 2026-12-15 | SSH `deploy` Máy 1, 2, 3 OK (có nhóm docker); `.local/known_hosts_ci` từ host key đã xác minh, khớp khóa đang chạy; 7 secret `pps-deploy`, `PPS_DEPLOY_DISPATCH_TOKEN` 10/10 repo service; kiểm bằng `gh secret list` |
| S0-6 | Báo kênh squad: owner Máy 4, nhờ mở 443, 9093 | Người dùng | ✅ | 2026-12-15 | Đã báo Lam (Kafka PP dựng lại, Caddy CP sang `:9443`), DNS bàn giao ở SD-7. Không cần mở cổng: 443 Máy 4 đã mở; 9093 chỉ trong tailnet, không mở ra Internet |

## S0b. Domain và DNS ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/08-guide-s0b-domain-dns\|Guide]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| SD-1 | Xóa 5 bản ghi GitHub Pages cũ (4 A `@`, CNAME `www`); gỡ custom domain ở repo `lbibi1805-dot.github.io` | Người dùng | ✅ | 2026-12-15 | 5 bản ghi GitHub Pages đã xóa (ảnh Namecheap). Gỡ custom domain ở repo `lbibi1805-dot.github.io`: chưa xác nhận |
| SD-2 | 6 bản ghi A: `app-pp`, `api-pp`, `pms`, `@`, `www`, `api-cp`, TTL 5 phút | Người dùng | ✅ | 2026-12-15 | Kiểm 2026-12-15 qua DNS Google: 6 tên trỏ đúng IP trong `.local/hosts.env` |
| SD-3 | Bản ghi CAA `letsencrypt.org` | Người dùng | ✅ | 2026-12-15 | Kiểm 2026-12-15 qua DNS Google: `0 issue "letsencrypt.org"` |
| SD-4 | Mail, DNSSEC, auto-renew để đúng như guide §3 bước 5 | Người dùng | ✅ | 2026-12-15 | No Email Service (máy chủ Namecheap hết MX, SPF); DNSSEC, Dynamic DNS tắt; AUTO-RENEW tắt; WithheldforPrivacy bật |
| SD-5 | `nslookup` ra đúng IP, env pool `PP_FE_ORIGIN`, `PP_API_BASE_URL` khớp | Người dùng | ✅ | 2026-12-15 | 7 tên đúng qua `dns.google`, CAA có, MX không; env pool `PP_FE_ORIGIN`, `PP_API_BASE_URL` đúng giá trị, người dùng sửa trạng thái "Đã điền" |
| SD-6 | Bản ghi `app-cp` (IP public Máy 3 CP) | Người dùng | ✅ | 2026-12-15 | Kiểm 2026-12-15 qua DNS Google: `app-cp` trỏ đúng IP public Máy 3 CP |
| SD-7 | Gửi CP tin bàn giao (§4.2): `api-cp` sau Edge ở Caddy CP `:9443`, CP tự lấy chứng chỉ | Người dùng | ✅ | 2026-12-15 | Người dùng đã gửi CP tin bàn giao |

## S1. Code pipeline ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/01-cicd-design#6. Codebase phải sửa (rà ngày 2026-12-15)\|Thiết kế §5, §6]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S1-01 | PR tách profile, bỏ `dev`, Eureka theo IP Tailscale, Discovery 2 peer (C1 → C3) | Claude PR, người dùng merge | ✅ | 2026-12-15 | PR `feature/bach/s1-deploy-ready` ở 9 repo Spring (#3 mỗi repo, `pps-rating-service` #4): bỏ `dev`, `eureka.instance.ip-address: ${HOST_TS_IP}`, Discovery 2 peer `EUREKA_HOSTNAME`/`EUREKA_PEER_URL`; CI xanh, chờ merge. Đã merge 2026-12-15. |
| S1-02 | Dockerfile build native, runtime `arm64` | Claude PR | ✅ | 2026-12-15 | 10 PR (9 Spring #3/#4, `pps-provider-client` #3): build stage `$BUILDPLATFORM`, runtime arm64; job `docker` build `linux/arm64` xanh cả 10. Đã merge 2026-12-15. |
| S1-03 | `ci.yml` job `publish` (GHCR `sha-<7>`) và dispatch | Claude PR | ✅ | 2026-12-15 | 10 PR như S1-02: job `publish` (chỉ push `main`) đẩy GHCR `sha-<7>` rồi dispatch `deploy`; trigger `main` (PQ-817); chạy thật sau merge (S1-07). Đã merge 2026-12-15. |
| S1-04 | Frontend build với `api-pp.roomscanner.me` | Claude PR | ✅ | 2026-12-15 | `pps-provider-client` #3: CI truyền `VITE_API_BASE_URL=https://api-pp.roomscanner.me`; CI xanh. Đã merge 2026-12-15; `publish` xanh, image arm64 lên GHCR. |
| S1-05 | `pps-deploy`: `machines/*` (gồm `m4-shared/kafka` theo mẫu Lam), `scripts/*`, `deploy.yml`, `.secrets/` gitignore, hook | Claude PR | ✅ | 2026-12-15 | `pps-deploy` #3 (C1: hook, `.secrets/`, `gen-secrets`, `sign-cert`, `build-env`; CI xanh) và #4 (chứa #3: `machines/m1`→`m6`, `m4-shared` Kafka + Edge, `deploy.yml`, `remote-deploy.sh`, `check-m6`, `check-kafka`, `status`; 8 Compose hợp lệ, smoke 10/10). Merge #3 trước. #3, #4 đã merge 2026-12-15. |
| S1-06 | Biến mới vào DevOps registry | Claude | ✅ | 2026-12-15 | Mục "Biến deploy" ở DevOps registry: `HOST_TS_IP`, `M4_TS_IP`, `M6_TS_IP`, `EUREKA_PEER_URL`, `PP_KAFKA_PP_PASSWORD`, user CP, readonly, `ENV_M*`, `DEPLOY_SSH_*`, `GHCR_READ_*`, `PPS_DEPLOY_DISPATCH_TOKEN`, `TAG_*`; `TRUSTED_PROXY_CIDRS` bỏ (giá trị cố định dải Docker) |
| S1-07 | Kiểm: `publish` xanh, image `arm64` trên GHCR, `deploy` được gọi | Người dùng | ✅ | 2026-12-15 | Kiểm bằng `pps-rating-service` #4 (merge 2026-12-15): `publish` xanh, image `linux/arm64` lên GHCR, `repository_dispatch` gọi `deploy.yml`, job `plan` đúng; job `deploy` dừng ở kiểm secret (`ENV_M1` chưa có, đúng dự kiến tới S4), chưa SSH vào máy nào |
| S1-08 | TLS Redis, ES bằng SSL bundle CA nội bộ (C4) | Claude PR | ✅ | 2026-12-15 | PR `feature/bach/s1-deploy-ready` ở 9 repo Spring (#3 mỗi repo, `pps-rating-service` #4): SSL bundle `pp-internal` cho Redis (Account, Booking, Search, Gateway) và ES (Search); JDBC `verify-full` ở Compose Máy 1, 2. Đã merge 2026-12-15. |
| S1-09 | Gateway: CORS `PP_FE_ORIGIN`, trusted proxies (C8) | Claude PR | ✅ | 2026-12-15 | `pps-gateway-service` #3: CORS `pps.cors.allowed-origins: ${PP_FE_ORIGIN}`, `CorsTests` 2/2, trusted proxies dải Docker; CI xanh. Đã merge 2026-12-15. |
| S1-10 | Skeleton Shared PMS `pms-service/` trong `pms-master`, Dockerfile, CI tag `pms-v*`, `machines/m5` | Claude PR, người dùng merge | ✅ | 2026-12-15 | `pms-master` #17: `pms-service/` (Boot 4.2.0, port 9000, `/api/v1/status`, OpenAPI), workflow `pms-service.yml` tag `pms-v*`; `mvn verify` 3/3; `machines/m5` ở `pps-deploy` #4. Báo kênh các squad trước khi merge. Đã merge 2026-12-15 (chưa đẩy tag, chưa deploy). 2026-12-17 tách sang repo [`pms-service`](https://github.com/RMIT-Squad-9-System-Architecture/pms-service) (PQ-818); bản đầu từ repo mới `pms-v0.1.1` deploy OK cùng ngày, `pms-master` #18 xóa code cũ. |
| S1-11 | `pps-deploy/monitoring/datadog/`: compose agent (`mem_limit 320m`, bật log container PP, tắt APM, process, lọc container Máy 4, 5), `http_check` Máy 1, dashboard JSON | Claude PR, người dùng merge | ✅ | 2026-12-15 | `pps-deploy` #4: `monitoring/datadog/` (agent 320m, chỉ log + metric, lọc container Máy 4, 5 qua `.env`, `http_check` 3 tên miền từ Máy 1, `dashboard-pps-main.json`). Đã merge 2026-12-15. |
| S1-12 | `scripts/create-readonly.sh`: `pp_readonly` 15 PostgreSQL, Redis ACL `readonly`, ES `viewer` | Claude PR, người dùng merge | ✅ | 2026-12-15 | `pps-deploy` #4: `pp_readonly` qua `machines/m6/init/10-readonly.sh` và `scripts/create-readonly.sh`, Redis user `readonly` (+@read), ES `pp_viewer` (es-init). Đã merge 2026-12-15. |
| S1-13 | PR `develop` → `main` ở 11 repo (gộp commit khởi tạo), PQ-817 | Claude PR, người dùng merge | ✅ | 2026-12-15 | 11 PR `develop` → `main` (#2, `pps-rating-service` #3), CI xanh cả 11, merge commit; `develop` không còn commit nào `main` chưa có |
| S1-14 | Đổi nhánh mặc định 11 repo sang `main`, xóa `develop`; `chore/split-config-profiles` mở PR vào `main` | Claude (`gh`, người dùng đồng ý) | ✅ | 2026-12-15 | 11 repo nhánh mặc định `main`, `develop` đã xóa trên GitHub (kiểm trước: không commit riêng, không PR vào `develop`). Clone `codebase/` trên laptop Luong Chi Bach đã đồng bộ, xóa `develop` cục bộ. `chore/split-config-profiles` (10 repo) hơn `main` 1 → 2 commit, mở PR vào `main` ở S1-01 |
| S1-15 | Báo kênh squad: tách nhánh từ `main`, PR vào `main`, merge là deploy | Người dùng | ✅ | 2026-12-15 | Người dùng đã báo kênh squad |

## S2. Máy 6 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/03-guide-s2-m6-database\|Guide]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S2-1 | Xem máy, nới đĩa nếu cần | Người dùng | ✅ | 2026-12-15 | Oracle Linux 9.8 aarch64, 2 CPU, RAM 10 GiB (trống 9,6), `/` 30 GB còn 20 GB (không nới được: phần còn lại là `/var/oled`), SELinux Enforcing, chưa Docker. Trước S2: `pps-deploy` #5 (log, `check-m6` kéo image trước) đã merge |
| S2-2 | Cài Docker, Compose (`arm64`) | Người dùng | ✅ | 2026-12-15 | Docker 29.10.2, Compose v5.8.1, `arm64`; không có `name=selinux` (bind mount không cần `:z`) |
| S2-3 | Tường lửa Tailscale, `vm.max_map_count`, `/opt/pps/m6` | Claude, người dùng | ✅ | 2026-12-15 | `tailscale0` ở zone `trusted`, `41641/udp`; `vm.max_map_count=262144`, `net.ipv4.ip_nonlocal_bind=1`; `/opt/pps/m6` của `bachluong` |
| S2-4 | Chứng chỉ TLS Máy 6 (ký trên laptop) | Claude, người dùng | ✅ | 2026-12-15 | `pp-m6-db.crt` ký bằng CA nội bộ, `verify` OK, SAN `DNS:pp-m6-db` và IP Tailscale Máy 6, hết hạn 2028-01-19; chép 3 file, khóa 600 |
| S2-5 | Mật khẩu, `.env`, chép `machines/m6`; env pool STT 20, 24, 25 | Claude, người dùng | ✅ | 2026-12-15 | `gen-secrets m6` 24 mật khẩu, `build-env m6` complete, `.env` 600 trên máy, `docker compose config` valid. Env pool: Claude điền 89 dòng (PostgreSQL, Redis, ES Máy 6) và thêm 4 dòng user chỉ đọc vào bản sao, người dùng tải lên OneDrive |
| S2-6 | Bật 15 PostgreSQL, 4 Redis, ES, tất cả `healthy`, chỉ nghe `100.x` | Claude, người dùng | ✅ | 2026-12-15 | 20 container `healthy` (lượt a: `pg-account-vn` 15 giây, SSL on, `pp_readonly` có), `tls-init`, `es-init` exit 0 (4 role/user ES); RAM trống 7,7 GB, container tổng 1,5 GB, ES 1,16 GB; 20 cổng chỉ nghe trên IP Tailscale, 0 cổng `0.0.0.0` |
| S2-7 | `check-m6.sh m1`: 20 dòng `OK` | Claude, người dùng | ✅ | 2026-12-15 | `check-m6.sh m1`: 15 `OK pg verify-full`, 4 `OK redis tls`, `OK es 9200 green`, exit 0 |
| S2-8 | Cập nhật runbook Máy 6, env pool | Claude, người dùng | ✅ | 2026-12-15 | Runbook Máy 6 bước 2 → 9, 11, 12 ✅; env pool đã điền |
| S2-9 | Backup hằng ngày lên R2 (W8) | Claude code, người dùng chạy | ✅ | 2026-12-16 | `pg-backup` chạy trên Máy 6 (PR #6): 15 database lúc 02:00, giữ 14 ngày; khôi phục thử `account_vn` OK. `pg-backup-upload` sync lên R2 `pp-db-backups/m6` mỗi giờ; `rclone check` 15/15 khớp |
| S2-10 | Xem dữ liệu DB: chuyển sang bước S8 | Người dùng | ⚫ | 2026-12-15 | Tách bước riêng |

## S3. Máy 4 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/04-guide-s3-m4-shared\|Guide]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S3-0 | CP (Lam): gửi danh sách user Kafka CP cần; hẹn **một** giờ chuyển: CP đổi sang Kafka PP và tắt `cp-kafka-tmp`, Caddy CP sang `:9443` | Người dùng hỏi Lam | ✅ | 2026-12-16 | Lam 2026-12-15: Kafka tạm, Caddy tạm chỉ để test, CP chưa có service; PP gỡ và dựng lại cho chuẩn, cấp access cho CP (PQ-816). Không cần hẹn giờ chuyển, không chạy thử 9094. User Kafka CP: giữ 6 tên của bản tạm, thêm bằng `create-users.sh` khi CP cần |
| S3-1 | Xem máy, cổng CP đang dùng; chốt hệ điều hành (T6) | Người dùng | ✅ | 2026-12-15 | Oracle Linux 9.8, Docker có, 8 container CP; CP chiếm 80, 443 (Caddy tạm), 9093 (Kafka tạm), 8762 (Eureka CP) |
| S3-2 | Docker, tường lửa 443, 9093; security list (anh Ngọc) | Người dùng, anh Ngọc | ✅ | 2026-12-16 | Máy 4 cũ (`baongoc18592`) chết; anh Ngọc cấp máy mới `shared-m4-gateway` (host key kiểm qua 2 đường). Docker 29.10.2, user `deploy`, firewalld, hostname. Security list đã mở 443 |
| S3-3 | Chứng chỉ, mật khẩu, chép `m4-shared`; env pool STT 15, 27 | Người dùng | ✅ | 2026-12-16 | Ký lại chứng chỉ với IP Tailscale mới; `env-m4-shared`, `env-m4`; secret `DEPLOY_SSH_HOST_M4`, `ENV_M4`, `DEPLOY_SSH_KNOWN_HOSTS`. Env pool STT 15, 27 đã điền (bản sao Downloads) |
| S3-4 | Kafka chung PP (mẫu từ cấu hình Lam, CA nội bộ PP) chạy thử cổng 9094; user `pp`, user CP; `check-kafka.sh` OK; giờ hẹn chuyển về 9093 | Người dùng | ✅ | 2026-12-16 | Kafka PP trên máy mới, cổng 9093, healthy 15 s; user `pp` và 6 user CP; `check-kafka.sh m1` OK |
| S3-5 | Eureka PP 2 peer (8771, 8772), Gateway PP `healthy` | Người dùng | ✅ | 2026-12-16 | CI deploy lên máy mới: Eureka `sha-6c98f81` 2 peer healthy, Gateway `sha-c661db9` healthy, `caddy-api` chạy |
| S3-6 | Edge chạy thử cổng phụ; giờ hẹn: Caddy CP sang 9443, Edge giữ 443; Caddy `api-pp` có chứng chỉ | Người dùng | ✅ | 2026-12-16 | Edge giữ 443, 443 mở từ Internet. DNS `api-pp`, `api-cp` đã trỏ Máy 4 mới; Caddy `api-pp` có chứng chỉ Let's Encrypt, `/actuator/health` trả 200 |
| S3-7 | Cập nhật runbook Máy 4, env pool STT 8, 29; gửi CP chứng chỉ CA | Người dùng | ✅ | 2026-12-16 | Runbook Máy 4 cập nhật; gói [[07-handoff-cp-lam/00-index|07-handoff-cp-lam]] đã gửi riêng cho Lam, bản local đã xóa. Lam xác nhận CP nối Kafka: theo dõi ở gói |

## S4. Máy 1, 2, 3 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/05-guide-s4-app-machines\|Guide]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S4-1 | User `deploy` dùng được trên 3 máy | Người dùng | ✅ | 2026-12-16 | Đăng nhập bằng `pps_gha_deploy` OK, nhóm `docker`, mỗi máy còn 4.4 GB RAM trước deploy |
| S4-2 | `ENV_M1` → `ENV_M3` (0 biến thiếu) | Người dùng | ✅ | 2026-12-16 | `build-env.sh` báo `complete` cả 3 máy; khớp mọi biến `application-prod` của 7 service |
| S4-3 | Deploy lần đầu 7 service và frontend, tất cả `healthy` | Người dùng | ✅ | 2026-12-16 | 11 container `healthy`, 0 restart, 0 dòng `ERROR`; Máy 1, 2 còn 2.7 GB RAM. Frontend lần đầu đỏ do healthcheck gọi `localhost` (IPv6): sửa ở `pps-provider-client` PR #4. Qua Gateway `api-pp` cả 7 service trả 200 |
| S4-4 | `https://app-pp.roomscanner.me` mở được, chứng chỉ hợp lệ | Người dùng | ✅ | 2026-12-16 | 200, Let's Encrypt; apex, `www` 301 về `app-pp`; CORS từ `app-pp` cho phép, origin lạ 403 |
| S4-5 | Merge `main` tự deploy; thử rollback tay | Người dùng | ✅ | 2026-12-16 | Merge PR #4 frontend tự deploy (`repository_dispatch`) xanh. Rollback: deploy lại tag lỗi, run tự quay về tag cũ `healthy`. `rating` chưa có tag cũ trên GHCR nên thử bằng frontend. Kéo image hỏng giữ `tags.env` (`pps-deploy` PR #7) |
| S4-6 | Cập nhật runbook CI/CD, board, báo kênh squad | Người dùng | ✅ | 2026-12-17 | Runbook CI/CD cập nhật; người dùng đã báo kênh squad; board: #229, #231, #245 Done (DoD đối chiếu đủ) |

## S5. Máy 5 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/06-guide-s5-m5-pms\|Guide]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S5-1 | Quyền `minh`, Docker, tường lửa | Người dùng, Tran Nhat Minh | ✅ | 2026-12-17 | Docker 29.10.2 arm64, Compose v5.8.1; firewalld: `tailscale0` trusted, mở `http`, `https`; `PRESERVE_HOSTINFO=2`; `/opt/pps/m5`. `minh`: SSH, sudo (`/etc/sudoers.d/94-minh`, `NOPASSWD` như `lam`, `bachluong`, vì mật khẩu khóa), nhóm `docker` |
| S5-2 | PostgreSQL, Redis PMS `healthy` | Tran Nhat Minh | ✅ | 2026-12-17 | Chạy trong `~deploy/pps` (cùng compose CI): PostgreSQL 17.12 `healthy`, database `pms`; Redis 7.4 có mật khẩu (`NOAUTH` khi thiếu). Không publish cổng, từ ngoài 5432, 6379 đóng. Schema do Flyway của PMS tạo khi design PQ-804 chốt |
| S5-3 | User `deploy` Máy 5, secret `DEPLOY_SSH_HOST_M5`, `ENV_M5`, token dispatch cho `pms-master` | Người dùng | ✅ | 2026-12-16 | `deploy` đăng nhập bằng `pps_gha_deploy` OK; host key đối chiếu trong máy, `DEPLOY_SSH_KNOWN_HOSTS` 5 máy; `ENV_M5` 0 biến thiếu; `PPS_DEPLOY_DISPATCH_TOKEN` ở `pms-master` (2026-12-17 chuyển sang repo `pms-service` và gỡ khỏi `pms-master`, PQ-818) |
| S5-4 | Mở 443 Máy 5 (PQ-812) | Người dùng, anh Ngọc | ✅ | 2026-12-17 | Anh Ngọc mở 80, 443 ở security list. Từ ngoài chỉ vào được 22, 80, 443; 5432, 6379, 9000 đóng; Postgres, Redis không publish cổng, PMS chỉ `expose 9000` |
| S5-5 | Deploy skeleton `pms-v0.1.0`, `pms.roomscanner.me` trả `UP`, gửi link squad đối tác | Người dùng | ✅ | 2026-12-17 | Đã báo các squad (R6); tag `pms-v0.1.0` → publish → deploy tự động, `pms-1`, `pms-2` healthy; chứng chỉ Let's Encrypt; `/api/v1/status` chia đều `pms-1`, `pms-2`; Swagger 200; `/actuator/env`, `beans` 404. Nghiệp vụ chờ PQ-804 |

## S6. Kiểm đầu cuối ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/07-monitoring\|Theo dõi]])

| ID | Việc | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|
| S6-1 | Frontend tải được | ✅ | 2026-12-17 | `app-pp` 200, chứng chỉ Let's Encrypt; apex, `www` 301, `http` 308 |
| S6-2 | Gateway `UP` qua `api-pp` | ✅ | 2026-12-17 | `/actuator/health` `UP` |
| S6-3 | Gateway gọi được service | ✅ | 2026-12-17 | Cả 7 service 200 `UP` qua `api-pp/<service>-service/actuator/health` |
| S6-4 | Eureka đủ 7 service, 3 service có 2 instance | ✅ | 2026-12-17 | 2 peer cùng registry: 7 service, Gateway, Discovery `UP`; Account, Booking, Search 2 instance |
| S6-5 | Kafka produce, consume | ✅ | 2026-12-17 | `check-kafka.sh` từ Máy 1 và Máy 2: `OK produce`, `OK consume` |
| S6-6 | Database 20 dòng `OK` | ✅ | 2026-12-17 | `check-m6.sh m1`: 15 PostgreSQL `verify-full`, 4 Redis TLS, Elasticsearch `green` |
| S6-7 | Rolling deploy không làm lỗi request | ✅ | 2026-12-16 | Lần 1: 145/1911 GET qua `api-pp` lỗi 500 lúc `account` khởi động lại (Gateway vẫn chia cho bản đang tắt). Sửa: `pps-gateway-service` PR #4 (Retry, cache 5 s) và thứ tự Máy 1 → Máy 2 (`pps-deploy` PR #8). Lần 2: 1492/1492 trả 200 |
| S6-8 | Shared PMS `UP`, PP gọi được PMS | ✅ | 2026-12-17 | `pms.roomscanner.me` health `UP`, `/api/v1/status` luân phiên `pms-1`, `pms-2`, từ ngoài và từ container `pms-integration-service` Máy 2 |

## S7. Datadog ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/09-guide-s7-datadog\|Guide S7]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| DD-1 | Ghi `DD_SITE`, gói, ngày hết trial; xem ưu đãi sinh viên (6 host > 5 của gói Free) | Người dùng | ✅ | 2026-12-29 | `DD_SITE` đã ghi trong `.local/secrets.env` và env pool. 2026-12-29: không còn trial, gói sinh viên 10 máy, người dùng xác nhận (PLAN-M2-33) |
| DD-2 | API key `pps-agent-main` vào `.local/secrets.env` | Người dùng | ✅ | 2026-12-17 | Key `pps-agent-main` (PAR tắt) trong `.local/secrets.env`; `api/v1/validate` trả `valid: true` |
| DD-3 | Agent Máy 1, 2, 3 | Người dùng | ✅ | 2026-12-17 | Agent `healthy`, key hợp lệ, gửi 0 lỗi; log 5, 5, 2 container; `http_check` 3 tên miền chạy ở Máy 1; agent 75 → 180 MiB |
| DD-4 | Agent Máy 6 | Người dùng | ✅ | 2026-12-17 | Số đo 22 container; log chỉ `pg-backup`, `pg-backup-upload` (không thu log PostgreSQL, Redis, ES, `pps-deploy` PR #11); tắt auto-config `elastic`, `redisdb` vì lỗi mỗi lần chạy (PR #12) |
| DD-5 | Agent Máy 4, 5 (báo CP trước) | Người dùng | ✅ | 2026-12-17 | Bộ lọc chỉ `pps-*`; Máy 4 log 6 container PP và phần chung, Máy 5 log PMS, Caddy (không log DB PMS). Người dùng cho cài ngay, không chờ 30 phút |
| DD-6 | Infrastructure List đủ 6 host, integration Docker | Người dùng | ✅ | 2026-12-17 | Người dùng thấy đủ 6 host `env:main`, Docker ở cột Software. Cột ERRORS Máy 4 (247) là log cũ Caddy và Edge chặn bot quét, đã lọc (`pps-deploy` PR #13) |
| DD-7 | Dashboard `PPS Main - Overview` | Người dùng | ✅ | 2026-12-17 | 7 widget có số: RAM, CPU, đĩa 6 máy khớp `free -m`; 51 container chạy (khớp đếm trên máy); HTTP check 3/3 OK, phản hồi 50 → 95 ms |
| DD-8 | 5 monitor, thử nhận email | Người dùng | ✅ | 2026-12-17 | 5 monitor `[PPS]` đều OK, tag `team:pp`, mỗi monitor báo 9 người (email tag thẳng trong nội dung, cả mail trường nhận được). Email thử `[P2] Triggered: [TEST] [PPS] pp-m1-services mất kết nối` về đúng hộp thư. Monitor 4 và 5 đổi sang metric (Guide S7 §7) |
| DD-9 | Log: thấy dòng `System.out.println` của một service trong Logs Explorer, Live Tail; đặt retention ngắn nhất | Người dùng | ✅ | 2026-12-29 | Hoãn TD-05. Agent 6 máy đã gửi log (nguồn log đủ, 0 lỗi gửi, DD-3 → DD-5); chưa kiểm trên UI, chưa đặt retention. Bảng bộ lọc từng service ở Guide S7 §8.1. 2026-12-29: đã thấy log Booking của Máy 1, Máy 2 trong Live Tail; đặt giới hạn 1 triệu dòng một ngày, giữ log 15 ngày (PLAN-M2-33) |

## S8. Xem dữ liệu DB ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/10-guide-db-viewer\|Guide S8]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S8-1 | `create-readonly.sh m6`: 20 dòng `OK readonly`; mật khẩu, CA vào `.local/` | Claude | ✅ | 2026-12-17 | Không cần chạy script: `pp_readonly` đã có trên 15 PostgreSQL từ S2 (init `10-readonly.sh`, mật khẩu chung `PP_DB_READONLY_PASSWORD`). CA vào `.local/pp-ca.crt`, mật khẩu vào `.local/pgpass.conf` (Git ignore, không in giá trị). User Redis, ES kiểm ở S8-5, S8-6 |
| S8-2 | Cài pgAdmin 4 desktop, đặt master password | Người dùng | ✅ | 2026-12-17 | pgAdmin 4 9.2 desktop trên laptop Luong Chi Bach |
| S8-3 | Server đầu tiên qua SSH Tunnel, TLS, mở được `flyway_schema_history` | Claude | ✅ | 2026-12-17 | Đổi cách: tunnel OpenSSH `scripts/db-tunnel.sh` ([pps-deploy #15](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/15)), không dùng tab SSH Tunnel của pgAdmin (không đọc alias `Include`). `psql` cùng thông số pgAdmin: 15/15 nối được, `verify-full`, `pp_readonly`; `flyway_schema_history` có ở 7 database `_global` và đơn region (8 database `_vn`, `_th` chưa có bảng); `INSERT` false, `CREATE TABLE` bị `permission denied`. `gssencmode=disable`: nối 8 giây → 0,7 giây |
| S8-4 | Nhóm `PPS Máy 6` đủ 15 server | Claude | ✅ | 2026-12-17 | Import 15 server bằng `pgAdmin setup.py load-servers`; script cho cả team `scripts/setup-db-viewer.ps1` ([pps-deploy #16](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/16)): CA, `pgpass`, 15 server, shortcut **PPS DB tunnel** (shortcut mở 20/20 cổng). Hướng dẫn cả team: [[technical-documents/devops/03-database-access\|Database Access]] |
| S8-5 | Redis Insight 4 Redis | Claude | ✅ | 2026-12-18 | Tunnel, TLS qua `pp-m6-db` OK nhưng user `readonly` bị `WRONGPASS`. Nguyên nhân: Compose cắt `command` của Redis tại dấu `>` chưa quote, nên Redis Máy 6 chạy thiếu mật khẩu readonly và mọi tùy chọn sau đó (thực tế: `maxmemory 0`, `noeviction`, `appendonly no`, cả 4 Redis, 0 key). Sửa: [pps-deploy#18](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/18) merged, áp lên Máy 6 cùng ngày (bật AOF trực tiếp trước, tạo lại 4 Redis): giờ `maxmemory 128mb`, `allkeys-lru`, `appendonly yes`; `readonly` qua đường hầm: AUTH, PING, DBSIZE OK, SET bị `NOPERM` (đúng). Service dùng Redis vẫn healthy, `api-pp` `200`. Quyền xem đã kiểm bằng script qua đường hầm; cài Redis Insight là tùy chọn, ai cần thì làm theo Guide S8 §7 (người dùng chọn chưa cài, 2026-12-18). Thay vào đó `check-m6.sh` kiểm thêm cấu hình Redis thật, user `readonly`, `pp_viewer` ([pps-deploy#19](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/19)) |
| S8-6 | Elasticsearch: `_cat/indices` qua đường hầm | Claude | ✅ | 2026-12-18 | Sau #18 và chạy lại `es-init`: `_cat/indices?v` `200` (chưa có index `pp-rooms-*`, Search chưa ghi). Trước đó: `pp_viewer` đăng nhập, đọc được (`pp-rooms-*/_count` = 0, chưa có index); `_cat/indices` `403` vì role thiếu quyền index `monitor`. Sửa trong [pps-deploy#18](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/18), chạy lại `es-init` |

## S9. Kho ảnh R2 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/11-guide-s9-r2-images\|Guide S9]])

Thêm 2026-12-18 sau [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/12-infra-gap-review\|Rà soát]]: R2 mới có bucket backup; ảnh chưa có key, URL công khai; Compose Máy 1 truyền sai tên biến key Catalogue. Phải xong trước khi PR upload ảnh (#173, #187) merge.

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S9-1 | Chốt PQ-819: URL công khai bucket ảnh (đề xuất: nameserver sang Cloudflare Free, DNS only) | Người dùng | ✅ | 2026-12-18 | Chọn cách A: DNS sang Cloudflare Free, `img-pp`, `logo-pp` |
| S9-2 | Chuyển DNS `roomscanner.me` sang Cloudflare, 7 bản ghi A và CAA DNS only; báo kênh squad trước (R6) | Người dùng | ✅ | 2026-12-18 | Cloudflare Free, 8 bản ghi (7 A DNS only, CAA); Cloudflare quét được 3, thêm tay 5; nameserver Namecheap đổi sang `dahlia`, `randall`; zone Active (email Cloudflare). Sau Active: NS công khai ra `dahlia`, `randall`, 7 tên A trỏ IP gốc (DNS only); `app-pp`, `api-pp`, `pms` vẫn `200`, chứng chỉ Let's Encrypt hạn 2027-03-16. `api-cp`: DNS đúng (cùng IP `api-pp`); lỗi bắt tay TLS là bình thường vì CP chưa có repo, chưa deploy. `app-cp`: DNS đúng, CP chưa deploy nên không trả lời là bình thường. Chi tiết [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/01-dns-cloudflare-migration/02-migration-log\|nhật ký]]. Guide Bước 1 |
| S9-3 | Tạo 4 bucket: `pp-room-images`, `pp-provider-logos`, 2 bucket `-local` | Người dùng | ✅ | 2026-12-18 | Tài khoản Cloudflare giữ zone, Location APAC, không jurisdiction. Guide Bước 2 |
| S9-4 | URL công khai: `img-pp`, `logo-pp` (custom domain), `r2.dev` cho 2 bucket local | Người dùng | ✅ | 2026-12-18 | `img-pp`, `logo-pp` Active (`logo-pp` Minimum TLS 1.2), cả hai trả `404` khi bucket trống: đúng. Env pool STT 141, 142 đã điền URL `img-pp`, `logo-pp`. `pp-room-images-local` bật `r2.dev`: `https://pub-897c3980945a4e93817a131970864ce6.r2.dev` ; `pp-provider-logos-local`: `https://pub-99a2500bc2614f1b9f824fd4bd25d753.r2.dev` (cả hai trả `404` khi trống: đúng; dùng cho `local/.env`, S9-6). Guide Bước 3 |
| S9-5 | 4 API token `Object Read & Write`, mỗi token một bucket; giá trị vào env pool | Người dùng | ✅ | 2026-12-18 | 4 token `pp-r2-{catalogue,account}-{main,local}`, mỗi token `Object Read & Write` trên đúng một bucket. Thử S3 ListObjects: `200` bucket của mình, `403` bucket khác (cả 4). Env pool: dòng 139, 140 (main); nhóm mới `10. Local dev` dòng 160 → 165 (bucket, key, URL `r2.dev` local). Key đã dán qua chat, người dùng chọn giữ (không đổi). Guide Bước 4 |
| S9-6 | PR `pps-deploy`: tên biến R2 của Catalogue, biến R2 cho Account Máy 1, 2, `local/`, `check-r2.sh` | Claude PR, người dùng merge | ✅ | 2026-12-18 | [pps-deploy#17](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/17) merged (rebase sau #16, giữ cả hai dòng README). Account image chưa đọc biến R2 (truyền sẵn cho tính năng logo); `check-r2.sh` chạy thật lần đầu ở S9-8. Guide Bước 5 |
| S9-7 | `.secrets/env-m1`, `env-m2`, secret `ENV_M1`, `ENV_M2`; deploy lại Catalogue, Account | Claude (người dùng cho phép) | ✅ | 2026-12-18 | `build-env.sh m1`, `m2` complete, chỉ dòng R2 đổi (bản cũ `.secrets/env-m*.bak-20261218`). `ENV_M1`, `ENV_M2` cập nhật 06:30Z. Deploy lại cùng tag: Catalogue `sha-7209e82` ([run](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/actions/runs/50240570582)) healthy 30 s; Account `sha-6a0504d` ([run](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/actions/runs/50240809897)) healthy Máy 1 35 s, Máy 2 40 s. Guide Bước 6 |
| S9-8 | `check-r2.sh m1d`, `m2d`: mọi dòng `OK`; mở ảnh thử qua `img-pp` | Claude | ✅ | 2026-12-18 | `m1d`: catalogue, account đủ 5 dòng `OK` (write, read, public 200 qua `img-pp`/`logo-pp`, denied bucket kia, delete); `m2d`: account đủ 5 `OK`. Container Catalogue (Máy 1), Account (Máy 2) thấy đủ biến R2. File thử đã xóa. Guide Bước 7 |
| S9-9 | Cập nhật registry, Domain Strategy, env pool; báo squad domain ảnh | Claude, người dùng | ✅ | 2026-12-18 | Registry: dòng `R2_*` bỏ bucket `-dev`, ghi tên token, URL thật; `CLOUDFLARE_DNS_API_TOKEN` ghi không dùng. Domain Strategy: DNS ở Cloudflare, `img-pp`, `logo-pp`, quy tắc DNS only, lịch sử. Env pool nhóm 6 `Đã nhập GitHub`, nhóm 10 local. Handoff HO-M2-07 02. Báo squad: người dùng. Guide Bước 8 |

## S10. Topic Kafka ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/12-infra-gap-review\|Rà soát]] §3)

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S10-1 | Chốt PQ-821: bật ACL Kafka bây giờ hay ghi nợ | Người dùng | ✅ | 2026-12-19 | Ghi nợ TD-06, plan sprint sau; topic vẫn tạo ở S10 |
| S10-2 | `topics.txt` và `create-topics.sh`; `topics.txt` lúc đầu chỉ có 10 topic `rs.*` D06 ghi bên tạo PP (gồm `rs.event.favorite.dlt`) | Claude PR, người dùng merge | ⚫ | 2026-12-19 | Bỏ cùng S10 |
| S10-3 | Chạy trên Máy 4, `kafka-topics --describe` khớp `topics.txt`; báo kênh squad trước (R6) | Người dùng | ⚫ | 2026-12-19 | Bỏ cùng S10 |
| S10-4 | Gửi Lam danh sách 12 topic `rs.*` CP tạo | Người dùng | ⚫ | 2026-12-19 | Bỏ cùng S10 |

## S11. Secret và cấu hình bảo mật nội bộ ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/12-infra-gap-review\|Rà soát]] §3)

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S11-1 | Chốt PQ-822: tách user Flyway khỏi user ứng dụng | Người dùng | ✅ | 2026-12-19 | Tách ngay |
| S11-2 | `gen-secrets.sh` sinh khóa JWE (AES 256), khóa ký ES256, `GATEWAY_SERVICE_SECRET_*` | Claude PR | ✅ | 2026-12-19 | pps-deploy#22, `scripts/gen-app-keys.sh` → `.secrets/app-keys.env`. Định dạng JWK JSON một dòng (Nimbus `JWKSet.parse`); kiểm bằng Nimbus 10.3: ký, mã hóa, giải mã, kiểm chữ ký OK |
| S11-3 | Redis Máy 6: Revocation `noeviction`, 3 kho còn lại `volatile-lru` (SDD 02); user ghi cho Account, user chỉ đọc `revoked:*` cho Gateway | Claude PR, người dùng chạy | ✅ | 2026-12-19 | pps-deploy#21. Máy 6 tạo lại 4 Redis (rỗng); `pp-gateway` chỉ đọc `revoked:*` (+info), `pp-account` ghi; Gateway, Account deploy lại cùng tag; Gateway kết nối bằng `pp-gateway`, ACL log không có lỗi của Gateway; `check-m6` OK, `api-pp` 200. Lệch: SDD 02 ghi Revocation 6381, deploy là 6382 |
| S11-4 | Compose truyền khóa, secret vào Account, Gateway, Catalogue, Booking, Rating, PMS Integration | Claude PR | ✅ | 2026-12-19 | pps-deploy#22. Account (4 khóa), Gateway (khóa mã hóa, công khai, 2 secret), Catalogue, Booking (+ secret riêng), Search, Rating, PMS Integration. Account, Gateway deploy lại: biến có trong container, khóa ký chỉ ở Account; service khác nhận ở lần deploy tới. Code chưa đọc (feature token) |
| `PARTNER_CP_KEY_HASHES`: PP tự sinh partner key, gửi Lam (chốt 2026-12-19) | Claude sinh, người dùng gửi Lam | Người dùng, Lam | 🟡 | 2026-12-19 | pps-deploy#23. Key gốc ở env pool (dòng 184), `.secrets/app-keys.env`; Gateway chỉ nhận hash. Chờ: merge, deploy lại Gateway, gửi Lam |
| S11-6 | User Flyway (PQ-822 chốt tách) | Claude PR, người dùng chạy | ✅ | 2026-12-19 | pps-deploy#20. Trước đó service dùng superuser ở 15 database. Nay `<db>_app` (dữ liệu), `<db>_migration` (Flyway, chủ schema); superuser chỉ trên Máy 6. 7 service deploy lại cùng tag: Flyway validated, kết nối chỉ còn `_app`, `check-m6` OK, `api-pp` 200. Máy 6: lần `up -d` tới tạo lại 15 PostgreSQL (HO-M2-07 04) |
| S11-7 | Env pool, `ENV_M*`, deploy lại, kiểm | Người dùng | 🟡 | | Env pool, `ENV_M1`, `M2`, `M4`, deploy lại, kiểm đã làm sau từng bước (HO-M2-07 04 → 06). Còn: đăng nhập thật, đăng xuất rồi token bị Gateway từ chối, khi feature token lên `main` |

## S12. Dịch vụ ngoài ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/12-infra-gap-review\|Rà soát]] §3)

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S12-1 | Chốt PQ-820: nhà cung cấp SMTP | Người dùng | ✅ | 2026-12-19 | Resend (Brevo không xác thực được tài khoản). `SMTP_HOST` đang là giá trị giữ chỗ |
| S12-2 | Tài khoản SMTP, SPF, DKIM, DMARC cho `roomscanner.me`; kiểm cổng 587 ra ngoài từ Máy 1, 2 | Người dùng | ✅ | 2026-12-19 | Resend domain `roomscanner.me` (Tokyo) Verified 2026-12-19; Cloudflare thêm tay 4 bản ghi (TXT `resend._domainkey`, CNAME `rsend`, `send`, TXT `_dmarc` `p=none`; DNS only). API key `pp-smtp-main` (Sending access, chỉ domain này). Cổng 587 mở từ Máy 1, 2 (25 bị chặn, không dùng) |
| S12-3 | PayPal Sandbox app; Compose truyền `PAYPAL_*` cho Booking | Người dùng, Claude PR | ⏸ | 2026-12-19 | Ghi nợ TD-07: đăng ký PayPal kẹt mã SMS; dev nhận escrow Booking tạo app Sandbox ở giai đoạn dev, PP infra nối `PAYPAL_*` |
| S12-4 | Google OAuth client (origin `app-pp`) | Người dùng | ✅ | 2026-12-19 | Project `roomscanner-pp` (ID `gen-lang-client-...`, project cũ của AI Studio đổi tên), consent screen External **In production** (scope cơ bản, không logo; trang `/privacy` chưa có, ghi nợ TD-08). Client `pp-web` Web application, origins `app-pp`, `localhost:3000`; redirect URI đang dùng: `https://app-pp.roomscanner.me/auth/google/callback`, `http://localhost:3000/auth/google/callback`, `http://localhost:5173/auth/google/callback` (người dùng xác nhận đã có trên Google Console 2026-12-25). URI cũ cho `api-pp` và `localhost:8080` (thêm 2026-12-22, đã thử: Google nhận cả hai) không còn được Account dùng. Env pool dòng 145, 146; `.secrets/google-oauth.env`. Code chưa đọc `GOOGLE_*`: Compose truyền khi có feature |
| S12-5 | Env pool, `ENV_M1`, `ENV_M2`, deploy lại, gửi thử một email | Người dùng | ✅ | 2026-12-19 | Env pool dòng 148 → 151; `ENV_M1`, `ENV_M2`; pps-deploy#24 (STARTTLS bắt buộc, timeout); Account (Máy 1, 2), Event Notification deploy lại cùng tag, cấu hình có trong container. Gửi thử từ laptop STARTTLS 587 → 250 (`delivered@resend.dev`). Gửi từ app khi có feature (#165) |

## S13. Backup an toàn và việc trước demo ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/12-infra-gap-review\|Rà soát]] §3)

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S13-1 | Kiểm, đặt bucket lock trên `pp-db-backups` (không quá 14 ngày) | Người dùng | ⚫ | 2026-12-19 | Bỏ cùng S13 |
| S13-2 | Monitor Datadog: báo khi backup mới nhất quá 26 giờ | Claude, người dùng | ⚫ | 2026-12-19 | Bỏ cùng S13 |
| S13-3 | Snapshot đĩa Máy 6 trước ngày demo | Người dùng, chủ tài khoản Oracle | ⚫ | 2026-12-19 | Bỏ cùng S13 |
| S13-4 | Ghi sai khác D15 (lifecycle 8 ngày) với thực tế (giữ 14 ngày, `rclone sync`) | Claude | ⚫ | 2026-12-19 | Bỏ cùng S13 |

## PQ

| PQ | Nội dung ngắn | Trạng thái |
|---|---|---|
| PQ-801, 802, 803, 805, 806 | Group, tên frontend, Gateway/Eureka riêng, bản Boot, font Thái | ✅ 2026-12-12 |
| PQ-804 | Cấu trúc nghiệp vụ Shared PMS, repo `pms-service` (skeleton được init trước, 2026-12-15) | ⏸ Pending |
| PQ-819 | URL công khai bucket ảnh, DNS sang Cloudflare | ✅ 2026-12-18 (cách A) |
| PQ-820 | Nhà cung cấp SMTP | ✅ Resend, 2026-12-19 |
| PQ-821 | ACL Kafka bây giờ hay ghi nợ | ⏸ Để mở, ghi nợ TD-06 (2026-12-19) |
| PQ-822 | Tách user Flyway | ✅ Tách ngay ở S11, 2026-12-19 |
| PQ-812 | Mở 443 Máy 5 cho mọi IP trong đợt skeleton | ✅ 2026-12-15 |
| PQ-813 | Vị trí `pms-service/`, stack, tag `pms-v*` | ✅ 2026-12-15 |
| PQ-818 | Tách mã PMS khỏi `pms-master` thành repo private `pms-service` | ✅ 2026-12-17 |
| PQ-814 | Phạm vi Datadog (số đo, container, HTTP check, **log**; tắt APM) | ✅ 2026-12-15 |
| PQ-815 | Xem DB bằng app desktop (pgAdmin 4) qua đường hầm SSH, user chỉ đọc | ✅ 2026-12-15 |
| PQ-816 | Máy 4: PP dựng Kafka chung (mẫu cấu hình Lam, 1 user `pp`), Edge 443 cách B (Caddy CP sang 9443), Eureka PP 8771, 8772 | ✅ 2026-12-15 |
| PQ-807 | Gateway, Eureka PP qua CI trên Máy 4 | ✅ 2026-12-15 |
| PQ-808 | Health check khi deploy | ✅ 2026-12-15 |
| PQ-809 | Chứng chỉ HTTPS bằng Caddy | ✅ 2026-12-15 |
| PQ-810 | Token GHCR, dispatch | ✅ 2026-12-15 |
| PQ-811 | Bỏ profile `dev` | ✅ 2026-12-15 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/02-pending-questions/00-index|Pending Questions]]
- [[sandbox/status-tracking|Status Tracking (repo master)]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|PLAN-M2-01 Roadmap]]
