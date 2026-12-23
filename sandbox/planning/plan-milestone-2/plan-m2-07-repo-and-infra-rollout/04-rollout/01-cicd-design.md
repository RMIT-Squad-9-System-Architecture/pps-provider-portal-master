---
id: PLAN-M2-07-04-01
tags: [planning, milestone-2, deployment, cicd, github-actions, ghcr, devops, pps]
aliases: [Thiết kế CI/CD M2, CI/CD Design]
created: 2026-12-15
updated: 2026-12-24
---
# 🔁 Thiết kế CI/CD và việc code ở S1

> [!abstract] Tóm tắt
> Merge vào `main` của một repo service → CI build image `linux/arm64`, đẩy GHCR với tag `sha-<7>` → báo repo `pps-deploy` → workflow `deploy.yml` SSH bằng user `deploy`, đồng bộ Compose và `.env` của máy, kéo image, chờ healthcheck, lỗi thì quay về tag cũ; Máy 1 xanh rồi mới tới Máy 2 (R3, R4). Hạ tầng (Máy 6, Kafka và Edge Proxy ở Máy 4, Máy 5) **không** qua CI: Compose nằm trong `pps-deploy`, người dùng chạy tay theo guide (C5, R6).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/00-index|Rollout]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/02-guide-s0-prepare|02 Guide S0]]

> [!note] Runner đã đổi từ 2026-12-23
> Luồng dưới đây giữ nguyên, nhưng job không còn chạy trên `ubuntu-latest`: gói Free của org hết phút GitHub Actions, 13 repo PP chuyển sang runner tự host `pp-m3-runner` trên Máy 3 (biến repo `PP_RUNNER`). Build image không dùng QEMU, cache build nằm trên Máy 3. Chi tiết và cách đổi lại: [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/00-index|PLAN-M2-18]].

## 1. Luồng

```mermaid
flowchart LR
    PR["PR vào main<br/>CI xanh (R2)"] --> M["main"]
    M --> B["publish: buildx arm64<br/>GHCR :sha-7"]
    B --> X["dispatch → pps-deploy"]
    X --> M1["Máy 1: pull, up,<br/>chờ healthy"]
    M1 -- "xanh" --> M2["Máy 2"]
    M1 -- "đỏ" --> RB["về tag cũ, dừng"]
    M2 --> S["tóm tắt run (R7)"]
    style M fill:#1F618D,stroke:#154360,color:#ffffff
    style RB fill:#fadbd8,stroke:#c0392b,color:#1a1a1a
    style S fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

Chỉ một nhánh `main` (PQ-817, 2026-12-15): **merge PR là deploy**, không có `develop`.

| Service | Máy, theo thứ tự rolling | Qua CI |
|---|---|---|
| account, booking, search | `m1` → `m2` | ✅ |
| catalogue, rating | `m1` | ✅ |
| event-notification, pms-integration | `m2` | ✅ |
| provider-client | `m3` | ✅ |
| gateway, discovery (2 peer, lần lượt) | `m4` | ✅ (PQ-807; cần user `deploy` trên Máy 4) |
| pms (2 bản `pms-1`, `pms-2`) | `m5` | ✅ chỉ khi đẩy tag `pms-v*` (R6), không theo `main` |
| Kafka, Edge Proxy (Máy 4); database (Máy 6); PostgreSQL, Redis của PMS (Máy 5) | - | ❌ chạy tay theo guide |

## 2. File trong `pps-deploy`

```
pps-deploy/
├── local/                      # Compose local (đã có)
├── machines/
│   ├── m1/ compose.yaml, env.example          # CI đồng bộ lên /home/deploy/pps
│   ├── m2/ compose.yaml, env.example
│   ├── m3/ compose.yaml, Caddyfile, env.example   # Caddy: app-pp; roomscanner.me, www chuyển sang app-pp (Guide S0b)
│   ├── m4/ compose.yaml, Caddyfile, env.example        # phần PP: eureka-1, eureka-2, gateway, caddy-api
│   ├── m4-shared/ kafka/ (mẫu cấu hình Lam, CA PP), edge/nginx.conf # Kafka chung, Edge Proxy (tay)
│   ├── m5/ compose.yaml, Caddyfile, env.example         # pms-1, pms-2, Caddy (CI); PostgreSQL, Redis (tay)
│   └── m6/ compose.yaml, init/, env.example             # 15 PostgreSQL, 4 Redis, ES (tay)
├── monitoring/datadog/   compose.yaml, conf.d/http_check.d/, dashboard-pps-main.json   # S1-11, cài tay theo Guide S7
├── scripts/
│   ├── remote-deploy.sh   # chạy trên VM: pull, up, chờ healthy, rollback
│   ├── gen-secrets.sh     # laptop: sinh mật khẩu vào .secrets/<máy>.env
│   ├── sign-cert.sh       # laptop: ký chứng chỉ bằng CA nội bộ PP
│   ├── build-env.sh       # laptop: ghép env.example + .secrets → .secrets/env-<máy>, báo biến thiếu
│   ├── check-m6.sh        # laptop: kiểm 15 PostgreSQL, 4 Redis, ES từ một máy app qua Tailscale
│   ├── check-kafka.sh     # laptop: produce, consume thử bằng user SCRAM
│   └── status.sh          # laptop: container, RAM, đĩa của m1 → m6
├── .secrets/              # gitignore, chỉ trên laptop người chạy
└── .github/workflows/ ci.yml (có), deploy.yml (mới)
```

`env.example` chỉ có tên biến (theo [[technical-documents/devops/00-index|DevOps registry]]), không có giá trị. Hook của `pps-deploy` chặn IP, khóa, token như repo master.

## 3. Secret

| Secret | Repo | Nội dung | Ai tạo |
|---|---|---|---|
| `DEPLOY_SSH_KEY` | `pps-deploy` | Private key `gha-pps-deploy` | Luong Chi Bach |
| `DEPLOY_SSH_KNOWN_HOSTS` | `pps-deploy` | Dòng `ssh-ed25519` của Máy 1 → 3 (và 4 nếu PQ-807) | Env pool STT 34 |
| `DEPLOY_SSH_HOST_M1` → `_M3` (`_M4`) | `pps-deploy` | IP public | Env pool STT 33 |
| `GHCR_READ_USER`, `GHCR_READ_TOKEN` | `pps-deploy` | Classic PAT chỉ `read:packages` (GHCR không nhận fine-grained token) | Luong Chi Bach (PQ-810) |
| `ENV_M1` → `ENV_M4` | `pps-deploy` | Nội dung `.env` từng máy (nhiều dòng), ghép từ env pool | Luong Chi Bach |
| `PPS_DEPLOY_DISPATCH_TOKEN` | 10 repo service | Fine-grained PAT, chỉ repo `pps-deploy`, quyền Contents: Read and write | Luong Chi Bach (PQ-810) |

Image đẩy bằng `GITHUB_TOKEN` (`packages: write`), không cần secret thêm.

## 4. Quy ước trên VM

| Mục | Giá trị |
|---|---|
| Thư mục CI | `/home/deploy/pps/`: `compose.yaml`, `.env` (`chmod 600`), `tags.env` (tag đang chạy từng service), `tags.prev.env` |
| Thư mục chạy tay | `/opt/pps/<stack>/` (ví dụ `/opt/pps/m6`), chủ là `bach` |
| Image | `ghcr.io/rmit-squad-9-system-architecture/<repo>:sha-<7>`, không `latest` |
| Healthcheck | Healthcheck trong Dockerfile (`/actuator/health` = `UP`; frontend `/`). `remote-deploy.sh` chờ trạng thái `healthy` tối đa 240 giây (PQ-808, thay T2) |
| Rollback tự động | Không `healthy` → ghi lại tag cũ, `docker compose up -d <service>`, workflow đỏ, dừng trước máy kế |
| Rollback tay | Chạy `deploy.yml` bằng nút **Run workflow**, nhập service và tag cũ |
| Cổng | Service publish vào IP Tailscale của máy (`${HOST_TS_IP}:8081:8081`), không `0.0.0.0` |
| Eureka | Service đăng ký bằng IP Tailscale: `eureka.instance.prefer-ip-address: true`, `ip-address: ${HOST_TS_IP}` |
| RAM | Máy 1, 2 (6 GB): mỗi service `mem_limit: 768m`, JVM `MaxRAMPercentage=75` |
| Dọn | `docker image prune -f` sau deploy xanh |

## 5. Việc code ở S1 (Claude mở PR, người dùng merge)

| # | Việc | Repo |
|---|---|---|
| 1 | Mở PR `chore/split-config-profiles`, bỏ `application-dev.yaml`; `application-prod.yaml` thêm Eureka theo IP Tailscale | 9 repo Spring, `pps-deploy` |
| 2 | Dockerfile: stage build `FROM --platform=$BUILDPLATFORM` để Maven, npm chạy native, chỉ stage runtime là `arm64` (build nhanh, không giả lập cả Maven) | 10 repo |
| 3 | `ci.yml`: job `publish` khi push `main` (QEMU + buildx `linux/arm64`, đẩy GHCR `sha-<7>`), rồi dispatch sang `pps-deploy` | 10 repo |
| 4 | Frontend: `VITE_API_BASE_URL=https://api-pp.roomscanner.me/api/v1` khi build ở `publish` | `pps-provider-client` |
| 5 | `machines/m1` → `m6`, `m4-shared`, `env.example`, `scripts/*`, `deploy.yml`, `.gitignore` `.secrets/`, hook | `pps-deploy` |
| 6 | Biến mới (`HOST_TS_IP`, `ENV_M*`, `GHCR_READ_*`, `PPS_DEPLOY_DISPATCH_TOKEN`) vào DevOps registry | Repo master |

**Kiểm sau S1:** PR thử vào `main` của `pps-rating-service` → tab Actions có `publish` xanh, GHCR có image `sha-<7>` kiến trúc `arm64` (`docker buildx imagetools inspect`), `pps-deploy` có một run `deploy` (đỏ là đúng nếu S4 chưa làm).

## 6. Codebase phải sửa (rà ngày 2026-12-15)

Rà 11 repo trong `codebase/` (nhánh `chore/split-config-profiles` của 9 repo Spring, `develop` của frontend):

| # | Repo | Hiện trạng | Phải sửa | Mã |
|---|---|---|---|---|
| C1 | 9 repo Spring, `pps-deploy` | Nhánh tách profile chưa mở PR; còn `application-dev.yaml`; comment ghi "10 GCP VMs", "dev (develop branch)" | Mở PR, xóa profile `dev`, sửa comment theo Oracle, một môi trường `main` | S1-01 |
| C2 | 7 service, Gateway | `eureka.instance.prefer-ip-address: true` nhưng không đặt IP: trong container sẽ đăng ký IP Docker `172.x`, máy khác không gọi được | `application-prod.yaml`: `eureka.instance.ip-address: ${HOST_TS_IP}` | S1-01 |
| C3 | `pps-discovery-service` | Chỉ chạy 1 instance (`register-with-eureka: false`), chưa có peer | Profile `prod`: 2 peer cùng Máy 4 (**8771, 8772**, PQ-816; 8762 là Eureka CP), đăng ký và lấy registry của nhau, `defaultZone` trỏ peer kia, IP Tailscale | S1-01 |
| C4 | Account, Search, Booking, Gateway (Redis); Search (ES) | Kết nối Redis, ES chưa TLS, chưa tin CA nội bộ | SSL bundle `pp-internal` đọc `PP_INTERNAL_CA_CERT`; Redis `rediss://` dùng bundle; ES `https` dùng bundle. PostgreSQL không đổi code: URL thêm `sslmode=verify-full&sslrootcert=/etc/pps/tls/ca.crt`, Compose mount CA | S1-08 |
| C5 | 10 repo | Dockerfile: stage build chạy theo kiến trúc đích (giả lập ARM thì Maven, npm rất chậm) | `FROM --platform=$BUILDPLATFORM ... AS build`; CI kiểm image runtime có bản `arm64` | S1-02 |
| C6 | 10 repo | `ci.yml` chỉ `verify`, `docker build`, không đẩy image | Job `publish` khi push `main`, dispatch sang `pps-deploy` | S1-03 |
| C7 | `pps-provider-client` | `VITE_API_BASE_URL` mặc định `http://localhost:8080`; Gateway hiện chỉ có route tự động `/<tên service>/**`, chưa có `/api/v1` | Build arg `https://api-pp.roomscanner.me` (thêm `/api/v1` khi Gateway có route đó) | S1-04 |
| C8 | `pps-gateway-service` | Chưa có CORS cho `PP_FE_ORIGIN`, chưa tin `X-Forwarded-For` từ Caddy (`TRUSTED_PROXY_CIDRS`) | CORS toàn cục theo `PP_FE_ORIGIN`; trusted proxies theo `TRUSTED_PROXY_CIDRS` | S1-09 |
| C9 | `pps-deploy` | `.gitignore` chưa chặn `.secrets/`, chưa có hook chặn IP, secret | Thêm `.secrets/`, `.githooks/pre-commit` như repo master | S1-05 |
| C10 | `pms-master` | Chỉ có tài liệu, chưa có code | Init skeleton `pms-service/` (§7; 2026-12-17 tách thành repo `pms-service`, PQ-818), CI theo tag `pms-v*`; cấu trúc nghiệp vụ vẫn chờ PQ-804 | S1-10 |

Không cần sửa: datasource, Kafka `SASL_SSL` ở `application-prod.yaml` đã đọc từ biến; Search đã tắt health Elasticsearch (fallback S4); Dockerfile đã có healthcheck, user không root.

## 7. Skeleton Shared PMS (người dùng yêu cầu 2026-12-15)

Design PMS chưa chốt (PQ-804) nhưng cần host sớm để Squad 10, Squad 4 và PMS Integration của PP gọi thử. Skeleton chỉ có phần không phụ thuộc design; nghiệp vụ thêm sau khi PQ-804 chốt.

| Mục | Đã chốt (PQ-813, PQ-812; Luong Chi Bach 2026-12-15) |
|---|---|
| Vị trí | Repo private [`pms-service`](https://github.com/RMIT-Squad-9-System-Architecture/pms-service) (PQ-818, 2026-12-17; trước đó là thư mục `pms-service/` của `pms-master`, vault tài liệu chung **public**). `pms-master` clone code vào `codebase/pms-service` |
| Stack | Spring Boot 4.2.0, Java 21, Maven, group `com.roomscanner`, package `com.roomscanner.pms` (PQ-801); Web, Validation, Actuator, springdoc OpenAPI. **Không** Eureka, Feign (PMS là hệ thống ngoài). Chưa có DB: JPA, Flyway thêm khi có design |
| Endpoint | `GET /actuator/health`; `GET /api/v1/status` (tên, version, instance); `/v3/api-docs`, `/swagger-ui.html` để squad khác xem hợp đồng khi có |
| Port | 9000 |
| CI | `.github/workflows/ci.yml` của repo `pms-service`: PR → `verify`, `docker build`; merge → `verify`; đẩy tag `pms-v0.1.0` → build `arm64`, GHCR `pms-service:pms-v0.1.0`, dispatch deploy |
| Máy 5 | `pms-1`, `pms-2` sau Caddy (`pms.roomscanner.me`, chia tải, tự lấy chứng chỉ); deploy bằng user `deploy` trên Máy 5 |
| Gọi từ ngoài | PQ-812: đợt skeleton mở `443` cho mọi IP (skeleton không có dữ liệu); khi có dữ liệu thật thì giới hạn theo IP squad đối tác (T5) |
| Merge | PR vào `main` của `pms-service`, báo kênh chung các squad trước khi merge và trước khi đẩy tag (mọi squad dùng PMS) |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff#4.1. Quy tắc deploy (Luong Chi Bach chốt 2026-12-13, review PR #249)|HO-M2-01 §4.1 R1 → R9]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/01-cicd-pipeline|Runbook CI/CD (Luong Chi Bach)]]
- [[technical-documents/devops/00-index|DevOps registry]]
