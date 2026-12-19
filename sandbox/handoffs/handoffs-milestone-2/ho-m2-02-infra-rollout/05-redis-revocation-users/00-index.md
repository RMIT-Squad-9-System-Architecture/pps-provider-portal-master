---
id: HO-M2-02-05
tags: [handoffs, milestone-2, redis, security, machine-6, devops, pps]
aliases: [Redis revocation users, User Redis thu hồi token]
created: 2026-12-19
updated: 2026-12-19
---
# 🛡️ HO-M2-02 05 - User Token Revocation Store, chính sách đuổi key

> [!abstract] TL;DR
> PLAN-M2-07 S11 Bước 2 (S11-3). Gateway đọc Token Revocation Store bằng user `default` (toàn quyền, xóa được `revoked:*`), và cả 4 Redis `allkeys-lru`: đầy bộ nhớ thì có thể đuổi token đã thu hồi. Sửa bằng [pps-deploy#21](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/21), áp ngày 2026-12-19.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-02-infra-rollout/00-index|HO-M2-02]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-02-infra-rollout/04-db-user-split/00-index|04 Tách user database]]

## 1. Sau khi sửa

| Redis (Máy 6) | Chính sách | User |
|---|---|---|
| Revocation (6382) | `noeviction` | `default` (chỉ Máy 6), `readonly`, `pp-account` (ghi `revoked:*`), `pp-gateway` (đọc `revoked:*`); hai user mới `-@dangerous +info` |
| Account routing (6381), Search cache (6383), Booking routing (6384) | `volatile-lru` | Như cũ |

`volatile-lru` chỉ đuổi key có TTL: service phải đặt TTL cho key cache, nếu không Redis đầy sẽ báo `OOM command not allowed`.

## 2. Cách áp (2026-12-19)

1. Thử ACL trên `redis:7.4.12-alpine` tạm: `pp-gateway` chạy được `EXISTS`, `GET`, `INFO`, `HELLO 3`, `CLIENT SETINFO`; `SET`, `KEYS`, `FLUSHALL` bị `NOPERM`. `pp-account` ghi `revoked:*`, ghi key khác bị từ chối.
2. Laptop: backup `.secrets/*.bak-20261219b`; `gen-secrets.sh m6` thêm `PP_REDIS_REVOCATION_ACCOUNT_PASSWORD`, `_GATEWAY_PASSWORD`; `build-env.sh m6 m1 m2 m4`. `env-m4` không còn mật khẩu `default`.
3. Máy 6: backup `.env.bak-20261219b`, `compose.yaml.bak-20261219b`; chép bản mới; `docker compose up -d --no-deps` 4 Redis (cả 4 rỗng). `check-m6.sh`: mọi dòng OK.
4. Sau merge: `ENV_M4`, `ENV_M1`, `ENV_M2`; deploy lại Gateway (`sha-c087f4c`), Account (`sha-6a0504d`) cùng tag. `CLIENT LIST` thấy Gateway bằng `pp-gateway`; ACL log chỉ có 3 lệnh thử cố ý của `check-m6`; `api-pp` `200`.
5. Env pool dòng 119: hai mật khẩu mới và mật khẩu `default`, `Đã nhập GitHub`.

## 3. Còn lại

- SDD 02 ghi Revocation ở 6381, Account routing 6382; deploy ngược lại. Sửa SDD cho khớp deploy.
- Account chưa đọc `REVOCATION_REDIS_URL`: có sẵn khi feature token lên `main`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/14-guide-s11-secrets|Guide S11]] Bước 2
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-02-infra-rollout/03-m6-redis-command-fix/00-index|HO-M2-02 03]] (quy tắc quote lệnh Redis)
- [[technical-documents/sdd/02-data-storage|SDD 02]]
