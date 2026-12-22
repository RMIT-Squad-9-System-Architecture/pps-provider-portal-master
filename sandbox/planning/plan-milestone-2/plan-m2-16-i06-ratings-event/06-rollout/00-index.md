---
id: PLAN-M2-16
tags: [moc, planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# 🚀 PLAN-M2-16 - I06 Rollout (Mục lục)

> [!abstract] TL;DR
> Nhẹ hơn I03, I05: không cần secret mới, chỉ tạo topic rồi merge.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index|PLAN-M2-16]]

## Các bước S

| Bước | Việc | Ai |
|---|---|---|
| S1 | Merge PR `pps-deploy` có topic của I06 | Tran Dinh Hai, sau khi được review |
| S2 | Báo kênh squad, chạy lại `create-topics.sh` trên Máy 4 | Luong Chi Bach |
| S3 | Merge `pps-rating-service`, kiểm trên `main` | Tran Dinh Hai |
| S4 | Merge `pps-event-notification-service` | Tran Dinh Hai |

## Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/01-config-and-secrets\|Cấu hình và secret]] | Biến môi trường, tên secret, topic |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/02-deploy-and-migrate\|Deploy và migration]] | Thứ tự merge, Flyway |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/03-verify-on-main\|Kiểm trên main]] | Smoke test, log, bằng chứng |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/04-rollback\|Rollback]] | Quay về bản trước |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
