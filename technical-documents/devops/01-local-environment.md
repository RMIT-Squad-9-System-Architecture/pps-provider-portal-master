---
tags: [technical-documents, devops, docker, local, pps]
aliases: [Local Environment, Môi trường local]
created: 2026-12-12
updated: 2026-12-12
---
# 🖥️ Môi trường local (Docker Compose)

> [!abstract] TL;DR
> Cả Provider Portal chạy trên một laptop bằng Compose trong repo [`pps-deploy`](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy) (thư mục `local/`). Mỗi repo service tự build image từ Dockerfile của mình; `pps-deploy` chỉ ghép image và hạ tầng lại, không có code ứng dụng (PQ-704). Hạ tầng gọn hơn Máy 6: một PostgreSQL chứa đủ 15 database tên D05, một Redis chia DB index. Tên biến theo [[technical-documents/devops/00-index|DevOps registry]]. Đây **không** phải môi trường deploy: GHCR, `dev`/`prod`, TLS thuộc task deploy (PLAN-M2-07 §10).

**Điều hướng:** ⬆ [[technical-documents/devops/00-index|DevOps]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/00-index|PLAN-M2-07]] · Next → [[technical-documents/devops/02-domain-strategy|02 Domain Strategy]]

## 1. Repo và vai trò

| Repo | Trả lời câu hỏi | Có gì |
|---|---|---|
| `pps-*-service`, `pps-provider-client` | Phần mềm là gì, build ra image thế nào | Code, `Dockerfile`, `.env.example` của riêng service |
| `pps-deploy` | Image nào chạy ở đâu, với cấu hình gì | `local/docker-compose.yml`, `local/.env.example`, script tạo database. Sau này thêm Compose theo máy và môi trường |

Mọi repo clone cạnh nhau trong `pps-provider-portal-master/codebase/` để `build: ../../pps-<repo>` trong Compose dùng được.

## 2. Hướng dẫn setup local từ đầu

### 2.1. Cài đặt cần có

| Công cụ | Phiên bản | Kiểm bằng | Ghi chú |
|---|---|---|---|
| Git | 2.40 trở lên | `git --version` | Windows: Git for Windows (có Git Bash) |
| GitHub CLI | 2.x | `gh auth status` | Đăng nhập bằng tài khoản có quyền trong organization `RMIT-Squad-9-System-Architecture` (repo private) |
| JDK | **21** (Temurin khuyến nghị) | `java -version` | JDK mới hơn vẫn build được vì Maven biên dịch với `release 21` |
| Docker Desktop | 4.x, backend WSL 2 | `docker info` | Cần cho Compose và cho test Testcontainers (`./mvnw verify`) |
| Node.js | 22 | `node -v` | Chỉ cần khi chạy frontend bằng `npm run dev` |
| IDE | IntelliJ IDEA hoặc VS Code (Extension Pack for Java) | | Bật annotation processing cho Lombok |

Không cần cài Maven, PostgreSQL, Kafka hay Redis trên máy: mỗi repo có `mvnw`, hạ tầng chạy trong Docker.

### 2.2. Tài nguyên cho Docker

| Cấu hình Docker VM | Chạy được gì |
|---|---|
| 4 GB RAM, 2 CPU | Cả stack, nhờ JVM gọn trong Compose (§5.1); build lần đầu chậm |
| 6 GB RAM, 4 CPU trở lên (khuyến nghị) | Cả stack và IDE thoải mái |

Docker Desktop backend WSL 2 lấy giới hạn từ `%USERPROFILE%\.wslconfig`. Muốn tăng thì sửa file đó rồi chạy `wsl --shutdown` và mở lại Docker Desktop:

```ini
[wsl2]
memory=6GB
processors=4
```

### 2.3. Clone repo

Mọi repo phải nằm cạnh nhau trong `codebase/` của repo master (thư mục này bị Git ignore):

```bash
cd pps-provider-portal-master/codebase
ORG=RMIT-Squad-9-System-Architecture
for r in pps-provider-client pps-discovery-service pps-gateway-service \
         pps-account-service pps-catalogue-service pps-search-service \
         pps-booking-service pps-rating-service pps-event-notification-service \
         pps-pms-integration-service pps-deploy; do
  [ -d "$r" ] || gh repo clone "$ORG/$r"
done
```

Nhánh mặc định là `main` (PQ-817, 2026-12-15). Làm việc trên nhánh `feature/*` theo [[technical-documents/git-flow/01-branching-model|Branching Model]].

### 2.4. Chạy lần đầu

```bash
cd codebase/pps-deploy/local
cp .env.example .env                 # đổi mật khẩu nếu muốn; .env không commit
docker compose build discovery       # build từng service một lần đầu (§6), lặp cho các service còn lại
docker compose up -d                 # cả stack (COMPOSE_PROFILES=app trong .env)
docker compose ps                    # đợi mọi service "healthy"
```

Lần đầu mỗi image tải dependency Maven bên trong container nên mất vài phút một image. Lần sau chỉ build lại layer code.

Kiểm stack theo §4. Thấy 7 service nghiệp vụ trong Eureka (Gateway chỉ đọc registry, không đăng ký) và `curl http://localhost:8080/actuator/health` (Gateway) trả `UP` là xong.

### 2.5. Làm việc hằng ngày

| Việc | Lệnh |
|---|---|
| Bật lại stack | `docker compose up -d` |
| Build lại một service sau khi sửa code | `docker compose up -d --build account` |
| Xem log | `docker compose logs -f account` |
| Dừng | `docker compose down` (giữ dữ liệu) |
| Xóa sạch dữ liệu (database, ES, S3) | `docker compose down -v` |
| Test một repo | `./mvnw verify` trong repo đó (cần Docker) |

### 2.6. Chạy một service bằng IDE để debug

1. Chỉ bật hạ tầng: `COMPOSE_PROFILES=infra docker compose up -d`. Nếu cần Eureka thì bật thêm `docker compose up -d discovery`.
2. Mở repo service trong IDE, chạy lớp `*ServiceApplication` (hoặc `./mvnw spring-boot:run`). Profile mặc định `local` (`application-local.yaml`) đã trỏ `localhost`: PostgreSQL 5432, Kafka 9092, Redis 6379, Eureka 8761. Compose local cũng chạy profile `local`, ghi đè host bằng biến; `dev`, `prod` dành cho deploy ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/01-init-summary#4. Profile Spring|PLAN-M2-07 §6.8]]).
3. Muốn đổi giá trị thì copy `.env.example` của repo thành `.env.local` và nạp vào run configuration của IDE.
4. Nếu service đó cũng đang chạy trong Compose thì dừng nó trước để khỏi trùng port: `docker compose stop account`.

Frontend: trong `pps-provider-client` chạy `npm ci && npm run dev` (http://localhost:5173), gọi Gateway ở `http://localhost:8080`.

## 2b. Chạy lệnh trên mọi repo: `scripts/pps-repos.sh`

Script bash ở repo master, tự tìm repo `codebase/pps-*` theo vị trí của script, nên đường dẫn đúng trên máy từng người (đổi bằng biến `PPS_CODEBASE`). Chạy ở gốc repo master bằng Git Bash, macOS hoặc Linux:

| Lệnh | Việc |
|---|---|
| `scripts/pps-repos.sh list` | Liệt kê repo và nhánh hiện tại |
| `scripts/pps-repos.sh checkout main` | Chuyển mọi repo sang nhánh; tạo nhánh theo dõi `origin` nếu chưa có |
| `scripts/pps-repos.sh update` | `git fetch --prune`, rồi `git pull --ff-only` nhánh hiện tại |
| `scripts/pps-repos.sh package` | Maven `package` (có test) |
| `scripts/pps-repos.sh check` | Maven `package -DskipTests`: chỉ kiểm build |
| `scripts/pps-repos.sh test` | Maven `test` |

Thêm `--only pps-rating-service,pps-account-service` để chạy vài repo. Repo lỗi hoặc không làm được (có thay đổi chưa commit, không có nhánh, không phải repo Maven) thì báo `FAIL` hoặc `SKIP` trên màn hình rồi chạy tiếp repo sau; cuối cùng in tổng kết, có repo `FAIL` thì mã thoát là 1. Log từng repo và `summary.log` ở `scripts/logs/<thời gian>-<lệnh>/` (gitignore). `package`, `test` cần Docker đang chạy (Testcontainers) và tốn RAM: máy yếu thì chạy `--only` từng repo. Frontend `pps-provider-client` không phải Maven nên bị bỏ qua ở ba lệnh build.

## 3. Container và thay thế so với Máy 6

| Container | Image | Port host | Thay cho (D15) | Ghi chú |
|---|---|---|---|---|
| `postgres` | `postgres:17.12` | 5432 | 15 PostgreSQL (D05 §2.1) | Một instance, một user; `init-databases.sql` tạo 15 database đúng tên D05; locale theo D15 V2 |
| `redis` | `redis:7.4.12-alpine` | 6379 | 4 Redis | DB 0 Account Routing, 1 Token Revocation, 2 Search Cache, 3 Booking Routing |
| `kafka` | `apache/kafka:4.3.2` | 9092 | Broker chung Máy 4 | KRaft một node, `PLAINTEXT`. Container dùng `kafka:29092`, IDE dùng `localhost:9092` |
| `elasticsearch` | `elasticsearch:9.3.3` | 9200 | ES Máy 6 | Single node, tắt security, heap 512 MB. Cùng đời 9 với client của Spring Boot 4.2 và image test |
| `mailpit` | `axllent/mailpit:v1.35.0` | 8025 (UI), 1025 (SMTP) | Email Service | Xem mail kích hoạt, thông báo |
| `discovery` | build `pps-discovery-service` | 8761 | Eureka PP (PQ-803) | Một instance; 2 peer là việc deploy |
| `gateway` | build `pps-gateway-service` | 8080 | Gateway PP | Route cụ thể dưới `/api/v1/**` (SDD Edge §2), tra instance qua Eureka |
| 7 service | build từng repo | 8081 → 8087 | Máy 1, 2 | Mỗi service một datasource (shard `global`); định tuyến shard làm ở task tính năng |
| `provider-client` | build `pps-provider-client` | 3000 | Máy 3 | `VITE_API_BASE_URL` truyền lúc build |

Port service theo [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/01-init-summary#2. Danh sách repo và port|PLAN-M2-07 §2]]. Host port 9000 để dành cho PMS. Ảnh gọi Cloudflare R2 thật với bucket `pp-room-images-local`, `pp-provider-logos-local`: điền `R2_ENDPOINT`, `R2_CATALOGUE_ACCESS_KEY_ID`, `R2_CATALOGUE_SECRET_ACCESS_KEY` vào `local/.env` (xin token local từ người giữ tài khoản R2, không commit).

## 4. Kiểm tra stack chạy đúng

| Kiểm tra | Cách |
|---|---|
| Service đã đăng ký | http://localhost:8761 (đăng nhập bằng `eureka-pp-gateway` / `EUREKA_PP_GATEWAY_PASSWORD`, mặc định local `change-me`; user này chỉ đọc) |
| Gọi service qua Gateway | `curl -X POST -H 'Content-Type: application/json' -d '{"email":"nobody@example.com","password":"x"}' http://localhost:8080/api/v1/auth/login` trả mã `INVALID_CREDENTIALS`; `AUTH_SERVICE_UNAVAILABLE` nghĩa là Account chưa đăng ký với Eureka |
| Frontend | http://localhost:3000 |
| Mail | http://localhost:8025 |

## 5. Khác biệt cố ý so với deploy

| Chủ đề | Local | Deploy (D15, PLAN-M2-01) |
|---|---|---|
| PostgreSQL | 1 instance, 1 user cho 15 database | 15 container, mỗi datasource một user ứng dụng và một user migration (BE-U03) |
| Redis | 1 instance, chia DB index, không mật khẩu | 4 instance, TLS, user theo service |
| Kafka | `PLAINTEXT`, tự tạo topic | `SASL_SSL`, principal theo service, ACL |
| Eureka | 1 instance, HTTP Basic | 2 peer, TLS |
| Image | Build từ code trên máy, tag `<repo>:local` | Kéo từ GHCR, tag `sha-<7>` (mốc sprint thêm `vX.Y.Z`) |
| Kho ảnh | Cloudflare R2, bucket `-local` | Cloudflare R2, bucket `-dev` / không hậu tố |

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/00-index|DevOps registry]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/00-index|PLAN-M2-07 Repository Initialization]]
- [[technical-documents/git-flow/02-environments-and-promotion|Environments & Promotion]]
- [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment]]
