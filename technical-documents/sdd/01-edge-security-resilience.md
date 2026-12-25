---
tags: [sdd, technical-documents, api-gateway, security, resilience, pps]
aliases: [SDD Edge, Edge Security Resilience SDD]
status: approved
created: 2026-11-25
---
# 🛡️ SDD - Edge, Security & Resilience

> [!abstract] Tóm tắt
> Bảng tra cấu hình của D07: route, filter, rate limit, token, Redis ACL, quota Kafka, breaker, mã lỗi. Thiết kế team duyệt 2026-11-28 (PQ-61). Dòng có ✅ là giá trị đã chốt; mọi số khác là **mặc định chưa đo**, đo ở GĐ2. CP đồng ý quota (K75) và mã `503` của PP-API-01 (K74) ngày 2026-11-28; contract sửa ở PR #3, chờ merge. Lý do nằm ở [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Rationale 07]].

**Điều hướng:** [[technical-documents/sdd/00-index|🏠 SDD]] · [[technical-documents/devops/00-index|DevOps registry]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Walkthrough]]

## 1. Công nghệ

| Thành phần | Công nghệ | Instance |
|---|---|---|
| API Gateway | Spring Cloud Gateway (WebFlux), Resilience4j | 1, Máy 4 |
| Discovery Service | Eureka + Spring Security | 2, Máy 4 |
| Token Revocation Store | Redis, AOF, `noeviction` | 1, Máy 6 |
| Token | Nimbus JOSE + JWT | Account, Gateway, 6 service có REST (thêm Search từ 2026-12-01, CL-04) |

## 2. Route

Tiền tố `/api/v1`. Timeout kết nối 500 ms cho mọi route.

| Route | Service | Danh tính | Timeout | Ghi chú |
|---|---|---|---|---|
| `/auth/login` | Account | Công khai | 3 s | |
| `/auth/register`, `/auth/activation/**`, `/auth/password-reset/**` | Account | Công khai | 5 s | |
| `/auth/sso/**` | Account | Công khai | 8 s | Gọi Google |
| `/auth/refresh` | Account | Cookie refresh | 3 s | §6 |
| `/auth/logout` | Account | Cookie refresh, JWE nếu còn hạn | 3 s | Không bắt JWE: hết hạn vẫn phải đăng xuất được |
| `/providers/**` | Account | JWE | 5 s; upload logo 30 s | |
| `/branches/**`, `/rooms/**`, `/discounts/**`, `/locations/**` | Catalogue | JWE | 5 s; upload ảnh 30 s | |
| `/bookings/**` | Booking | JWE | 5 s | |
| `/ratings/**` | Rating | JWE | 12 s | Chờ một lượt Kafka 10 s; quá thì Rating trả `202` và FE hỏi lại (xác nhận ở D14) |
| `/search/**` | Search | JWE | 5 s | Provider tìm phòng của mọi provider ([[assignment-requirements/clarifications/04-2026-11-30-room-search-requirement\|CL-04]], 2026-12-01): danh sách provider rồi phòng của một provider, cùng bộ lọc với `rs.search.*` của CP; chỉ đọc. Kết quả có rating tổng; comment lấy qua `/ratings/**` |
| `/pms/**` | PMS Integration | JWE | 10 s | Gọi PayPal |
| `GET /partner/locations/cities` | Catalogue | Partner key | 3 s | PP-API-01 |
| `GET /partner/bookings/{bookingId}` | Booking | Partner key | 3 s | PP-API-09 |

Không có route cho Event Notification và `/actuator/**`. Search có route `/search/**` từ 2026-12-01 (CL-04). Đường dẫn partner khác trả `403` nếu key hợp lệ. Body tối đa 1 MB, riêng upload 6 MB (file 5 MB + phần bọc).

**Timeout của client web** (✅ Tran Nhat Minh 2026-12-25): client web phải chờ **lâu hơn** timeout Gateway của route đang gọi; upload logo client chờ **35 s** (Gateway 30 s).

## 3. Filter và danh tính

| # | Filter | Hành vi |
|---|---|---|
| 1 | Request ID | Nhận `X-Request-Id` dạng UUID, không có thì sinh; trả lại trong response |
| 2 | Làm sạch header | Xóa `X-Internal-*`, `X-Gateway-Auth`, `X-Dependency-Failure` do client gửi; chỉ tin `X-Forwarded-For` từ proxy trong `TRUSTED_PROXY_CIDRS` |
| 3 | CORS | Đúng `PP_FE_ORIGIN`; `Allow-Credentials: true`; không dùng `*`; cho phép `Authorization`, `Content-Type`, `Idempotency-Key`, `If-Match`, `X-Request-Id`, `X-PP-Client`; lộ `Retry-After`, `X-Request-Id` |
| 4 | Rate limit IP | §4; chỉ các route `/auth` công khai, refresh và logout |
| 5 | Xác thực | JWE §5, partner key, hoặc route công khai |
| 6 | Thu hồi | `MGET revoked:ready revoked:{jti} revoked:sid:{sid}`, timeout 100 ms, breaker riêng |
| 7 | Rate limit partner / provider / upload | §4; giới hạn partner chỉ đếm sau khi partner key đúng (bước 5) |
| 8 | Rate limit toàn Gateway | RL-8 (§4), đếm sau cùng, chỉ với request đã qua mọi bước kiểm riêng ở trên |
| 9 | Breaker, chọn instance, gửi lại | §10 |

**Partner key:** lưu hash SHA-256, so sánh thời gian cố định, cho phép hai key cùng lúc khi xoay. Thiếu hoặc sai key → `401`; key đúng nhưng sai endpoint → `403` (contract `00-conventions` §3). Gateway gửi kèm `X-Gateway-Auth`, secret riêng cho từng service; service từ chối request partner không có header này.

**Header bảo mật trả về:** HSTS, `X-Content-Type-Options: nosniff`, `Cache-Control: no-store` cho `/auth/**`.

## 4. Rate limit

Cửa sổ trượt trong bộ nhớ, giữ tối đa 50 000 khóa. Vượt thì `429 RATE_LIMITED` + `Retry-After` (giây).

| Mã | Phạm vi | Ngưỡng | Cửa sổ | Trạng thái |
|---|---|---|---|---|
| RL-1 | Partner key, PP-API-01 | 50 | 1 s | Contract |
| RL-2 | Partner key, PP-API-09 | 10 | 1 s | Contract |
| RL-3 | IP, `/auth/login`, `/auth/sso/**` | 20 | 60 s | 📝 |
| RL-4 | IP, `/auth/register`, activation, password reset | 5 | 60 s | 📝 |
| RL-5 | IP, `/auth/refresh`, `/auth/logout` | 60 | 60 s | 📝 |
| RL-6 | `providerId`, mọi API cần đăng nhập | 30 | 1 s | 📝 Lễ tân dùng chung tài khoản nên để cao |
| RL-7 | `providerId`, upload ảnh | 30 | 60 s | 📝 |
| RL-8 | Toàn Gateway | 300 | 1 s | 📝 Chặn cuối: đếm sau cùng, chỉ request đã qua mọi bước kiểm riêng (IP, `Origin`, partner key, token, thu hồi, giới hạn partner / provider / upload) |

IPv6 gộp theo `/64`. Mọi ngưỡng là cấu hình, không ghi cứng.

## 5. Access token

| Hạng mục | Giá trị |
|---|---|
| Thời hạn | **15 phút** ✅ |
| Lớp ngoài | JWE compact, `alg: dir`, `enc: A256GCM`, `cty: JWT`, `kid` |
| Lớp trong | JWT ký `ES256`, `kid` |
| Giữ khóa ký | Chỉ Account |
| Giữ khóa mã hóa | Account, Gateway, Catalogue, Booking, Rating, PMS Integration, Search (từ 2026-12-01, CL-04) |
| Giữ khóa công khai | Như trên |
| Kiểm khi nhận | Danh sách `alg` / `enc` cố định, `kid` đã biết, chữ ký, `iss`, `aud`, `exp` (lệch giờ tối đa 5 s), `role`, có `sid`, `jti` |
| Xoay khóa | Phát khóa mới cho mọi bên kiểm **trước**, đổi `kid` phát ở Account, bỏ khóa cũ sau 16 phút |

Nội dung sau khi giải mã, phiên SSO (dữ liệu minh họa):

```json
{
  "iss": "pp-account",
  "aud": "pp-api",
  "sub": "0b7f4c2e-5d1a-4e8b-9c3f-6a2d8e1b7f40",
  "role": "PROVIDER",
  "jti": "5c0f0d9e-6f55-4f0e-9a51-2f7d1c1b8e11",
  "sid": "a6a2f6f5-7c0b-4b0c-8f0a-0a3b6d1d9c22",
  "idp": "GOOGLE",
  "idp_sub": "example-google-subject",
  "email": "provider@example.com",
  "name": "Example Hotel",
  "iat": 1795600000,
  "exp": 1795600900
}
```

Phiên local có `"idp": "LOCAL"` và không có `idp_sub`. `sid` = `refresh_token.family_id`. Không đưa `shard_id` vào token vì tài khoản có thể đổi shard (SM-04); service tra bằng `sub`.

## 6. Refresh token và cookie

| Hạng mục | Giá trị |
|---|---|
| Thời hạn | **7 ngày** ✅ tính từ lúc đăng nhập, không kéo dài |
| Dạng | `base64url(providerId).base64url(32 byte ngẫu nhiên)`; phần đầu chỉ để định tuyến shard (D05 §5.1) |
| Lưu | SHA-256 trong `refresh_token` |
| Cookie | `__Secure-pp_refresh`; **`HttpOnly`** ✅, `Secure`, `SameSite=Strict`, `Path=/api/v1/auth`, không đặt `Domain` |
| Điều kiện gọi `/auth/refresh`, `/auth/logout` | `Origin` đúng `PP_FE_ORIGIN` và có header `X-PP-Client` |
| Dùng lại trong 10 s sau khi bị thay | `409 REFRESH_IN_PROGRESS` (thời điểm thay = `issued_at` của token kế tiếp, không thêm cột) |
| Dùng lại sau 10 s | Thu hồi family, ghi `revoked:sid:{familyId}`, `401` |

## 7. Redis, Elasticsearch

| Kho | User | Quyền |
|---|---|---|
| Token Revocation Store | `pp-account` | Đọc ghi `revoked:*`, `login:fail:*`; lệnh cần cho Lua ở D04 R11 |
| | `pp-gateway` | Chỉ đọc `%R~revoked:*`; chỉ `GET`, `MGET` và nhóm lệnh kết nối |
| Account Routing Cache | `pp-account` | `route:*` |
| Search Cache | `pp-search` | Toàn bộ key của instance |
| Booking Routing Cache | `pp-booking` | `booking:*`, `room:*` |
| Elasticsearch | `pp-search` | HTTPS, chỉ index `pp-rooms-*` |

User `default` của mọi Redis bị tắt. TLS cho Redis, Eureka, Elasticsearch dùng CA nội bộ; D15 V5 (Tran Dinh Hai chốt 2026-11-26) mở rộng TLS cho mọi kết nối giữa các VM của PP; Kafka `SASL_SSL` 9093 và TLS cho Eureka chung trên Máy 4 CP đồng ý 2026-11-28 (K78), CP để CA của PP trong truststore riêng ([[design-rationales/architecture-design-rationales/11-deployment-view-rationale|Rationale 11]]).

**Eureka qua HTTPS** (2026-12-25, chưa merge, mặc định tắt): hai peer nghe HTTPS ở **28771, 28772**; HTTP 8771, 8772 chỉ còn mở trong lúc chuyển client, sau đó đóng. Công tắc và chứng chỉ ở [[technical-documents/devops/00-index|DevOps registry]].

| Key | TTL | Ghi bởi |
|---|---|---|
| `revoked:{jti}` | Thời gian còn lại + 60 s | Logout, luôn cùng với `revoked:sid`; không dựng lại từ DB |
| `revoked:sid:{familyId}` | 16 phút | Logout, dùng lại refresh token, reset mật khẩu, đóng tài khoản; dựng lại được từ `refresh_token.revoked_at` |
| `revoked:ready` | Không | Account, sau khi ghi lại xong |

Token Revocation Store bật AOF `appendfsync always` (lưu lượng ghi thấp). Account ghi lại mỗi 10 s các family có `revoked_at` trong 16 phút gần nhất; `SET` lặp lại không gây hại. Cần index `refresh_token (revoked_at)` (gộp PQ-54).

## 8. Kafka

ACL theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#8. ACL và phân vùng tin cậy|D06 §8]]. Quota `producer_byte_rate` (✅ CP K75, 2026-11-28): 5 MiB/s là trần tổng mọi topic của PP; bảng chia dưới đây là của PP, đổi bảng không phải sửa contract miễn tổng không vượt 5 MiB/s. Đơn vị KiB/s:

| `pp-search` | `pp-booking` | `pp-catalogue` | `pp-rating` | `pp-pms` | `pp-account` | `pp-event` | Tổng |
|---|---|---|---|---|---|---|---|
| 3072 | 1024 | 256 | 256 | 256 | 128 | 128 | 5120 |

Chiều CP → PP (✅ K75): CP cũng tách mỗi service một principal; các principal của CP tổng tối đa 1 MiB/s, tính cả `cp.*` và `pms.*`. Search có 3 MiB/s, khoảng 1,25 lần mức 2,5 MB/s ước tính ở trần contract, nên gần trần response search có thể chậm; đo ở GĐ2 rồi mới cân lại bảng.

## 9. Mã lỗi

Thân lỗi theo contract `00-conventions` §6.

| HTTP | Mã | Khi nào | FE làm gì |
|---|---|---|---|
| 401 | `TOKEN_MISSING`, `TOKEN_INVALID` | Không có hoặc sai token | Về trang đăng nhập |
| 401 | `TOKEN_EXPIRED` | Quá `exp` | Refresh một lần rồi gọi lại |
| 401 | `TOKEN_REVOKED`, `SESSION_REVOKED` | Đã thu hồi | Về trang đăng nhập |
| 401 | `INVALID_CREDENTIALS` | Sai email / phone hoặc mật khẩu | Báo lỗi ở form |
| 403 | `ACCOUNT_NOT_ACTIVATED` | Chưa kích hoạt | Cho gửi lại email |
| 403 | `FORBIDDEN` | Sai role hoặc không sở hữu | Báo không có quyền |
| 409 | `REFRESH_IN_PROGRESS` | Tab khác vừa refresh | Chờ ngắn, thử lại |
| 423 | `ACCOUNT_LOCKED` | Đang khóa | Hiện thời điểm mở |
| 429 | `RATE_LIMITED` | Vượt ngưỡng | Chờ `Retry-After` |
| 503 | `AUTH_SERVICE_UNAVAILABLE` | Không còn Account | Báo tạm gián đoạn, **không** báo sai mật khẩu |
| 503 | `AUTH_DATA_UNAVAILABLE` | Directory hoặc shard tài khoản lỗi, hoặc đang chuyển quốc gia (D05 §5.2) | Như trên; sau thao tác ghi hồ sơ thì đọc lại hồ sơ, không tự gửi lại |
| 503 | `AUTH_STATE_UNAVAILABLE` | Token Revocation Store lỗi | Giữ phiên, thử lại sau |
| 503 | `LOGOUT_PENDING` | Đăng xuất chưa ghi được thu hồi | Xóa token trong bộ nhớ, báo chưa hoàn tất |
| 503 | `SSO_PROVIDER_UNAVAILABLE` | Google lỗi | Gợi ý thử lại |
| 503 | `BOOKING_UNAVAILABLE` | Không còn Booking (mã của contract) | Thử lại sau |
| 503 | `LOCATIONS_UNAVAILABLE` | PP-API-01, EXP-PP-01: service giữ danh sách city không còn instance khỏe hoặc breaker mở (mã của contract, ✅ K74) | CP dùng bản cache 24 giờ |
| 503 | `SERVICE_UNAVAILABLE` | Service khác không còn instance | Chỉ vô hiệu phần đó |
| 503 | `DATA_SHARD_UNAVAILABLE` | Một shard lỗi | Nêu rõ phần bị ảnh hưởng |
| 504 | `OUTCOME_UNKNOWN` | Thao tác ghi hết thời gian chờ | Đọc lại trạng thái, không tự gửi lại |

Route partner chỉ dùng mã có trong contract: `GET` hết thời gian chờ trả `503` với `retryable = true`. PP-API-01 và EXP-PP-01 trả `LOCATIONS_UNAVAILABLE` (503, `retryable = true`), CP đồng ý 2026-11-28 (K74, contract PR #3 commit `bdbe8b7`).

## 10. Breaker, health check, Discovery

| Nhóm | Tham số | Giá trị |
|---|---|---|
| Breaker mỗi instance | Cửa sổ / tối thiểu | 10 / 5 lời gọi |
| | Mở khi | Lỗi từ 50%, hoặc 80% lời gọi chậm hơn 2 s |
| | Chờ khi mở | 10 s |
| | Lời gọi thử | 2 |
| Breaker Token Revocation Store | Mở khi | 5 lời gọi gần nhất lỗi từ 50%; chờ 2 s |
| Gửi lại | Số lần | 1, sang instance khác. Thao tác ghi: chỉ khi chưa gửi được gì (không mở được kết nối). `GET`, `HEAD`: cả khi kết nối bị đứt. Service đã trả lời hoặc hết timeout chờ trả lời thì không gửi lại |
| Health check của Gateway | Chu kỳ / timeout | 5 s / 1 s, gọi readiness |
| Eureka | Heartbeat / hết hạn lease / dọn | 5 s / 15 s / 5 s |
| | Gateway lấy danh sách | 5 s |
| | Self-preservation | Tắt |
| Timeout SQL, Redis trong service | | 1 s / 100 ms, luôn ngắn hơn timeout Gateway |

**Lỗi của instance (breaker):** không kết nối được, kết nối bị đứt, hết timeout, `500`, `502`, `504`, và `503` không có `X-Dependency-Failure`. **Không tính là lỗi:** mọi `4xx`, `503` có `X-Dependency-Failure`, client tự ngắt kết nối. Route `/auth/sso/**`, `/ratings/**`, `/pms/**` và hai route upload ảnh (`/providers/me/logo`, `/rooms/*/images/**`, chờ R2) chờ hệ thống ngoài subsystem nên câu trả lời chậm **không** tính vào luật chậm hơn 2 s; lỗi và hết timeout vẫn tính. `503` có `X-Dependency-Failure` được ghi với thời gian 0: thời gian chờ phía sau instance không làm nó thành lời gọi chậm. Breaker ghi kết quả khi nhận được header của câu trả lời, nên lỗi xảy ra trong lúc gửi body không được tính. Khi instance đang được thử lại (half-open) đã dùng hết lời gọi thử, request chuyển sang instance khác (chưa gửi đi nên cả thao tác ghi cũng chuyển được); không còn instance khác thì `503`.

**Hai giới hạn đã biết (Tran Nhat Minh ghi 2026-12-25 từ review code; giữ nguyên số ở bảng trên):** một lần health check không kịp 1 s loại instance đó tới vòng kiểm sau (khoảng 5 s), và nếu mọi instance của một service cùng trượt thì request tới service đó nhận `503` trong khoảng đó; sau khi mọi instance chết rồi bật lại, Gateway dùng lại chúng chậm hơn tối đa khoảng 6 s so với chỉ dựa vào Eureka (đo thử ở máy local: 30 s so với 24 s). Request bị RL-8 từ chối vẫn đã tính vào giới hạn riêng của người gọi (RL-3, RL-4, RL-5, RL-6, RL-7).

Eureka có thể giữ instance chết lâu hơn thời hạn lease; phải đo ở GĐ2. Failover nhanh dựa vào kết nối lỗi, breaker và health check, không dựa vào Eureka.

`Retry-After` của `503`: 10 s khi breaker mở, 5 s cho các trường hợp khác.

## 🔗 Liên kết kiến thức
- [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Rationale 07]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Walkthrough]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka Catalog]]
- [[technical-documents/devops/00-index|DevOps registry]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines]]
