---
id: PLAN-M2-13
tags: [moc, planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-21
---
# 🚀 PLAN-M2-13 - I03 Rollout (Mục lục)

> [!abstract] TL;DR
> Merge `pps-deploy` trước, thêm secret và tạo topic, rồi mới merge service. Merge service là deploy.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/00-index|PLAN-M2-13]]

## Các bước S

| Bước | Việc | Ai |
|---|---|---|
| S1 | Merge PR `pps-deploy` #26 | Tran Dinh Hai, sau khi được review |
| S2 | Thêm 4 biến vào `ENV_M1` | Luong Chi Bach |
| S3 | Báo kênh squad, chạy `create-topics.sh` trên Máy 4 | Luong Chi Bach |
| S4 | Merge PR `pps-catalogue-service` #4 | Tran Dinh Hai |
| S5 | Kiểm trên `main` | Tran Dinh Hai |
| S6 | Lặp lại với nhánh S5-30, sau khi có topic inventory (PR deploy của I05) | Như trên |

## Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/01-config-and-secrets\|Cấu hình và secret]] | Biến môi trường, tên secret, topic |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/02-deploy-and-migrate\|Deploy và migration]] | Thứ tự merge, Flyway |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/03-verify-on-main\|Kiểm trên main]] | Smoke test, log, bằng chứng |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/04-rollback\|Rollback]] | Quay về bản trước |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
