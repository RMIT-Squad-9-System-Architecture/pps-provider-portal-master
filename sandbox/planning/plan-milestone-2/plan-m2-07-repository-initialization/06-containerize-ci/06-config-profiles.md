---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, devops, spring, config]
aliases: [Config Profiles, Spring Profiles per Environment]
created: 2026-12-12
updated: 2026-12-12
---
# ⚙️ Cấu hình Spring theo môi trường (§6.8)

> [!abstract] Tóm tắt
> Người dùng chốt ngày 2026-12-12: mỗi repo Spring có ba profile theo ba môi trường `local`, `dev`, `prod` (nhánh `main` chạy môi trường `prod`), mỗi profile một file `application-{profile}.yaml`. Profile `docker` cũ gộp vào `local`. Profile chỉ quyết định **service đọc giá trị nào**. `pps-deploy` vẫn giữ việc **dựng hạ tầng và bật các service**, nên profile không thay được repo đó.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/00-index|Task 4 Containerize]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 6.8. Ba profile theo môi trường

### Quyết định

| Mục | Nội dung |
|---|---|
| Lựa chọn | Ba file profile `local`, `dev`, `prod` cộng `application.yaml` dùng chung. Không có profile `docker` |
| Lý do | Một profile ứng với một môi trường của git flow ([[technical-documents/git-flow/02-environments-and-promotion\|Environments & Promotion]]: `develop` → `dev`, `main` → `prod`). Người đọc biết ngay cấu hình của môi trường nào nằm ở file nào |
| Đã loại | (1) Một file `application.yaml` chứa cả khối `on-profile: docker`, như bản init: chỉ có local, không thấy cấu hình dev/prod. (2) Giữ `docker` thành profile thứ tư: Compose gọn hơn, nhưng có hai profile cho cùng môi trường laptop. (3) Đặt tên file theo nhánh (`application-main.yaml`): lệch tên môi trường `prod` trong tài liệu git flow và DevOps registry |
| Ai chốt, ngày | Người dùng, 2026-12-12 (chọn `prod` thay cho `main`, gộp `docker` vào `local`) |
| Rationale | [[design-rationales/architecture-design-rationales/16-git-flow-and-environment-promotion-rationale#Cấu hình Spring theo môi trường\|Rationale 16 - Cấu hình Spring theo môi trường]] |

### Các file trong `src/main/resources/`

| File | Dùng khi | Chứa gì |
|---|---|---|
| `application.yaml` | Mọi profile | Phần chung: tên app, JPA, Feign, circuit breaker, actuator, port. Host và credential **không có giá trị mặc định** (`${PP_DB_ACCOUNT_GLOBAL_URL}`). Đặt `spring.profiles.default: local` |
| `application-local.yaml` | Laptop: IDE, test, Compose của `pps-deploy` | Giá trị mặc định trỏ `localhost` (PostgreSQL 5432, Kafka 9092, Redis 6379, Eureka 8761, Mailpit 1025). R2 không trỏ `localhost`: gọi Cloudflare R2 thật, bucket `pp-room-images-local` |
| `application-dev.yaml` | Nhánh `develop`, 1 VM ở tài khoản C (PQ-120) | Mức log `DEBUG` cho `com.roomscanner`; Discovery bật self preservation. Host và credential lấy từ biến môi trường |
| `application-prod.yaml` | Nhánh `main`, 10 VM GCP (D15) | Mức log `INFO`; 7 service dùng Kafka bật `SASL_SSL` với principal SCRAM riêng từng service (D15 V5, D06 Q3); Discovery bật self preservation |

```mermaid
flowchart TB
    B["application.yaml<br/>phần chung, host không có mặc định"]
    B --> L["local<br/>mặc định localhost"]
    B --> D["dev<br/>biến môi trường"]
    B --> P["prod<br/>biến môi trường, Kafka SASL_SSL"]
    L --> IDE["IDE, test"]
    L --> C["Compose pps-deploy<br/>ghi đè host bằng biến"]
    style B fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style L fill:#1F618D,stroke:#154360,color:#ffffff
    style D fill:#1F618D,stroke:#154360,color:#ffffff
    style P fill:#1F618D,stroke:#154360,color:#ffffff
    style IDE fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style C fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

### Quy tắc

1. **Thiếu biến thì không khởi động.** Ở `dev` và `prod`, quên truyền biến host hay credential thì service dừng ngay lúc khởi động, không âm thầm trỏ về `localhost`. Biến chưa dùng tới (khóa JWE, PayPal, Google, user SMTP) giữ mặc định rỗng ở `application.yaml` tới khi làm tính năng đó.
2. **Không đặt `SPRING_PROFILES_ACTIVE` thì chạy `local`.** IDE và test không cần đặt gì. Compose của `pps-deploy` đặt `SPRING_PROFILES_ACTIVE: local` cho rõ, và truyền tên host container qua biến: `PP_DB_*_URL`, `PP_KAFKA_BOOTSTRAP_SERVERS=kafka:29092`, `EUREKA_URLS=http://...@discovery:8761/eureka/`, `SMTP_HOST=mailpit`; `R2_ENDPOINT` và token R2 local lấy từ `local/.env`.
3. **Deploy đặt `dev` hoặc `prod`.** Giá trị biến của hai môi trường này do task deploy điền (§10), theo tên trong [[technical-documents/devops/00-index|DevOps registry]].
4. **Không có giá trị bí mật trong file profile.** File chỉ chứa tên biến; `docker history` và Git không thấy secret (§8).
5. **Test chạy profile `local`.** Testcontainers (`@ServiceConnection`) ghi đè datasource, Kafka, Redis nên test không phụ thuộc máy có hạ tầng hay không.

### Profile và `pps-deploy` làm hai việc khác nhau

| | File profile (trong repo service) | `pps-deploy` |
|---|---|---|
| Trả lời | Service này **đọc** giá trị nào ở môi trường này | Hệ thống gồm những container nào, khởi động theo thứ tự nào |
| Ví dụ | `datasource.url` lấy từ `PP_DB_ACCOUNT_GLOBAL_URL` | Bật PostgreSQL 17.12, tạo 15 database, chờ healthy rồi mới bật `account` |
| Phạm vi | Một service | 10 repo cộng PostgreSQL, Redis, Kafka, Elasticsearch, Mailpit |

Thêm profile giúp `pps-deploy` gọn hơn một chút (không phải lặp mọi giá trị mặc định), nhưng không bỏ được repo này: file profile không bật được PostgreSQL hay Kafka, và file compose dựng cả hệ thống không thuộc về service nào.

### R2 gọi Cloudflare thật ở mọi môi trường

| Mục | Nội dung |
|---|---|
| Lựa chọn | Cả `local` cũng gọi Cloudflare R2 thật; mỗi môi trường một bộ bucket riêng do người dùng tạo. Bỏ RustFS (`s3`, `s3-init`) khỏi `pps-deploy` |
| Lý do | RustFS chỉ giống R2 ở phần lõi S3 API (upload, download, list). Phần D19 dựa vào nhiều nhất là URL công khai, token theo bucket và CORS, đúng chỗ RustFS khác R2; test trên RustFS thì lỗi chỉ lộ ra ở `dev` |
| Đã loại | Giữ RustFS cho local (không kiểm được URL công khai, quyền, CORS); dùng chung bucket `dev` cho local (ảnh test lẫn với `dev`) |
| Trade-off | Code tính năng ảnh cần internet; mỗi thành viên cần token R2 local (không commit); ảnh test của cả team chung bucket local |
| Ai chốt, ngày | Người dùng, 2026-12-12 |

| Môi trường | Bucket ảnh phòng (Catalogue) | Bucket logo (Account) |
|---|---|---|
| `local` | `pp-room-images-local` | `pp-provider-logos-local` |
| `dev` | `pp-room-images-dev` | `pp-provider-logos-dev` |
| `prod` | `pp-room-images` | `pp-provider-logos` |

📝 Tên bucket `-local` là Claude đề xuất theo cách đặt tên `-dev` có sẵn trong registry, chờ người dùng xác nhận khi tạo bucket. Token R2 local chỉ có quyền trên hai bucket `-local`.

Việc còn lại cho task D19: thêm `@ConfigurationProperties("pps.storage.r2")` có `@NotBlank` (hiện chưa class nào đọc khối này nên thiếu biến R2 vẫn khởi động được), bỏ mặc định rỗng của `R2_CATALOGUE_ACCESS_KEY_ID` / `_SECRET_ACCESS_KEY`, thêm cấu hình R2 cho Account và `R2_*_PUBLIC_URL`.

### 📝 Phần còn là đề xuất

| Điểm | Trạng thái | Ai chốt |
|---|---|---|
| Cơ chế SASL `SCRAM-SHA-512` trong `application-prod.yaml` | PP đề xuất; D06 Q3 chỉ chốt SASL/SCRAM, chưa chốt SHA-256 hay SHA-512 | CP (chủ broker Máy 4) |
| CA nội bộ đưa vào Kafka bằng `spring.kafka.ssl.trust-store-certificates: ${PP_INTERNAL_CA_CERT}` (PEM) | PP đề xuất, theo biến D15 V5 | Task deploy (§10) |
| Bảo mật Kafka, TLS, Eureka 2 peer cho `dev` | Chưa cấu hình; `dev` chỉ khác `local` ở mức log | Task deploy (§10) |

## 📊 Tiến độ (2026-12-12)

| Repo | Trạng thái |
|---|---|
| 9 repo Spring | 🟡 Đã push nhánh `chore/split-config-profiles` (Catalogue thêm `2163b65` cho R2 local); chưa mở PR. Chưa chạy `./mvnw verify` trên máy (Maven cache đã xóa, ổ C gần đầy); CI chạy khi mở PR |
| `pps-deploy` | 🟡 Compose đặt `SPRING_PROFILES_ACTIVE: local`, thêm `EUREKA_URLS`, bỏ RustFS, Catalogue nhận R2 thật (`fe63651`); `docker compose config` hợp lệ |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/03-env-vars|§6.4 Env Vars]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/07-local-compose/01-local-compose|§6.6 Local Compose]]
- [[technical-documents/git-flow/02-environments-and-promotion|Environments & Promotion]]
- [[technical-documents/devops/00-index|DevOps registry]]
