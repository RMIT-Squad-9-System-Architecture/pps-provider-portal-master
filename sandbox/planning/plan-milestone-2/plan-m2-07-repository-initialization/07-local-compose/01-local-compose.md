---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, docker-compose]
aliases: [Local Compose]
created: 2026-12-12
updated: 2026-12-12
---
# 🧩 Compose local trong pps-deploy (§6.6)

> [!abstract] Tóm tắt
> PostgreSQL (15 database D05), Redis, Kafka, Elasticsearch 9.3.3, Mailpit, cùng 9 service và frontend build từ repo bên cạnh. Profile `infra` và `app`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/07-local-compose/00-index|Task 5 Compose]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 6.6. Compose local trong `pps-deploy`

`pps-deploy/local/docker-compose.yml`, với `.env.example`. Hạ tầng gọn cho máy cá nhân, **không** dựng đủ 15 PostgreSQL như Máy 6:

| Container | Image (đã ghim, 2026-12-12) | Thay cho | Ghi chú |
|---|---|---|---|
| `postgres` | `postgres:17.12` (Debian, có locale `en_US.UTF-8` cho D15 V2) | 15 PostgreSQL (D05) | **Một** instance, script init tạo đủ database theo tên D08 (`account_vn`, `account_th`, ..., `pms_integration`) để service giữ nguyên cấu hình nhiều datasource |
| `redis` | `redis:7.4.12-alpine` | 4 Redis | Một instance; DB 0 account routing, 1 revocation, 2 search cache, 3 booking routing |
| `kafka` | `apache/kafka:4.3.2` (KRaft, 1 broker) | Broker chung Máy 4 | `PLAINTEXT`, tự tạo topic khi dev. Hai listener: `kafka:29092` cho container, `localhost:9092` cho IDE |
| `elasticsearch` | `elasticsearch:9.3.3`, `discovery.type=single-node`, tắt security | ES Máy 6 | Heap 512 MB. **Đổi từ 8.x sang 9.x**: Boot 4.2 dùng client Elasticsearch đời 9, image Testcontainers của search-service cũng là 9.3.3. Ràng buộc đời 9.x đã ghi vào [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#2.2. Redis, Elasticsearch, object storage, backup\|D05 §2.2]] và D15 (AGENTS §3k) |
| ~~`s3`, `s3-init`~~ | ~~`rustfs/rustfs:1.0.7`~~ | Cloudflare R2 | **Bỏ 2026-12-12** (người dùng chốt): local gọi Cloudflare R2 thật, bucket `-local` ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/06-config-profiles#R2 gọi Cloudflare thật ở mọi môi trường\|§6.8]]). Trước đó dùng RustFS thay MinIO (MinIO ngừng phát hành image community) |
| `mailpit` | `axllent/mailpit:v1.35.0` | Email Service | Xem mail kích hoạt qua giao diện web |
| `discovery`, `gateway`, 7 service, `provider-client` | Build từ thư mục repo bên cạnh (`build: ../../pps-account-service`), tag `<repo>:local` | Image GHCR | |

- Profile Compose: hạ tầng thuộc `infra` và `app`, service thuộc `app`; `local/.env.example` đặt `COMPOSE_PROFILES=app`.
- Quy ước thư mục: mọi repo clone cạnh nhau trong `codebase/` để đường dẫn `build:` dùng được.
- Hướng dẫn dùng: [[technical-documents/devops/01-local-environment|Local Environment]].
