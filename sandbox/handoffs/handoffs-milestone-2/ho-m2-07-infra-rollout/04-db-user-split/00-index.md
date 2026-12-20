---
id: HO-M2-07-04
tags: [handoffs, milestone-2, postgresql, flyway, security, machine-6, devops, pps]
aliases: [DB user split, Tách user database]
created: 2026-12-19
updated: 2026-12-19
---
# 🔑 HO-M2-07 04 - Tách user database: user ứng dụng, user Flyway

> [!abstract] TL;DR
> Khi làm PLAN-M2-07 S11 Bước 1 (PQ-822), kiểm Máy 6 thấy **mọi service đăng nhập database bằng superuser** của container, ở cả 15 database, và mật khẩu superuser nằm trong `ENV_M1`, `ENV_M2`. Tách thành `<db>_app` (chỉ dữ liệu) và `<db>_migration` (Flyway, chủ schema) bằng [pps-deploy#20](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/20); áp lên Máy 6 ngày 2026-12-19. Không phải sửa code service.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/00-index|HO-M2-07]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/03-m6-redis-command-fix/00-index|03 Redis Máy 6]]

## 1. Hiện trạng trước 2026-12-19

| Mục | Thực tế |
|---|---|
| User service dùng | `POSTGRES_USER` của image, ví dụ `account_global`: **superuser** |
| Bảng | Chỉ `flyway_schema_history` ở 7 database đang nối (global, rating, event_notification, pms_integration); 8 shard VN, TH rỗng |
| Mật khẩu superuser | Trong `ENV_M1`, `ENV_M2` (GitHub secret) và `.env` Máy 1, 2 |

PostgreSQL 17 không cho bỏ quyền superuser của user khởi tạo, nên giữ nó và thêm user mới.

## 2. Sau khi tách

| User | Quyền | Ai dùng |
|---|---|---|
| `<db>_app` | `USAGE` schema; đọc, ghi bảng, sequence, kể cả bảng tạo sau (default privileges); không `CREATE` | Service (`PP_DB_<DS>_USERNAME`) |
| `<db>_migration` | Chủ schema `public`, mọi bảng, sequence | Flyway (`SPRING_FLYWAY_USER`) |
| `<db>` (superuser) | Như cũ | Chỉ Máy 6: healthcheck, backup, init |
| `pp_readonly` | Không đổi | pgAdmin |

## 3. Cách áp (2026-12-19)

1. Thử script trên `postgres:17.12` tạm ở laptop: chạy 2 lần; bảng, sequence identity chuyển owner; `_app` ghi được, tạo bảng bị từ chối; bảng tạo sau `_app` vẫn ghi được.
2. Laptop: backup `.secrets/{m6.env,env-m6,env-m1,env-m2}.bak-20261219`; `gen-secrets.sh m6` thêm 30 mật khẩu; `build-env.sh m6 m1 m2`. `env-m1`, `env-m2` không còn mật khẩu superuser.
3. Máy 6: backup `.env.bak-20261219`, `compose.yaml.bak-20261219`; chép `.env`, `init/20-app-users.sh`, `compose.yaml` mới (`docker compose config` OK). Container **chưa tạo lại**: lần `docker compose up -d` tới sẽ tạo lại 15 PostgreSQL (chỉ thêm biến môi trường cho init), service mất kết nối database vài giây.
4. `scripts/create-db-users.sh m6`: `OK` 15/15.
5. Env pool: dòng 33 → 107 ghi user, mật khẩu mới; dòng 169 → 183 mật khẩu superuser (chỉ Máy 6).
6. Sau merge #20 (03:02Z): `ENV_M1`, `ENV_M2` cập nhật 03:04Z; deploy lại cùng tag Rating (thử trước), Catalogue, Account, Booking, Search, Event Notification, PMS Integration: cả 7 run `success`, healthy.
7. Kiểm: log Flyway `Successfully validated` bằng `<db>_migration`; `pg_stat_activity` ở 7 database chỉ còn `<db>_app`; `check-m6.sh` mọi dòng OK; `api-pp/actuator/health` `200`.
8. Env pool: 28 dòng của 7 database đang nối thành `Đã nhập GitHub`. Bản env pool cũ ở `D:\RMIT\system-architecture\` (2026-12-14, gần như trống) đã xóa theo yêu cầu người dùng; bản dùng là `Downloads\pps-env-pool-main.xlsx`.

## 4. Lưu ý cho dev

- Migration Flyway chạy bằng `<db>_migration`; Hibernate `validate` chạy bằng `<db>_app`. Đừng tạo bảng bằng JPA `ddl-auto=update` trên deploy: `_app` không có quyền.
- Khi thêm định tuyến shard VN, TH: Flyway từng shard dùng `<db>_migration`, mật khẩu `PP_DB_<DS>_MIGRATION_PASSWORD` (đã có trong `.secrets/m6.env`, env pool).
- Local không đổi: stack local vẫn một user `pps`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/14-guide-s11-secrets|Guide S11]] Bước 1
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking|Plan Status Tracking]] (S11-6)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/02-pending-questions/02-closed-history|PQ-822]]
