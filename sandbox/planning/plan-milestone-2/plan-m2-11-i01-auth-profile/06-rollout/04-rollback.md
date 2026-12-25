---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, pps]
domain: I01
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# PLAN-M2-11 - I01 Rollback

> [!abstract] TL;DR
> Cách quay lại nằm ở từng bước của runbook; note này ghi các điểm dễ sai.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/00-index|06-rollout]]

| Tình huống | Làm gì |
|---|---|
| Discovery hỏng ở bước 4 | Revert `pps-deploy` #27 rồi deploy lại Discovery cũ; làm cả hai |
| Account, Gateway, web hỏng ở bước 5 | `redeploy` tag cũ theo thứ tự ngược. Chưa thử Account cũ trên schema mới, nên ưu tiên sửa tiến |
| Redis ở bước 7 | Chép lại `compose.yaml.bak-i01`, `.env.bak-i01`, rồi chạy lại `create-redis-users.sh` |
| Sau bước 8 | Chỉ quay lại được khi trả lại mật khẩu Eureka dùng chung từ bản sao |

Chi tiết lệnh: [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/02-deploy-and-migrate|runbook]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/02-deploy-and-migrate|Runbook]]
