---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, pps]
domain: I01
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# PLAN-M2-11 - I01 Cấu hình và secret

> [!abstract] TL;DR
> Biến mới của I01, secret chỉ ghi tên, topic và quyền Kafka. Giá trị và cách điền nằm ở runbook.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/00-index|06-rollout]]

## Biến môi trường

Danh mục đầy đủ: [[technical-documents/devops/00-index|DevOps registry]]. Theo từng máy: phụ lục của [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/02-deploy-and-migrate|runbook]].

| Biến | Máy | Điền |
|---|---|---|
| `PP_FE_ORIGIN`, `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `PP_SEED_OWNER_PASSWORD` | 1, 2 | Tay |
| `PP_ACCOUNT_ROUTE_HMAC_KEY`, `GATEWAY_SERVICE_SECRET_*`, `EUREKA_<SERVICE>_PASSWORD` | 1, 2, 4 | Script |
| `PP_API_BASE_URL`, `GOOGLE_CLIENT_ID`, `R2_ROOM_IMAGES_PUBLIC_URL`, `R2_PROVIDER_LOGOS_PUBLIC_URL` | 3 | Tay, trừ URL API |
| `PP_ACCOUNT_RECOVERY_MODE` | 1, 2 | Để `false`; chỉ bật sau khi khôi phục `account_global` từ backup |

## Secret (chỉ ghi tên)

`ENV_M1` → `ENV_M4` của `pps-deploy`; không có secret tên mới.

## Topic và ACL Kafka

| Mục | Giá trị |
|---|---|
| Topic | `pp.account.provider-changed` (3 partition, compact) và `.dlt` (runbook bước 4b) |
| ACL | Chưa có (S5-23 và TD-06 để sau); khi làm, Account cần `Write`, `Describe` trên transactional id `pp.account.provider-changed` |

## Google Console

Client `pp-web`: `https://app-pp.roomscanner.me/auth/google/callback`, `http://localhost:3000/auth/google/callback`, `http://localhost:5173/auth/google/callback` (đã đăng ký 2026-12-22).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/02-deploy-and-migrate|Runbook]]
