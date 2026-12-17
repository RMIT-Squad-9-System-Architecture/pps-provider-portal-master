---
tags: [moc, technical-documents, devops, pps]
aliases: [DevOps and Deployment Configuration]
---
# DevOps — Mục lục

> [!abstract] Phạm vi
> Nơi lưu quy trình build/deploy và registry các biến kiểm soát triển khai. Chỉ ghi biến đã xác định từ thiết kế hoặc cấu hình thực tế; không bịa tên/giá trị và không lưu secrets.

**Điều hướng:** ⬆ [[technical-documents/00-index|Technical Documents]]

## 📚 Danh sách

Chưa có quy trình deploy nào được xác nhận; đã có môi trường **local** (Compose trong repo `pps-deploy`, 2026-12-12). Registry bên dưới có biến của kho ảnh Cloudflare R2, của edge, security (D07) và của kho dữ liệu, backup, TLS, đo (D15), cùng biến mà code các repo đã dùng (mục "Biến từ cấu hình thực tế"). Sơ đồ deploy: [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment]].

| # | Tài liệu | Nội dung |
|---|---|---|
| 01 | [[technical-documents/devops/01-local-environment\|Local Environment]] | Chạy cả Provider Portal trên laptop bằng Compose của `pps-deploy`: container, port, lệnh, khác biệt so với deploy |
| 02 | [[technical-documents/devops/02-domain-strategy\|Domain Strategy]] | Tên miền `roomscanner.me`: danh sách tên, máy, chứng chỉ, Edge Proxy, quy tắc DNS, lịch sử |
| 03 | [[technical-documents/devops/03-database-access\|Database Access]] | Xem dữ liệu 15 PostgreSQL, Redis, ES ở Máy 6 bằng pgAdmin qua tunnel SSH: cài một lần, dùng hằng ngày, bảng cổng, lỗi thường gặp (pgAdmin hỏi mật khẩu = tunnel tắt) |

## 📋 Deploy variable registry

Trước lần deploy đầu tiên, khai báo từng biến bằng các trường sau:

| Variable | Purpose | Environment/scope | Required | Source/owner | Value constraints/default | Secret? | Change impact |
|---|---|---|---|---|---|---|---|
| `R2_ENDPOINT` | Endpoint S3 API của Cloudflare R2 | Catalogue Service, Account Service; mọi môi trường | Bắt buộc | Tài khoản Cloudflare của team | `https://<account-id>.r2.cloudflarestorage.com`; đổi sang S3/MinIO chỉ cần đổi biến này | Không | Đổi nhà cung cấp kho ảnh |
| `R2_ROOM_IMAGES_BUCKET` | Bucket ảnh phòng, chỉ Catalogue ghi | Catalogue Service | Bắt buộc | Catalogue owner | Mặc định `pp-room-images` (prod); dev dùng `pp-room-images-dev`, local dùng `pp-room-images-local` (local gọi R2 thật, 2026-12-12) | Không | Mất liên kết ảnh cũ nếu đổi mà không chép object |
| `R2_PROVIDER_LOGOS_BUCKET` | Bucket logo provider, chỉ Account ghi | Account Service | Bắt buộc | Account owner | Mặc định `pp-provider-logos` (prod); dev dùng `pp-provider-logos-dev`, local dùng `pp-provider-logos-local` | Không | Như trên |
| `R2_CATALOGUE_ACCESS_KEY_ID` / `R2_CATALOGUE_SECRET_ACCESS_KEY` | Credential R2 của Catalogue, chỉ có quyền trên bucket ảnh phòng | Catalogue Service | Bắt buộc | Cloudflare dashboard (API token theo bucket) | Không dùng chung với service khác (BE-U03); mỗi môi trường một token chỉ có quyền trên bucket của môi trường đó | **Có** | Xoay khóa cần redeploy Catalogue |
| `R2_ACCOUNT_ACCESS_KEY_ID` / `R2_ACCOUNT_SECRET_ACCESS_KEY` | Credential R2 của Account, chỉ có quyền trên bucket logo | Account Service | Bắt buộc | Cloudflare dashboard (API token theo bucket) | Không dùng chung với service khác | **Có** | Xoay khóa cần redeploy Account |
| `R2_ROOM_IMAGES_PUBLIC_URL` / `R2_PROVIDER_LOGOS_PUBLIC_URL` | Base URL công khai của hai bucket; URL ảnh trả cho FE và CP = base URL + object key | Catalogue Service / Account Service | Bắt buộc | Cloudflare dashboard (bật public access hoặc custom domain cho bucket) | `https://<domain>`, không có dấu `/` cuối; dev dùng domain của bucket `-dev` | Không | Thay `R2_SIGNED_URL_TTL` (bỏ 2026-11-24 theo CP P1: URL không hết hạn để CP cache được). Đổi domain thì URL CP đã cache sẽ hỏng - giữ domain cũ hoạt động khi chuyển |
| `PP_FE_ORIGIN` | Origin được CORS cho phép | Gateway, Account | Bắt buộc | D15 (PQ-106) | `https://<host>`, không có `/` cuối | Không | Sai thì FE không đăng nhập được |
| ~~`TRUSTED_PROXY_CIDRS`~~ | Proxy được tin header `X-Forwarded-For` | Gateway | Bỏ (S1-06, 2026-12-15) | D15 V7 (CP K77) | Thay bằng giá trị cố định trong `application-prod.yaml`: `spring.cloud.gateway.server.webflux.trusted-proxies` khớp dải Docker `172.16.0.0/12` (Caddy `api-pp` cùng mạng Compose với Gateway) | Không | Sai thì rate limit theo IP bị qua mặt |
| `ACCESS_TOKEN_TTL` / `REFRESH_TOKEN_TTL` | Thời hạn token | Account | Bắt buộc | D07 E2 | `15m` / `7d` (✅ chốt 2026-11-25) | Không | Đổi access TTL thì đổi TTL `revoked:sid` và thời gian xoay khóa |
| `JWE_ENC_KEYS` / `JWE_ACTIVE_KID` | Khóa mã hóa access token theo `kid` | Account, Gateway, Catalogue, Booking, Rating, PMS Integration | Bắt buộc | Account owner | AES 256 bit; giữ hai `kid` khi xoay | **Có** (`JWE_ACTIVE_KID` thì không) | Mất khóa thì mọi access token hỏng |
| `JWT_SIGNING_PRIVATE_KEY` | Khóa ký bên trong JWE | **Chỉ** Account | Bắt buộc | Account owner | ES256 | **Có** | Lộ thì kẻ khác phát được token |
| `JWT_VERIFY_PUBLIC_KEYS` | Khóa công khai theo `kid` | Như `JWE_ENC_KEYS` | Bắt buộc | Account owner | ES256 | Không | Cập nhật trước khi đổi khóa ký |
| `PARTNER_CP_KEY_HASHES` | Hash partner key của CP | Gateway | Bắt buộc | Contract §3 | Tối đa hai hash SHA-256 | **Có** | Xoay khóa phải báo CP |
| `GATEWAY_SERVICE_SECRET_CATALOGUE` / `GATEWAY_SERVICE_SECRET_BOOKING` | Gateway chứng minh mình trên route partner | Gateway và đúng service đó | Bắt buộc | Gateway owner | Mỗi service một giá trị | **Có** | Xoay phải redeploy cả hai bên |
| `EUREKA_URLS`, `EUREKA_USERNAME`, `EUREKA_PASSWORD` | Địa chỉ và credential Discovery | Gateway, 7 service, 2 peer; mỗi bên một user | Bắt buộc | Discovery owner | D07 E9 | **Có** (password) | Sai thì service không được định tuyến |
| `REVOCATION_REDIS_USERNAME` / `REVOCATION_REDIS_PASSWORD` | Credential Token Revocation Store | Account (ghi), Gateway (chỉ đọc) | Bắt buộc | Account owner | Hai user khác nhau | **Có** (password) | Sai thì API cần đăng nhập trả `503` |
| `RATE_LIMIT_RL1` → `RATE_LIMIT_RL8` | Ngưỡng / cửa sổ rate limit | Gateway | Tùy chọn | [[technical-documents/sdd/01-edge-security-resilience#4. Rate limit\|SDD §4]] | Mặc định theo SDD; RL-1, RL-2 theo contract | Không | Đổi RL-1, RL-2 phải báo CP |
| `PP_API_BASE_URL` | URL Gateway mà frontend gọi, đọc từ file cấu hình lúc khởi động | Provider Web App | Bắt buộc | D09 F10, D15 (PQ-106) | `https://<host>/api/v1`; khớp CORS ở `PP_FE_ORIGIN` | Không | Sai thì frontend không gọi được backend |
| `GOOGLE_CLIENT_ID` | OAuth client công khai cho bước chuyển sang Google | Provider Web App, Account | Bắt buộc | Google Console | Client riêng của PP (PQ-11) | Không (client secret chỉ ở Account, là secret) | Đổi client phải cập nhật redirect URI |
| `PP_DB_<DATASOURCE>_URL` | JDBC URL của một PostgreSQL. `<DATASOURCE>` là tên D05 §2.1 viết hoa: `ACCOUNT_VN`, `ACCOUNT_TH`, `ACCOUNT_GLOBAL`, `CATALOGUE_*`, `SEARCH_*`, `BOOKING_*`, `RATING`, `EVENT_NOTIFICATION`, `PMS_INTEGRATION` (15 biến) | Đúng service sở hữu, cả hai instance | Bắt buộc | D15 V3 | `jdbc:postgresql://<IP nội bộ Máy 6>:<5411..5425>/<db>?sslmode=verify-full`; port theo D05 §2.1 | Không | Đổi IP hoặc port là cách chuyển một shard sang máy khác (D05 §9.3) |
| `PP_DB_<DATASOURCE>_USERNAME` / `PP_DB_<DATASOURCE>_PASSWORD` | User ứng dụng, chỉ có quyền trên DB đó | Đúng service sở hữu | Bắt buộc | Owner service | Mỗi datasource một user; service khác không có (BE-U03) | **Có** (password) | Xoay mật khẩu phải redeploy service |
| `PP_DB_<DATASOURCE>_MIGRATION_USERNAME` / `PP_DB_<DATASOURCE>_MIGRATION_PASSWORD` | User Flyway có quyền đổi schema | Đúng service sở hữu, lúc khởi động | Bắt buộc | Owner service | Khác user ứng dụng | **Có** (password) | Như trên |
| `POSTGRES_INITDB_ARGS` | Encoding và locale khi tạo cluster PostgreSQL | 15 container PostgreSQL ở Máy 6 | Bắt buộc | D15 V2 (✅ 2026-11-26) | `--encoding=UTF8 --lc-collate=C --lc-ctype=en_US.UTF-8` | Không | Chỉ có tác dụng khi volume rỗng; đổi sau phải dump và nạp lại |
| `PP_REDIS_<STORE>_URL` / `_USERNAME` / `_PASSWORD` | Kết nối Redis qua TLS. `<STORE>`: `ACCOUNT_ROUTING`, `SEARCH_CACHE`, `BOOKING_ROUTING`; Token Revocation Store giữ tên `REVOCATION_REDIS_*` ở trên, thêm `REVOCATION_REDIS_URL` | Đúng service sở hữu; Gateway chỉ đọc Revocation | Bắt buộc | D15 V3, D07 SDD §7 | `rediss://<IP Máy 6>:<6381..6384>`; user `default` tắt | **Có** (password) | Sai thì Account, Search, Booking chạy chậm; Revocation sai thì `503` |
| `PP_SEARCH_ES_URL` / `PP_SEARCH_ES_USERNAME` / `PP_SEARCH_ES_PASSWORD` | Kết nối Elasticsearch | Search | Bắt buộc | D15 V3 | `https://<IP Máy 6>:9200`; user chỉ quyền `pp-rooms-*` | **Có** (password) | Đổi IP là cách chuyển ES sang tài khoản C (D05 §3.2) |
| `PP_KAFKA_BOOTSTRAP_SERVERS` | Địa chỉ broker | 7 service | Bắt buộc | D15 V5 | `<IP nội bộ Máy 4>:9093`, `SASL_SSL` | Không | Đổi port phải báo CP, PMS |
| `PP_KAFKA_<SERVICE>_SASL_USERNAME` / `_SASL_PASSWORD` | Principal SASL/SCRAM của từng service | Đúng service | Bắt buộc | D06 Q3, PQ-53 | Một principal mỗi service (cấu hình lùi: principal PP chung) | **Có** (password) | ACL và quota cấp theo principal |
| `PP_INTERNAL_CA_CERT` | Chứng chỉ CA nội bộ để kiểm TLS | Mọi container PP | Bắt buộc | D15 V5 | PEM; khóa CA không nằm trên VM nào | Không | Đổi CA phải cấp lại mọi chứng chỉ |
| `PP_TLS_CERT` / `PP_TLS_KEY` | Chứng chỉ và khóa của từng máy | Máy 1, 2, 4, 6 (Máy 3 chỉ cần chứng chỉ công khai) | Bắt buộc | D15 V5 | Ghi IP nội bộ của máy | **Có** (key) | Hết hạn thì mọi kết nối tới máy đó lỗi |
| `PP_BACKUP_R2_BUCKET` | Bucket backup private | Job backup ở Máy 6 | Bắt buộc | D15 V1 (✅ 2026-11-26) | Mặc định `pp-db-backups`; **không** dùng bucket ảnh | Không | Đổi bucket phải chép bản cũ |
| `PP_BACKUP_R2_ACCESS_KEY_ID` / `PP_BACKUP_R2_SECRET_ACCESS_KEY` | Key của job backup, quyền Object Read & Write chỉ trên bucket `pp-db-backups` | Job backup ở Máy 6 | Bắt buộc | D15 V1 | R2 không có quyền "chỉ ghi"; chống xóa bằng bucket lock 8 ngày; key khôi phục giữ ngoài VM | **Có** | Lộ key vẫn không xóa hay ghi đè được bản còn trong hạn khóa |
| `CLOUDFLARE_DNS_API_TOKEN` | Cấp và gia hạn chứng chỉ Let's Encrypt kiểu DNS-01 cho `app-pp`, `api-pp` | Máy 3, Edge Proxy ở Máy 4 | Bắt buộc nếu domain ở Cloudflare | D15 V5, PQ-106 | Chỉ quyền sửa DNS của zone đó | **Có** | Lộ thì kẻ khác xin được chứng chỉ cho domain |

Các dòng trên đến từ thiết kế **đề xuất** [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|SD11]] (2026-11-24), chưa có cấu hình thực tế; chốt lại khi team duyệt D03 và tạo tài khoản R2 ở M2. Hai dòng `PP_API_BASE_URL`, `GOOGLE_CLIENT_ID` đến từ [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|D09]] (team duyệt 2026-11-28, PQ-58). Các dòng từ `PP_FE_ORIGIN` tới `RATE_LIMIT_*` đến từ thiết kế [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|D07]] (2026-11-25): team duyệt 2026-11-28 (PQ-61), giá trị là mặc định đo ở GĐ2, trừ `ACCESS_TOKEN_TTL` và `REFRESH_TOKEN_TTL` đã chốt; chưa có cấu hình thực tế. Các dòng từ `PP_DB_<DATASOURCE>_URL` tới `PP_INTERNAL_CA_CERT` đến từ [[design-rationales/architecture-design-rationales/11-deployment-view-rationale|D15]] (2026-11-26): mẫu tên (V3), backup (V1), locale (V2) và TLS của PP (V5) do Tran Dinh Hai chốt; V4 không thêm biến, Ops Agent cấu hình theo mục "Cấu hình giám sát GCP" (Rationale 09); port, IP và giá trị khác chốt ở GĐ3. Không thêm dòng nếu biến chưa được xác nhận từ thiết kế hoặc cấu hình thực tế.

### Biến từ cấu hình thực tế (PLAN-M2-07, 2026-12-12)

Code init của 9 repo Spring (PR #1 mỗi repo) và Compose local của `pps-deploy` đọc các biến ở bảng trên theo đúng tên, chỉ dùng tập con cần cho local: `PP_DB_<DATASOURCE>_URL` / `_USERNAME` / `_PASSWORD` (mới nối datasource `global` hoặc datasource duy nhất), `PP_KAFKA_BOOTSTRAP_SERVERS`, `PP_REDIS_ACCOUNT_ROUTING_URL`, `PP_REDIS_SEARCH_CACHE_URL`, `PP_REDIS_BOOKING_ROUTING_URL`, `REVOCATION_REDIS_URL`, `PP_SEARCH_ES_URL`, `EUREKA_URLS` / `EUREKA_USERNAME` / `EUREKA_PASSWORD`, `R2_ENDPOINT`, `R2_ROOM_IMAGES_BUCKET`, `R2_CATALOGUE_ACCESS_KEY_ID` / `R2_CATALOGUE_SECRET_ACCESS_KEY`, `JWE_ENC_KEYS` / `JWE_ACTIVE_KID`, `GOOGLE_CLIENT_ID`. `EUREKA_URLS` là danh sách URL ngăn bằng dấu phẩy, mỗi URL có credential dạng `http://<user>:<password>@<host>:<port>/eureka/`; bỏ trống thì service ghép từ `EUREKA_USERNAME`, `EUREKA_PASSWORD` với `localhost` (IDE) hoặc `discovery` (Compose). Biến mới, chưa có trong bảng trên:

| Variable | Purpose | Environment/scope | Required | Source/owner | Value constraints/default | Secret? | Change impact |
|---|---|---|---|---|---|---|---|
| `SERVER_PORT` | Port HTTP của service | Mọi service Spring | Tùy chọn | PLAN-M2-07 §2 | Discovery 8761, Gateway 8080, Account 8081 → PMS Integration 8087; Dockerfile đặt sẵn | Không | Đổi thì đổi cả `EXPOSE`, healthcheck, Compose |
| `SPRING_PROFILES_ACTIVE` | Chọn profile cấu hình | Mọi service Spring | Bắt buộc ở `prod` | PLAN-M2-07 §6.8 | `local` (mặc định khi trống: laptop, test, Compose local), `prod` (nhánh `main`, VM). Không còn `dev` (PQ-811, PQ-817). Chỉ `local` có giá trị mặc định cho host và credential; `dev`, `prod` thiếu biến thì không khởi động | Không | Sai profile thì service tìm sai host hoặc thiếu Kafka `SASL_SSL` |
| `EUREKA_HOSTNAME` | Hostname Eureka tự quảng bá | Discovery | Bắt buộc ở `prod` | Code init, S1-01 | Mặc định `localhost`; Compose local đặt `discovery`; Máy 4 đặt `eureka-1`, `eureka-2` (tên container, vì Eureka bỏ qua peer trùng host với chính nó) | Không | Sai thì peer không thấy nhau (khi có 2 peer) |
| `EUREKA_SELF_PRESERVATION` | Bật self preservation | Discovery | Tùy chọn | Code init | Mặc định `false` cho local; deploy nên `true` | Không | `false` ở deploy dễ xóa nhầm instance khi mạng chập chờn |
| `FEIGN_CONNECT_TIMEOUT_MS` / `FEIGN_READ_TIMEOUT_MS` | Timeout mặc định của Feign client | 7 service nghiệp vụ | Tùy chọn | PLAN-M2-07 §4.2 | `2000` / `5000`; timeout theo đích ghi đè ở task tính năng (D07) | Không | Dài quá thì breaker mở chậm |
| `SMTP_HOST` / `SMTP_PORT` / `SMTP_USERNAME` / `SMTP_PASSWORD` | Gửi mail | Account, Event Notification | Bắt buộc khi gửi mail | Owner service | Local: Mailpit `localhost:1025` (Compose `mailpit`); deploy: chờ chọn nhà cung cấp | **Có** (password) | Sai thì không gửi được mail kích hoạt, thông báo |
| `GOOGLE_CLIENT_SECRET` | Client secret OAuth Google | **Chỉ** Account | Bắt buộc khi bật SSO | Google Console | Trống tới khi làm SSO (PQ-11) | **Có** | Lộ thì kẻ khác giả được client PP |
| `PAYPAL_BASE_URL` / `PAYPAL_CLIENT_ID` / `PAYPAL_CLIENT_SECRET` | Gọi PayPal Sandbox cho escrow | Booking | Bắt buộc khi làm escrow | Booking owner | Mặc định `https://api-m.sandbox.paypal.com`; credential trống tới khi làm escrow | **Có** (secret) | Sai thì không thu, hoàn tiền được |
| `PP_LOCAL_DB_USERNAME` / `PP_LOCAL_DB_PASSWORD` | Một user cho 15 database local | **Chỉ** Compose local (`pps-deploy/local`) | Bắt buộc ở local | `local/.env` | Không dùng ở deploy (deploy theo `PP_DB_<DATASOURCE>_*`) | Giá trị local | Đổi sau khi đã tạo volume thì phải `down -v` |
| `COMPOSE_PROFILES` | Chọn nhóm container | **Chỉ** Compose local | Tùy chọn | `local/.env` | `app` (cả stack) hoặc `infra` (chỉ hạ tầng) | Không | - |
| `VITE_API_BASE_URL` / `VITE_USE_MOCK_AUTH` | URL Gateway và bật account pool mock, truyền **lúc build** frontend | Provider Web App | Tùy chọn | PLAN-M2-07 §5, §6.3 | `http://localhost:8080` / `true` ở local. Tạm thời thay `PP_API_BASE_URL` (đọc lúc khởi động) tới task deploy | Không | Sai thì frontend gọi sai backend |

### Biến deploy (PLAN-M2-07 Rollout S1, 2026-12-15)

Thêm khi viết `pps-deploy/machines/` (S1-05) và cấu hình `prod` của 9 repo Spring (S1-01, S1-08, S1-09). Giá trị nằm ở `pps-deploy/.secrets/` trên laptop và env pool; `scripts/build-env.sh <máy>` ghép thành `.env` từng máy, đưa lên secret `ENV_M<n>`.

| Variable | Purpose | Environment/scope | Required | Source/owner | Value constraints/default | Secret? | Change impact |
|---|---|---|---|---|---|---|---|
| `HOST_TS_IP` | IP Tailscale của máy đang chạy: Compose chỉ mở cổng trên IP này; service đăng ký IP này với Eureka (`eureka.instance.ip-address`) | Mọi máy, 7 service, Gateway | Bắt buộc ở `prod` | `tailscale ip -4` trên máy | Địa chỉ trong dải CGNAT mà Tailscale cấp | Không (chỉ để trong env pool, không ghi vào repo) | Sai thì service khác gọi không tới, cổng không mở |
| `M4_TS_IP` / `M6_TS_IP` | IP Tailscale của Máy 4 (Eureka 8771, 8772; Kafka 9093) và Máy 6 (PostgreSQL 5411 → 5425, Redis 6381 → 6384, ES 9200) | `.env` Máy 1, 2 (`M6_TS_IP` cả Máy 4) | Bắt buộc | `tailscale ip -4` | Compose ghép thành `EUREKA_URLS`, `PP_KAFKA_BOOTSTRAP_SERVERS`, `PP_DB_*_URL`, `PP_REDIS_*_URL`, `PP_SEARCH_ES_URL` | Không | Đổi máy thì sửa một chỗ |
| `EUREKA_PEER_URL` | URL peer còn lại của Eureka | Discovery | Bắt buộc ở `prod` | S1-01 (PQ-816) | `eureka-1` trỏ `http://<user>:<pass>@eureka-2:8772/eureka/` và ngược lại; Compose Máy 4 ghép | **Có** (chứa password) | Sai thì 2 peer không đồng bộ |
| `PP_FE_ORIGIN` (cập nhật) | Origin CORS của Gateway: `pps.cors.allowed-origins` | Gateway | Bắt buộc ở `prod` | S1-09 | Deploy `https://app-pp.roomscanner.me`; local mặc định `http://localhost:5173,http://localhost:3000`; nhiều origin cách nhau dấu phẩy | Không | Sai thì trình duyệt chặn gọi API |
| `PP_KAFKA_PP_PASSWORD` | Mật khẩu SCRAM của user `pp`, chung cho mọi service PP (PQ-816) | `.env` Máy 1, 2; Kafka Máy 4 | Bắt buộc | `gen-secrets.sh m4` | Compose gán vào mọi `PP_KAFKA_<SERVICE>_SASL_PASSWORD`, user `pp` | **Có** | Đổi thì chạy `create-users.sh` rồi deploy lại 7 service |
| `KAFKA_CP_<SERVICE>_PASSWORD` | Mật khẩu SCRAM 6 user CP trên broker chung | Kafka Máy 4 | Bắt buộc | `gen-secrets.sh m4`, gửi riêng Lam | Tên user giữ như `cp-kafka-tmp` | **Có** | Đổi phải báo CP |
| `KAFKA_CLUSTER_ID` / `KAFKA_HOST_PORT` | Id cụm KRaft; cổng client | Kafka Máy 4 | Bắt buộc / Tùy chọn | `machines/m4-shared/env.example` | Id cố định sau lần format đầu; cổng `9093` (`9094` khi chạy thử cạnh bản tạm CP) | Không | Đổi id thì phải xóa volume |
| `EDGE_PP_UPSTREAM` / `EDGE_CP_UPSTREAM` | Đích của Edge Proxy theo tên miền (SNI) | Edge Proxy Máy 4 | Tùy chọn | S1-05 | `127.0.0.1:8443` (Caddy PP), `127.0.0.1:9443` (Caddy CP sau khi CP chuyển cổng) | Không | Sai thì `api-pp` hoặc `api-cp` không vào được |
| `PP_DB_READONLY_PASSWORD` / `PP_REDIS_READONLY_PASSWORD` / `PP_ES_VIEWER_PASSWORD` | User chỉ đọc `pp_readonly`, `readonly`, `pp_viewer` để xem dữ liệu từ laptop (PQ-815) | Máy 6 | Bắt buộc ở Máy 6 | S1-12, `gen-secrets.sh m6` | Chỉ quyền đọc | **Có** | Lộ thì người ngoài đọc được dữ liệu, không sửa được |
| `PP_ES_ELASTIC_PASSWORD` | Superuser `elastic`, chỉ dùng tạo role, user | Máy 6 | Bắt buộc | `gen-secrets.sh m6` | Service dùng `pp_search` với `PP_SEARCH_ES_PASSWORD` | **Có** | Lộ thì mất quyền kiểm soát ES |
| `TAG_<SERVICE>` | Tag image đang chạy (`sha-<7>`, `pms-v<x.y.z>`) | `tags.env` trên máy | Bắt buộc | `remote-deploy.sh` ghi, giữ bản trước ở `tags.prev.env` | Không sửa tay; rollback bằng chạy lại `deploy.yml` với tag cũ | Không | - |
| `ENV_M1` → `ENV_M5` | Nội dung `.env` của từng máy | Secret repo `pps-deploy` | Bắt buộc trước deploy | `scripts/build-env.sh` + `gh secret set` | CA ghi một dòng `"...\n..."`, Compose đọc lại thành PEM | **Có** | Sửa biến thì build lại và set lại secret |
| `DEPLOY_SSH_KEY` / `DEPLOY_SSH_KNOWN_HOSTS` / `DEPLOY_SSH_HOST_M1` → `_M5` | SSH của CI vào user `deploy` | Secret repo `pps-deploy` | Bắt buộc | S0-4 | Khóa `gha-pps-deploy`; host key kiểm trước khi thêm | **Có** (khóa) | Lộ khóa thì thu hồi, tạo khóa mới |
| `GHCR_READ_USER` / `GHCR_READ_TOKEN` | Máy kéo image từ GHCR | Secret repo `pps-deploy` | Bắt buộc | S0-5, token classic `read:packages`, hết hạn 2027-02-28 | Chỉ đọc | **Có** | Hết hạn thì deploy lỗi `pull` |
| `PPS_DEPLOY_DISPATCH_TOKEN` | CI repo service gửi `repository_dispatch` sang `pps-deploy` | Secret 10 repo service, `pms-service` (trước 2026-12-17 là `pms-master`) | Bắt buộc | S0-5, fine-grained chỉ `pps-deploy`, hết hạn 2027-03-31 | Contents RW trên `pps-deploy` | **Có** | Hết hạn thì merge không tự deploy |
| `PMS_DB_PASSWORD` / `PMS_REDIS_PASSWORD` | Mật khẩu PostgreSQL `pms` và Redis của Shared PMS | `.env` Máy 5 (secret `ENV_M5`) | Bắt buộc | PLAN-M2-07 S5, `gen-secrets.sh m5` | Ngẫu nhiên; PostgreSQL, Redis chỉ mở trong mạng Docker của Máy 5 | **Có** | Đổi thì đặt lại mật khẩu trong PostgreSQL, Redis rồi deploy lại `pms-1`, `pms-2` |
| `DD_API_KEY` / `DD_SITE` | Datadog Agent gửi số đo, log | `/opt/pps/datadog/.env` từng máy (không phải GitHub secret) | Bắt buộc khi bật S7 | Guide S7 §2, §3; key `pps-agent-main` | Site đọc ở **Plan & Usage** của tổ chức Datadog | **Có** (`DD_API_KEY`) | Lộ key thì thu hồi ở Organization Settings → API Keys, tạo key mới, chép lại 6 máy |
| `DD_HOSTNAME` / `DD_TAGS` / `DD_CONTAINER_EXCLUDE` / `DD_CONTAINER_INCLUDE` / `DD_CONTAINER_EXCLUDE_LOGS` | Tên host, tag `env:main team:pp machine:mX`, bộ lọc container và log | `/opt/pps/datadog/.env` | Tùy chọn | Guide S7 §4, `monitoring/datadog/compose.yaml` | Máy 4, 5 chỉ thu `pps-*`; mặc định không thu log PostgreSQL, Redis, Elasticsearch (`pps-deploy` PR #11) | Không | Sai bộ lọc thì thu cả container CP hoặc log database |
| `PP_INTERNAL_CA_CERT` (cập nhật) | CA nội bộ PP | `.env` Máy 1, 2, 4 | Bắt buộc | `build-env.sh` đọc `.secrets/tls/ca.crt` | Nội dung PEM (Kafka client cần nội dung, không nhận đường dẫn); Compose còn ghi ra `/etc/pps/tls/ca.crt` cho JDBC `sslrootcert` | Không | Đổi CA phải ký lại chứng chỉ Máy 4, Máy 6 |

## Cấu hình giám sát GCP

D15 và [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09]] xác định cấu hình dưới đây cho môi trường demo M2. GĐ3 xác minh quyền và luồng dữ liệu bằng project thực tế.

| Cấu hình | Mục đích | Môi trường và phạm vi | Bắt buộc | Nguồn quản lý | Quy tắc giá trị | Secret? |
|---|---|---|---|---|---|---|
| Ops Agent `metrics_mode` | Gửi metric OTLP vào Cloud Monitoring API | GCP, VM chạy agent nhận metric ứng dụng | Có khi bật receiver OTLP | Cấu hình Ops Agent của chủ VM | `googlecloudmonitoring`. Chỉ mở receiver cho workload cần dùng trên đường nội bộ của host. | Không |
| Ops Agent logging receivers | Thu thập log container vào Cloud Logging | GCP, VM có workload được chọn | Có cho log ứng dụng cần tra | Cấu hình Ops Agent và logging driver của chủ VM | Chọn nguồn log khi cấu hình GĐ3/GĐ4. Parse JSON để tra `X-Request-Id` hoặc `correlationId`. | Không |
| IAM của service account gắn với VM | Cho agent ghi dữ liệu giám sát | GCP, project nhận dữ liệu của VM | Có cho tín hiệu tương ứng | Chủ project GCP | `roles/monitoring.metricWriter` cho metric, `roles/logging.logWriter` cho log. Dùng service account của VM với access scope phù hợp. | Không |

## 🔐 Quy tắc secrets

- Chỉ ghi tên secret, mục đích, nguồn quản lý và cách cấp quyền; không ghi giá trị thật.
- Giá trị nhạy cảm phải nằm trong secret manager hoặc cơ chế bảo vệ của nền tảng deploy.
- Không commit `.env` chứa credentials; chỉ tạo ví dụ cấu hình khi có yêu cầu và không dùng secret thật.

## 🔗 Liên kết kiến thức
- [[technical-documents/00-index|Technical Documents]]
- [[design-rationales/00-index|Design Rationales]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]] - lộ trình deploy GĐ0 → GĐ7; khai báo biến ở đây trước GĐ3
- [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Deployment Hosting Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Service Decomposition]]