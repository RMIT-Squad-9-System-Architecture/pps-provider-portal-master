---
tags: [moc, technical-documents, devops, pps]
aliases: [DevOps and Deployment Configuration]
---
# DevOps — Mục lục

> [!abstract] Phạm vi
> Nơi lưu quy trình build/deploy và registry các biến kiểm soát triển khai. Chỉ ghi biến đã xác định từ thiết kế hoặc cấu hình thực tế; không bịa tên/giá trị và không lưu secrets.

**Điều hướng:** ⬆ [[technical-documents/00-index|Technical Documents]]

## 📚 Danh sách

Chưa có quy trình deploy nào được xác nhận. Registry bên dưới có biến của kho ảnh Cloudflare R2, của edge, security (D07) và của kho dữ liệu, backup, TLS, đo (D15). Sơ đồ deploy: [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment]].

| # | Tài liệu | Nội dung |
|---|---|---|

## 📋 Deploy variable registry

Trước lần deploy đầu tiên, khai báo từng biến bằng các trường sau:

| Variable | Purpose | Environment/scope | Required | Source/owner | Value constraints/default | Secret? | Change impact |
|---|---|---|---|---|---|---|---|
| `R2_ENDPOINT` | Endpoint S3 API của Cloudflare R2 | Catalogue Service, Account Service; mọi môi trường | Bắt buộc | Tài khoản Cloudflare của team | `https://<account-id>.r2.cloudflarestorage.com`; đổi sang S3/MinIO chỉ cần đổi biến này | Không | Đổi nhà cung cấp kho ảnh |
| `R2_ROOM_IMAGES_BUCKET` | Bucket ảnh phòng, chỉ Catalogue ghi | Catalogue Service | Bắt buộc | Catalogue owner | Mặc định `pp-room-images`; dev dùng `pp-room-images-dev` | Không | Mất liên kết ảnh cũ nếu đổi mà không chép object |
| `R2_PROVIDER_LOGOS_BUCKET` | Bucket logo provider, chỉ Account ghi | Account Service | Bắt buộc | Account owner | Mặc định `pp-provider-logos`; dev dùng `pp-provider-logos-dev` | Không | Như trên |
| `R2_CATALOGUE_ACCESS_KEY_ID` / `R2_CATALOGUE_SECRET_ACCESS_KEY` | Credential R2 của Catalogue, chỉ có quyền trên bucket ảnh phòng | Catalogue Service | Bắt buộc | Cloudflare dashboard (API token theo bucket) | Không dùng chung với service khác (BE-U03) | **Có** | Xoay khóa cần redeploy Catalogue |
| `R2_ACCOUNT_ACCESS_KEY_ID` / `R2_ACCOUNT_SECRET_ACCESS_KEY` | Credential R2 của Account, chỉ có quyền trên bucket logo | Account Service | Bắt buộc | Cloudflare dashboard (API token theo bucket) | Không dùng chung với service khác | **Có** | Xoay khóa cần redeploy Account |
| `R2_ROOM_IMAGES_PUBLIC_URL` / `R2_PROVIDER_LOGOS_PUBLIC_URL` | Base URL công khai của hai bucket; URL ảnh trả cho FE và CP = base URL + object key | Catalogue Service / Account Service | Bắt buộc | Cloudflare dashboard (bật public access hoặc custom domain cho bucket) | `https://<domain>`, không có dấu `/` cuối; dev dùng domain của bucket `-dev` | Không | Thay `R2_SIGNED_URL_TTL` (bỏ 2026-11-24 theo CP P1: URL không hết hạn để CP cache được). Đổi domain thì URL CP đã cache sẽ hỏng - giữ domain cũ hoạt động khi chuyển |
| `PP_FE_ORIGIN` | Origin được CORS cho phép | Gateway, Account | Bắt buộc | D15 (PQ-106) | `https://<host>`, không có `/` cuối | Không | Sai thì FE không đăng nhập được |
| `TRUSTED_PROXY_CIDRS` | Proxy được tin header `X-Forwarded-For` | Gateway | Tùy chọn | D15 V7 (CP K77) | Rỗng = không tin ai | Không | Sai thì rate limit theo IP bị qua mặt |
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