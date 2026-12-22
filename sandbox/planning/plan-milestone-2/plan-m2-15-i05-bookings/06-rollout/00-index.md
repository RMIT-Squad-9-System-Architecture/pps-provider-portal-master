---
id: PLAN-M2-15
tags: [moc, planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-21
---
# 🚀 PLAN-M2-15 - I05 Rollout (Mục lục)

> [!abstract] TL;DR
> Đi sau I03. Merge `pps-deploy` trước, thêm secret và tạo topic, rồi mới merge service.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/00-index|PLAN-M2-15]]

## Các bước S

| Bước | Việc | Ai |
|---|---|---|
| S1 | Xong rollout I03 tới bước S5 | Tran Dinh Hai |
| S2 | Mở, merge PR `pps-deploy` của S5-46 | Tran Dinh Hai, sau khi được review |
| S3 | Thêm 4 biến vào `ENV_M1` **và** `ENV_M2` | Luong Chi Bach |
| S4 | Báo kênh squad, chạy lại `create-topics.sh` trên Máy 4 | Luong Chi Bach |
| S5 | Merge PR `pps-booking-service`, rồi nhánh S5-30 của Catalogue | Tran Dinh Hai |
| S6 | Kiểm trên `main` | Tran Dinh Hai |

## Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/06-rollout/01-config-and-secrets\|Cấu hình và secret]] | Biến môi trường, tên secret, topic |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/06-rollout/02-deploy-and-migrate\|Deploy và migration]] | Thứ tự merge, Flyway |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/06-rollout/03-verify-on-main\|Kiểm trên main]] | Smoke test, log, bằng chứng |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/06-rollout/04-rollback\|Rollback]] | Quay về bản trước |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/00-index|I03 Rollout]]
