---
id: PLAN-M2-49
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
domain: I01
status: Draft
created: 2027-01-01
updated: 2027-01-01
---
# ↩️ PLAN-M2-49 - Rollback

> [!abstract] TL;DR
> Tắt công tắc theo chiều ngược: 3, 2, 1. Không cần quay lại code hay database.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/03-verify-on-main|Kiểm trên main]]

| Lỗi ở | Làm |
|---|---|
| R4 | Để trống `EUREKA_SERVER_TLS`, deploy `discovery` |
| R5 | Để trống `EUREKA_TLS` ở máy có lỗi, deploy lại service đó hoặc Gateway. HTTP vẫn mở nên vào lại được ngay |
| R6 | Để trống `EUREKA_PLAIN_OFF`, deploy `discovery`. Service chưa chuyển sẽ tự đăng ký lại |
| R3 | GitHub Actions của `pps-deploy` → deploy → Run workflow, chọn Discovery và tag đã ghi ở R3 |

> [!danger] Không tắt công tắc 1 khi công tắc 2 còn bật
> Service sẽ gọi vào cổng HTTPS không còn mở và biến mất khỏi danh bạ. Máy 1 và 2 không tự chặn được lỗi này.
