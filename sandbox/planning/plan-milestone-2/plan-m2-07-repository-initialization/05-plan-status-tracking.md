---
id: PLAN-M2-07-05
tags: [planning, milestone-2, status-tracking, deployment, cicd, pps]
aliases: [PLAN-M2-07 Status Tracking, Plan Status Tracking M2-07]
created: 2026-12-15
updated: 2026-12-15
---
# ✅ PLAN-M2-07 - Plan Status Tracking

> [!abstract] Tóm tắt
> **Nơi duy nhất** ghi trạng thái từng mục của PLAN-M2-07: phần khởi tạo repo còn sót, các bước rollout S0 → S6 (mỗi bước trong guide một dòng) và PQ. Guide và note khác không giữ cột trạng thái riêng mà trỏ về đây. Làm xong một mục: đổi trạng thái, ghi ngày và bằng chứng (link PR, run, issue; không ghi IP, mật khẩu); không xóa dòng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|PLAN-M2-07]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-technical-debt|06 Technical Debt]]

**Ký hiệu:** ⬜ Chưa làm · 🟡 Đang làm · ✅ Xong · ⛔ Bị chặn (ghi chặn bởi gì) · ⚫ Bỏ (ghi lý do)

## 📊 Tổng quan (2026-12-15)

| Nhóm | Xong / tổng | Trạng thái | Đang chặn |
|---|---|---|---|
| P1 Khởi tạo repo | 6 / 9 | 🟡 | Gói Team (P1-07) |
| S0 Chuẩn bị | 4 / 5 | ✅ | S0-2 hoãn (TD-01), S0-3 chuyển sang S0b |
| S0b Domain, DNS | 7 / 7 | ✅ | - |
| S1 Code pipeline | 0 / 12 | ⬜ | - |
| S2 Máy 6 | 0 / 9 | ⬜ | S0, S1 |
| S3 Máy 4 | 1 / 8 | 🟡 | S3-0 chờ Lam (danh sách user, giờ chuyển) |
| S4 Máy 1, 2, 3 | 0 / 6 | ⬜ | S2, S3 |
| S5 Máy 5 | 0 / 5 | ⬜ | S0, S1-10, TD-01 |
| S6 Kiểm đầu cuối | 0 / 7 | ⬜ | S4 |
| S7 Datadog | 0 / 9 | ⬜ | S1-11; agent theo máy |
| S8 Xem DB (desktop) | 0 / 6 | ⬜ | S2, S1-12 |
| PQ | 15 / 16 | 🟡 | PQ-804 (chỉ nghiệp vụ PMS) |

## P1. Khởi tạo repo

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| P1-01 | Tạo 11 repo private, `develop` mặc định, PR template, chỉ merge commit | Claude, người dùng | ✅ | 2026-12-12 | PR #1 mỗi repo |
| P1-02 | Scaffold 9 repo Spring (Initializr, L1, Feign, security nền) | Claude | ✅ | 2026-12-12 | PR #1 |
| P1-03 | Init frontend `pps-provider-client` (Vite, branding, i18n, mock auth) | Claude | ✅ | 2026-12-12 | Commit `fcda3d2` |
| P1-04 | Dockerfile, healthcheck, user không root | Claude | ✅ | 2026-12-12 | CI `docker build` xanh |
| P1-05 | CI trên PR và khi merge (11 repo) | Claude | ✅ | 2026-12-12 | 11/11 run `success` |
| P1-06 | Compose local `pps-deploy` | Claude | ✅ | 2026-12-12 | `pps-deploy` PR #1 |
| P1-07 | Chặn push thẳng `develop`, `main` | Người dùng | ⛔ | | Chờ gói Team, [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/03-branch-protection\|03]] |
| P1-08 | Merge `chore/split-config-profiles` (9 repo, `pps-deploy`) | Claude PR, người dùng merge | ⬜ | | Gộp vào S1-01 |
| P1-09 | Chạy cả stack Compose local trên laptop | Người dùng | ⛔ | | Ổ C đầy, WSL 4 GB |

## S0. Chuẩn bị ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/02-guide-s0-prepare\|Guide]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S0-1 | SSH được `m4`, `m5`, `m6` (fingerprint đã so) | Người dùng | ✅ | 2026-12-15 | User `bachluong` (sudo không mật khẩu, chưa nhóm `docker`); host key `m5`, `m6` so qua tailnet; 10 máy online trên tailnet |
| S0-2 | User, sudo `minh` trên `m5` (T8) | Người dùng | ⏸ | | Ghi nợ TD-01, TD-02 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-technical-debt\|Technical Debt]]), trả trước S5 |
| S0-3 | DNS: chuyển sang bước S0b (SD-1 → SD-7) | Người dùng | ⚫ | 2026-12-15 | Tách bước riêng |
| S0-4 | Token GHCR đọc, token dispatch (PQ-810) | Người dùng | ✅ | 2026-12-15 | `pps-ghcr-read` (classic, chỉ `read:packages`, hết hạn 2027-02-28): GHCR cấp quyền pull OK. `pps-deploy-dispatch` (fine-grained, chỉ `pps-deploy`, Contents RW, hết hạn 2027-03-31): đọc `pps-deploy` OK, repo khác 404. Cả hai ở `.local/secrets.env` |
| S0-5 | GitHub Secrets `pps-deploy` (7) và 10 repo service (1) | Người dùng | ✅ | 2026-12-15 | SSH `deploy` Máy 1, 2, 3 OK (có nhóm docker); `.local/known_hosts_ci` từ host key đã xác minh, khớp khóa đang chạy; 7 secret `pps-deploy`, `PPS_DEPLOY_DISPATCH_TOKEN` 10/10 repo service; kiểm bằng `gh secret list` |
| S0-6 | Báo kênh squad: owner Máy 4, nhờ mở 443, 9093 | Người dùng | ✅ | 2026-12-15 | Đã báo Lam (Kafka PP dựng lại, Caddy CP sang `:9443`), DNS bàn giao ở SD-7. Không cần mở cổng: 443 Máy 4 đã mở; 9093 chỉ trong tailnet, không mở ra Internet |

## S0b. Domain và DNS ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/08-guide-s0b-domain-dns\|Guide]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| SD-1 | Xóa 5 bản ghi GitHub Pages cũ (4 A `@`, CNAME `www`); gỡ custom domain ở repo `lbibi1805-dot.github.io` | Người dùng | ✅ | 2026-12-15 | 5 bản ghi GitHub Pages đã xóa (ảnh Namecheap). Gỡ custom domain ở repo `lbibi1805-dot.github.io`: chưa xác nhận |
| SD-2 | 6 bản ghi A: `app-pp`, `api-pp`, `pms`, `@`, `www`, `api-cp`, TTL 5 phút | Người dùng | ✅ | 2026-12-15 | Kiểm 2026-12-15 qua DNS Google: 6 tên trỏ đúng IP trong `.local/hosts.env` |
| SD-3 | Bản ghi CAA `letsencrypt.org` | Người dùng | ✅ | 2026-12-15 | Kiểm 2026-12-15 qua DNS Google: `0 issue "letsencrypt.org"` |
| SD-4 | Mail, DNSSEC, auto-renew để đúng như guide §3 bước 5 | Người dùng | ✅ | 2026-12-15 | No Email Service (máy chủ Namecheap hết MX, SPF); DNSSEC, Dynamic DNS tắt; AUTO-RENEW tắt; WithheldforPrivacy bật |
| SD-5 | `nslookup` ra đúng IP, env pool `PP_FE_ORIGIN`, `PP_API_BASE_URL` khớp | Người dùng | ✅ | 2026-12-15 | 7 tên đúng qua `dns.google`, CAA có, MX không; env pool `PP_FE_ORIGIN`, `PP_API_BASE_URL` đúng giá trị, người dùng sửa trạng thái "Đã điền" |
| SD-6 | Bản ghi `app-cp` (IP public Máy 3 CP) | Người dùng | ✅ | 2026-12-15 | Kiểm 2026-12-15 qua DNS Google: `app-cp` trỏ đúng IP public Máy 3 CP |
| SD-7 | Gửi CP tin bàn giao (§4.2): `api-cp` sau Edge ở Caddy CP `:9443`, CP tự lấy chứng chỉ | Người dùng | ✅ | 2026-12-15 | Người dùng đã gửi CP tin bàn giao |

## S1. Code pipeline ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/01-cicd-design#6. Codebase phải sửa (rà ngày 2026-12-15)\|Thiết kế §5, §6]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S1-01 | PR tách profile, bỏ `dev`, Eureka theo IP Tailscale, Discovery 2 peer (C1 → C3) | Claude PR, người dùng merge | ⬜ | | 9 repo, PQ-811 |
| S1-02 | Dockerfile build native, runtime `arm64` | Claude PR | ⬜ | | 10 repo |
| S1-03 | `ci.yml` job `publish` (GHCR `sha-<7>`) và dispatch | Claude PR | ⬜ | | 10 repo |
| S1-04 | Frontend build với `api-pp.roomscanner.me` | Claude PR | ⬜ | | |
| S1-05 | `pps-deploy`: `machines/*` (gồm `m4-shared/kafka` theo mẫu Lam), `scripts/*`, `deploy.yml`, `.secrets/` gitignore, hook | Claude PR | ⬜ | | |
| S1-06 | Biến mới vào DevOps registry | Claude | ⬜ | | |
| S1-07 | Kiểm: `publish` xanh, image `arm64` trên GHCR, `deploy` được gọi | Người dùng | ⬜ | | Thử bằng `pps-rating-service` |
| S1-08 | TLS Redis, ES bằng SSL bundle CA nội bộ (C4) | Claude PR | ⬜ | | Account, Search, Booking, Gateway |
| S1-09 | Gateway: CORS `PP_FE_ORIGIN`, trusted proxies (C8) | Claude PR | ⬜ | | |
| S1-10 | Skeleton Shared PMS `pms-service/` trong `pms-master`, Dockerfile, CI tag `pms-v*`, `machines/m5` | Claude PR, người dùng merge | ⬜ | | Báo các squad trước khi merge (repo chung) |
| S1-11 | `pps-deploy/monitoring/datadog/`: compose agent (`mem_limit 320m`, bật log container PP, tắt APM, process, lọc container Máy 4, 5), `http_check` Máy 1, dashboard JSON | Claude PR, người dùng merge | ⬜ | | PQ-814 |
| S1-12 | `scripts/create-readonly.sh`: `pp_readonly` 15 PostgreSQL, Redis ACL `readonly`, ES `viewer` | Claude PR, người dùng merge | ⬜ | | PQ-815 |

## S2. Máy 6 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/03-guide-s2-m6-database\|Guide]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S2-1 | Xem máy, nới đĩa nếu cần | Người dùng | ⬜ | | |
| S2-2 | Cài Docker, Compose (`arm64`) | Người dùng | ⬜ | | |
| S2-3 | Tường lửa Tailscale, `vm.max_map_count`, `/opt/pps/m6` | Người dùng | ⬜ | | |
| S2-4 | Chứng chỉ TLS Máy 6 (ký trên laptop) | Người dùng | ⬜ | | |
| S2-5 | Mật khẩu, `.env`, chép `machines/m6`; env pool STT 20, 24, 25 | Người dùng | ⬜ | | |
| S2-6 | Bật 15 PostgreSQL, 4 Redis, ES, tất cả `healthy`, chỉ nghe `100.x` | Người dùng | ⬜ | | |
| S2-7 | `check-m6.sh m1`: 20 dòng `OK` | Người dùng | ⬜ | | |
| S2-8 | Cập nhật runbook Máy 6, env pool | Người dùng | ⬜ | | |
| S2-9 | Backup hằng ngày lên R2 (W8) | Claude code, người dùng chạy | ⛔ | | Chờ T7 (tài khoản R2) |
| S2-10 | Xem dữ liệu DB: chuyển sang bước S8 | Người dùng | ⚫ | 2026-12-15 | Tách bước riêng |

## S3. Máy 4 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/04-guide-s3-m4-shared\|Guide]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S3-0 | CP (Lam): gửi danh sách user Kafka CP cần; hẹn **một** giờ chuyển: CP đổi sang Kafka PP và tắt `cp-kafka-tmp`, Caddy CP sang `:9443` | Người dùng hỏi Lam | 🟡 | 2026-12-15 | Lam 2026-12-15: Kafka tạm chỉ để test, đề nghị PP dựng lại rồi cấp access (PQ-816 cập nhật). Chưa có danh sách user, chưa hẹn giờ |
| S3-1 | Xem máy, cổng CP đang dùng; chốt hệ điều hành (T6) | Người dùng | ✅ | 2026-12-15 | Oracle Linux 9.8, Docker có, 8 container CP; CP chiếm 80, 443 (Caddy tạm), 9093 (Kafka tạm), 8762 (Eureka CP) |
| S3-2 | Docker, tường lửa 443, 9093; security list (anh Ngọc) | Người dùng, anh Ngọc | ⛔ | | Chờ S3-0 |
| S3-3 | Chứng chỉ, mật khẩu, chép `m4-shared`; env pool STT 15, 27 | Người dùng | ⬜ | | |
| S3-4 | Kafka chung PP (mẫu từ cấu hình Lam, CA nội bộ PP) chạy thử cổng 9094; user `pp`, user CP; `check-kafka.sh` OK; giờ hẹn chuyển về 9093 | Người dùng | ⬜ | | Báo squad trước 30 phút |
| S3-5 | Eureka PP 2 peer (8771, 8772), Gateway PP `healthy` | Người dùng | ⬜ | | Cách deploy theo PQ-807 |
| S3-6 | Edge chạy thử cổng phụ; giờ hẹn: Caddy CP sang 9443, Edge giữ 443; Caddy `api-pp` có chứng chỉ | Người dùng | ⬜ | | PQ-809, T4 |
| S3-7 | Cập nhật runbook Máy 4, env pool STT 8, 29; gửi CP chứng chỉ CA | Người dùng | ⬜ | | |

## S4. Máy 1, 2, 3 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/05-guide-s4-app-machines\|Guide]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S4-1 | User `deploy` dùng được trên 3 máy | Người dùng | 🟡 | | 2026-12-15: user `deploy` đã có trên Máy 1, 2, 3; chưa thử đăng nhập bằng `pps_gha_deploy` |
| S4-2 | `ENV_M1` → `ENV_M3` (0 biến thiếu) | Người dùng | ⬜ | | |
| S4-3 | Deploy lần đầu 7 service và frontend, tất cả `healthy` | Người dùng | ⬜ | | Link run |
| S4-4 | `https://app-pp.roomscanner.me` mở được, chứng chỉ hợp lệ | Người dùng | ⬜ | | |
| S4-5 | Merge `main` tự deploy; thử rollback tay | Người dùng | ⬜ | | Thử bằng `pps-rating-service` |
| S4-6 | Cập nhật runbook CI/CD, board, báo kênh squad | Người dùng | ⬜ | | |

## S5. Máy 5 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/06-guide-s5-m5-pms\|Guide]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S5-1 | Quyền `minh`, Docker, tường lửa | Người dùng, Tran Nhat Minh | ⬜ | | 2026-12-15: Oracle Linux 9.8, chưa có Docker |
| S5-2 | PostgreSQL, Redis PMS `healthy` | Tran Nhat Minh | ⬜ | | |
| S5-3 | User `deploy` Máy 5, secret `DEPLOY_SSH_HOST_M5`, `ENV_M5`, token dispatch cho `pms-master` | Người dùng | ⬜ | | |
| S5-4 | Mở 443 Máy 5 (PQ-812) | Người dùng, anh Ngọc | ⬜ | | |
| S5-5 | Deploy skeleton `pms-v0.1.0`, `pms.roomscanner.me` trả `UP`, gửi link squad đối tác | Người dùng | ⬜ | | Nghiệp vụ chờ PQ-804 |

## S6. Kiểm đầu cuối ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/07-monitoring\|Theo dõi]])

| ID | Việc | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|
| S6-1 | Frontend tải được | ⬜ | | |
| S6-2 | Gateway `UP` qua `api-pp` | ⬜ | | |
| S6-3 | Gateway gọi được service | ⬜ | | |
| S6-4 | Eureka đủ 7 service, 3 service có 2 instance | ⬜ | | |
| S6-5 | Kafka produce, consume | ⬜ | | |
| S6-6 | Database 20 dòng `OK` | ⬜ | | |
| S6-7 | Rolling deploy không làm lỗi request | ⬜ | | Bằng chứng GĐ3 → issue, Roadmap §5 |

## S7. Datadog ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/09-guide-s7-datadog\|Guide S7]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| DD-1 | Ghi `DD_SITE`, gói, ngày hết trial; xem ưu đãi sinh viên (6 host > 5 của gói Free) | Người dùng | ⬜ | | |
| DD-2 | API key `pps-agent-main` vào `.local/secrets.env` | Người dùng | ⬜ | | |
| DD-3 | Agent Máy 1, 2, 3 | Người dùng | ⬜ | | Sau S1-11 |
| DD-4 | Agent Máy 6 | Người dùng | ⬜ | | Sau S2-2 |
| DD-5 | Agent Máy 4, 5 (báo CP trước) | Người dùng | ⬜ | | Sau S3-2, S5-1 |
| DD-6 | Infrastructure List đủ 6 host, integration Docker | Người dùng | ⬜ | | |
| DD-7 | Dashboard `PPS Main - Overview` | Người dùng | ⬜ | | |
| DD-8 | 5 monitor, thử nhận email | Người dùng | ⬜ | | |
| DD-9 | Log: thấy dòng `System.out.println` của một service trong Logs Explorer, Live Tail; đặt retention ngắn nhất | Người dùng | ⬜ | | |

## S8. Xem dữ liệu DB ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/10-guide-db-viewer\|Guide S8]])

| ID | Việc | Ai | Trạng thái | Ngày | Bằng chứng, ghi chú |
|---|---|---|---|---|---|
| S8-1 | `create-readonly.sh m6`: 20 dòng `OK readonly`; mật khẩu, CA vào `.local/` | Người dùng | ⬜ | | Sau S2, S1-12 |
| S8-2 | Cài pgAdmin 4 desktop, đặt master password | Người dùng | ⬜ | | |
| S8-3 | Server đầu tiên qua SSH Tunnel, TLS, mở được `flyway_schema_history` | Người dùng | ⬜ | | |
| S8-4 | Nhóm `PPS Máy 6` đủ 15 server | Người dùng | ⬜ | | |
| S8-5 | Redis Insight 4 Redis | Người dùng | ⬜ | | |
| S8-6 | Elasticsearch: `_cat/indices` qua đường hầm | Người dùng | ⬜ | | |

## PQ

| PQ | Nội dung ngắn | Trạng thái |
|---|---|---|
| PQ-801, 802, 803, 805, 806 | Group, tên frontend, Gateway/Eureka riêng, bản Boot, font Thái | ✅ 2026-12-12 |
| PQ-804 | Cấu trúc nghiệp vụ `pms-master` (skeleton được init trước, 2026-12-15) | ⏸ Pending |
| PQ-812 | Mở 443 Máy 5 cho mọi IP trong đợt skeleton | ✅ 2026-12-15 |
| PQ-813 | Vị trí `pms-service/`, stack, tag `pms-v*` | ✅ 2026-12-15 |
| PQ-814 | Phạm vi Datadog (số đo, container, HTTP check, **log**; tắt APM) | ✅ 2026-12-15 |
| PQ-815 | Xem DB bằng app desktop (pgAdmin 4) qua đường hầm SSH, user chỉ đọc | ✅ 2026-12-15 |
| PQ-816 | Máy 4: PP dựng Kafka chung (mẫu cấu hình Lam, 1 user `pp`), Edge 443 cách B (Caddy CP sang 9443), Eureka PP 8771, 8772 | ✅ 2026-12-15 |
| PQ-807 | Gateway, Eureka PP qua CI trên Máy 4 | ✅ 2026-12-15 |
| PQ-808 | Health check khi deploy | ✅ 2026-12-15 |
| PQ-809 | Chứng chỉ HTTPS bằng Caddy | ✅ 2026-12-15 |
| PQ-810 | Token GHCR, dispatch | ✅ 2026-12-15 |
| PQ-811 | Bỏ profile `dev` | ✅ 2026-12-15 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/00-index|Pending Questions]]
- [[sandbox/status-tracking|Status Tracking (repo master)]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|PLAN-M2-01 Roadmap]]
