---
id: PLAN-M2-07-04-14
tags: [planning, milestone-2, deployment, security, secrets, flyway, redis, guide, pps]
aliases: [Guide S11 secret, Rollout S11, Secrets M2]
created: 2026-12-19
updated: 2026-12-19
---
# 🔐 Guide S11 - Secret và cấu hình bảo mật nội bộ

> [!abstract] TL;DR
> Đưa các secret và quyền mà thiết kế bắt buộc (registry, SDD 01, 02) lên môi trường thật. Đi trước S12, S10 vì đang **chặn đăng nhập**:
> - user ứng dụng và user Flyway riêng cho 15 database, thay cho superuser đang dùng (PQ-822 chốt tách ngay, 2026-12-19);
> - Redis Revocation: hai user (Account ghi, Gateway chỉ đọc `revoked:*`), chính sách đuổi key đúng SDD 02;
> - khóa token JWE, JWT và secret Gateway → service;
> - Compose truyền các giá trị trên, deploy lại, kiểm.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/13-guide-s10-kafka-topics|13 Guide S10]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/15-guide-s12-external-services|15 Guide S12]]

## 📍 Tiến độ (cập nhật 2026-12-19)

| Bước | Việc | Ai | Trạng thái |
|---|---|---|---|
| 0 | Chốt PQ-822 | Luong Chi Bach | ✅ 2026-12-19: tách ngay |
| 1 | User ứng dụng, user Flyway trên 15 database Máy 6 | Claude script, người dùng cho phép | ✅ 2026-12-19 (pps-deploy#20, HO-M2-02 04) |
| 2 | Redis Revocation: user, chính sách đuổi key | Claude PR, áp tay Máy 6 | ✅ 2026-12-19 (pps-deploy#21, HO-M2-02 05) |
| 3 | `gen-app-keys.sh`: khóa JWE, JWT, secret Gateway | Claude PR | ✅ 2026-12-19 (pps-deploy#22) |
| 4 | Compose truyền giá trị cho 7 service và Gateway | Claude PR | ✅ 2026-12-19 (pps-deploy#22) |
| 5 | `PARTNER_CP_KEY_HASHES` | PP tự sinh (`gen-app-keys.sh`), Luong Chi Bach gửi Lam | ✅ 2026-12-19 (pps-deploy#23) |
| 6 | Env pool, `ENV_M*`, deploy lại | Claude (người dùng cho phép) | ⬜ |
| 7 | Kiểm | Claude | ⬜ |

Trạng thái chính thức: [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking|Plan Status Tracking]] (S11-1 → S11-7).

## 1. Hiện trạng (kiểm 2026-12-18, 2026-12-19)

| Mục | Thiết kế | Đang chạy |
|---|---|---|
| User database | User ứng dụng chỉ đọc, ghi dữ liệu; Flyway user riêng có quyền đổi schema (`PP_DB_<DATASOURCE>_MIGRATION_*`) | Kiểm 2026-12-19: service đăng nhập bằng **superuser** của container (`POSTGRES_USER`, ví dụ `account_global`) ở cả 15 database; bảng duy nhất là `flyway_schema_history` (7 database global hoặc một database) |
| Revocation Store (Máy 6 cổng 6382) | Account ghi, Gateway chỉ đọc `revoked:*`; `noeviction` | Chỉ user `default` toàn quyền, Gateway dùng nó; `allkeys-lru` (sau pps-deploy#18) |
| 3 Redis còn lại | `volatile-lru` | `allkeys-lru` |
| `JWE_ENC_KEYS`, `JWE_ACTIVE_KID` | AES 256 theo `kid`, 6 service | Chỉ Account đọc (mặc định rỗng); Compose không truyền |
| `JWT_SIGNING_PRIVATE_KEY`, `JWT_VERIFY_PUBLIC_KEYS` | ES256; khóa riêng chỉ Account | Chưa service nào đọc |
| `GATEWAY_SERVICE_SECRET_CATALOGUE`, `_BOOKING` | Mỗi service một giá trị | Chưa có |

Biến chưa có code đọc vẫn truyền sẵn như R2 ở S9: khi feature lên `main` thì không phải đổi hạ tầng.

## Bước 1: user ứng dụng và user Flyway (làm trước, khi bảng còn rỗng)

Superuser do image tạo (`<db>`, mật khẩu `PP_DB_<DB>_PASSWORD`) là user khởi tạo, PostgreSQL 17 không cho bỏ quyền superuser của nó. Nên giữ nó **chỉ cho quản trị trên Máy 6** (healthcheck, backup `pg_dump`, init) và thêm hai user mới cho mỗi database:

| User | Quyền | Mật khẩu (`.secrets/m6.env`, `gen-secrets.sh m6`) |
|---|---|---|
| `<db>_migration` | Chủ schema `public` và mọi bảng, sequence; không superuser | `PP_DB_<DB>_MIGRATION_PASSWORD` |
| `<db>_app` | `USAGE` schema; `SELECT, INSERT, UPDATE, DELETE` bảng; `USAGE, SELECT, UPDATE` sequence; kể cả bảng tạo sau (`ALTER DEFAULT PRIVILEGES FOR ROLE <db>_migration`); không `CREATE` | `PP_DB_<DB>_APP_PASSWORD` |

`pp_readonly` giữ nguyên.

| Việc | File |
|---|---|
| Script chạy lại được: tạo hai user, chuyển owner `flyway_schema_history` và schema `public` sang `<db>_migration`, cấp quyền | `scripts/create-db-users.sh` (mới), `machines/m6/init/20-app-users.sh` (volume mới) |
| Thêm 30 dòng `# gen` | `machines/m6/env.example` |
| 7 datasource đang nối (global, rating, event_notification, pms_integration): service đăng nhập bằng `<db>_app`; Flyway bằng `<db>_migration` qua `SPRING_FLYWAY_USER`, `SPRING_FLYWAY_PASSWORD` (Flyway auto-config của Spring Boot 4.2, cùng URL datasource) | `machines/m1`, `m2/compose.yaml`, `env.example` |

Tên biến trong container không đổi (`PP_DB_<DS>_USERNAME`, `_PASSWORD`): **không cần sửa code**. `ENV_M1`, `ENV_M2` không còn chứa mật khẩu superuser. Khi dev thêm định tuyến shard VN, TH, Flyway cho từng shard dùng `PP_DB_<DS>_MIGRATION_*`.

Thứ tự để không gián đoạn: chạy script trên Máy 6 (service vẫn dùng superuser, chạy bình thường) → `ENV_M1`, `ENV_M2` → deploy lại.

**Kiểm:** script in `OK <db>` cho 15 database; owner bảng là `<db>_migration`; `<db>_app` `CREATE TABLE` bị từ chối; service `healthy`, log Flyway `Successfully validated`.

## Bước 2: Redis Revocation và chính sách đuổi key (PR `pps-deploy`, áp tay Máy 6)

| Redis | Thay đổi |
|---|---|
| Revocation (6382) | `--maxmemory-policy noeviction`; thêm user `pp-account` (`~revoked:* +@read +@write +@connection -@dangerous +info`), `pp-gateway` (`~revoked:* +@read +@connection -@dangerous +info`; `+info` cho health check của Spring); mật khẩu `PP_REDIS_REVOCATION_ACCOUNT_PASSWORD`, `_GATEWAY_PASSWORD` (`gen-secrets.sh m6`) |
| Account routing, Search cache, Booking routing | `--maxmemory-policy volatile-lru` (SDD 02). Key không có TTL sẽ không bị đuổi: service phải đặt TTL cho cache |

Giữ quy tắc của pps-deploy#18: đối số có `>` phải trong nháy. Áp như #18: chép `compose.yaml`, tạo lại 4 Redis. Gateway (Máy 4) đổi `REVOCATION_REDIS_URL` sang user `pp-gateway` ở Bước 4.

**Kiểm:** `scripts/check-m6.sh` đổi giá trị mong đợi theo bảng trên, mọi dòng `OK`; `pp-gateway` ghi key bị `NOPERM`.

## Bước 3: sinh khóa (✅ pps-deploy#22)

`scripts/gen-app-keys.sh` ghi vào `.secrets/app-keys.env` (giữ giá trị cũ khi chạy lại). SDD 01 §5 cố định thuật toán; định dạng chọn là **JWK JSON một dòng**, đọc bằng Nimbus (`JWKSet.parse`, `ECKey.parse`):

| Biến | Giá trị |
|---|---|
| `JWE_ENC_KEYS` | `{"keys":[{"kty":"oct","kid":"enc-<ngày>","use":"enc","alg":"dir","enc":"A256GCM","k":"…"}]}` |
| `JWE_ACTIVE_KID` | `enc-<ngày>` |
| `JWT_SIGNING_PRIVATE_KEY` | `{"kty":"EC","crv":"P-256","kid":"sig-<ngày>","use":"sig","alg":"ES256","x":"…","y":"…","d":"…"}` |
| `JWT_VERIFY_PUBLIC_KEYS` | `{"keys":[ như trên, không có "d" ]}` |
| `GATEWAY_SERVICE_SECRET_CATALOGUE`, `_BOOKING` | 48 ký tự ngẫu nhiên |

Xoay khóa (SDD 01 §5): thêm khóa mới vào JWK Set, phát cho mọi bên kiểm trước, đổi `JWE_ACTIVE_KID`, bỏ khóa cũ sau 16 phút. Hiện sửa tay.

## Bước 4: Compose (PR `pps-deploy`)

| Máy | Service | Thêm |
|---|---|---|
| 1, 2 | Account | `JWE_*`, `JWT_SIGNING_PRIVATE_KEY`, `JWT_VERIFY_PUBLIC_KEYS`, `REVOCATION_REDIS_*` (user `pp-account`), `SPRING_FLYWAY_*` |
| 1 | Catalogue | `JWE_ENC_KEYS`, `JWT_VERIFY_PUBLIC_KEYS`, `GATEWAY_SERVICE_SECRET_CATALOGUE`, `SPRING_FLYWAY_*` |
| 1, 2 | Booking | `JWE_*`, `JWT_VERIFY_PUBLIC_KEYS`, `GATEWAY_SERVICE_SECRET_BOOKING`, `SPRING_FLYWAY_*` |
| 1 | Rating; 2 PMS Integration | `JWE_*`, `JWT_VERIFY_PUBLIC_KEYS`, `SPRING_FLYWAY_*` |
| 1, 2 | Search; 2 Event Notification | `SPRING_FLYWAY_*` |
| 4 | Gateway | `JWE_*`, `JWT_VERIFY_PUBLIC_KEYS`, `GATEWAY_SERVICE_SECRET_*`, `REVOCATION_REDIS_URL` dùng `pp-gateway` |

`env.example` từng máy thêm tên; `build-env.sh` báo thiếu tới khi đủ.

## Bước 5: `PARTNER_CP_KEY_HASHES` (✅ pps-deploy#23)

Chốt 2026-12-19: PP tự sinh partner key (`PARTNER_CP_KEY`, `ppcp_` + 48 ký tự) bằng `gen-app-keys.sh`, gửi Lam qua kênh riêng. Gateway chỉ nhận `PARTNER_CP_KEY_HASHES` (SHA-256 hex chữ thường; hai hash cách dấu phẩy khi xoay). Key chỉ dùng chiều CP → PP; nếu PP cần gọi REST sang CP, CP cấp key khác.

## Bước 6: env pool, secret, deploy lại

Như S9 Bước 6: `build-env.sh m1 m2 m4 m6` complete → `gh secret set ENV_M1, ENV_M2, ENV_M4` → deploy lại cùng tag (Máy 6 áp tay ở Bước 1, 2). Env pool: thêm dòng cho biến mới, trạng thái `Đã nhập GitHub`.

## Bước 7: kiểm

| Kiểm | Mong đợi |
|---|---|
| `scripts/check-m6.sh` | Mọi dòng `OK` với giá trị mới |
| `scripts/status.sh` | Mọi service `healthy` |
| Log khởi động service có Flyway | `Successfully validated` bằng user `<db>_migration` |
| `api-pp/actuator/health` | `200` |
| Đăng nhập thử (khi feature token có trên `main`) | Có access token; đăng xuất xong token bị Gateway từ chối |

## Lỗi thường gặp

| Lỗi | Nguyên nhân | Cách xử lý |
|---|---|---|
| Service không lên, `permission denied for schema public` | Flyway vẫn chạy bằng `<db>_app` | Kiểm `SPRING_FLYWAY_USER` trong container |
| `must be owner of table` khi migrate | Còn bảng chưa chuyển owner | Chạy lại script Bước 1 (chạy lại an toàn) |
| Gateway `503` ở API cần đăng nhập | Sai user, mật khẩu Revocation | So `REVOCATION_REDIS_URL` với `check-m6.sh` |
| `OOM command not allowed` ở Redis | `noeviction`, `volatile-lru` khi đầy | Kiểm key thiếu TTL; tăng `maxmemory` phải hỏi trước (RAM Máy 6) |

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/00-index|DevOps registry]] (`JWE_*`, `JWT_*`, `REVOCATION_*`, `PP_DB_*_MIGRATION_*`)
- [[technical-documents/sdd/01-edge-security-resilience|SDD 01]] · [[technical-documents/sdd/02-data-storage|SDD 02]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-02-infra-rollout/03-m6-redis-command-fix/00-index|HO-M2-02 03]] (quy tắc quote lệnh Redis)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/12-infra-gap-review|Rà soát infra]] §3 S11
