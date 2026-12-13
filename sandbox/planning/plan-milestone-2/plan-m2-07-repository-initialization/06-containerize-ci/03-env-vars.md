---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, devops]
aliases: [Env Vars per Repo]
created: 2026-12-12
updated: 2026-12-12
---
# 🐳 Biến môi trường từng repo (§6.4)

> [!abstract] Tóm tắt
> Biến chính của từng repo, theo tên trong DevOps registry (đổi từ tên đề xuất ngày 2026-12-12).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/00-index|Task 4 Containerize]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 6.4. Thông số riêng từng repo

> [!note] Đổi tên theo DevOps registry (2026-12-12)
> Bản đầu của bảng này dùng tên đề xuất (`DB_ACCOUNT_GLOBAL_URL`, `KAFKA_BOOTSTRAP`, `REDIS_ROUTING_URL`, `ES_URL`, `EUREKA_URL`, `JWE_KEY`...). Registry đã có tên chốt từ D07, D15, nên code init và Compose local dùng tên registry như bảng dưới. Biến mới (SMTP, PayPal, Feign, biến chỉ dùng ở local) đã thêm vào [[technical-documents/devops/00-index#Biến từ cấu hình thực tế (PLAN-M2-07, 2026-12-12)|registry]].

| Repo | Biến môi trường chính (tên registry) | Lưu ý local |
|---|---|---|
| Mọi repo Spring | `SERVER_PORT`, `SPRING_PROFILES_ACTIVE`, `EUREKA_URLS`, `EUREKA_USERNAME`, `EUREKA_PASSWORD` | Profile `local` (mặc định) trỏ `localhost`; Compose ghi đè bằng tên host container; `dev`, `prod` bắt buộc truyền biến (§6.8) |
| provider-client | `VITE_API_BASE_URL`, `VITE_USE_MOCK_AUTH` | Trỏ `http://localhost:8080` (Gateway) |
| discovery-service | `EUREKA_USERNAME`, `EUREKA_PASSWORD`, `EUREKA_HOSTNAME` | Local chạy **1** instance; 2 peer là việc của deploy |
| gateway-service | `REVOCATION_REDIS_URL`, `RATE_LIMIT_RL1` → `RL8` (khi làm rate limit) | Chỉ đọc Redis revocation |
| account-service | `PP_DB_ACCOUNT_{VN,TH,GLOBAL}_URL` / `_USERNAME` / `_PASSWORD`, `PP_REDIS_ACCOUNT_ROUTING_URL`, `REVOCATION_REDIS_URL`, `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `SMTP_*`, `JWE_ENC_KEYS`, `JWE_ACTIVE_KID` | SMTP trỏ Mailpit; Google OAuth trống tới khi làm SSO; khóa JWE dev tự sinh, không commit |
| catalogue-service | `PP_DB_CATALOGUE_*`, `R2_ENDPOINT`, `R2_ROOM_IMAGES_BUCKET`, `R2_CATALOGUE_ACCESS_KEY_ID`, `R2_CATALOGUE_SECRET_ACCESS_KEY`, `PP_KAFKA_BOOTSTRAP_SERVERS` | Gọi Cloudflare R2 thật cả ở local, bucket `pp-room-images-local`; endpoint và token local điền ở `.env.local` (người dùng chốt 2026-12-12, bỏ RustFS) |
| search-service | `PP_DB_SEARCH_*`, `PP_REDIS_SEARCH_CACHE_URL`, `PP_SEARCH_ES_URL`, `PP_KAFKA_BOOTSTRAP_SERVERS` | Healthcheck **không** gắn ES để fallback khi ES lỗi (S4) vẫn chạy |
| booking-service | `PP_DB_BOOKING_*`, `PP_REDIS_BOOKING_ROUTING_URL`, `PP_KAFKA_BOOTSTRAP_SERVERS`, `PAYPAL_BASE_URL`, `PAYPAL_CLIENT_ID`, `PAYPAL_CLIENT_SECRET` | Local 1 instance; PayPal trống tới khi làm escrow |
| rating-service | `PP_DB_RATING_*`, `PP_KAFKA_BOOTSTRAP_SERVERS` | |
| event-notification-service | `PP_DB_EVENT_NOTIFICATION_*`, `PP_KAFKA_BOOTSTRAP_SERVERS`, `SMTP_*` | SMTP trỏ Mailpit |
| pms-integration-service | `PP_DB_PMS_INTEGRATION_*`, `PP_KAFKA_BOOTSTRAP_SERVERS` | |
| pms-master | Chờ PQ-804 | |

Bảng ghi biến của profile `local`; `dev`, `prod` dùng cùng tên biến, giá trị do task deploy điền (§6.8, §10). Kafka local dùng `PLAINTEXT`, không SASL/TLS; `prod` thêm `PP_KAFKA_<SERVICE>_SASL_USERNAME` / `_SASL_PASSWORD` và `PP_INTERNAL_CA_CERT`. Init chỉ nối datasource `global` (hoặc datasource duy nhất); biến shard VN, TH có sẵn trong `.env.example` cho task tính năng.

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/00-index|DevOps registry]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/06-config-profiles|§6.8 Config Profiles]]
