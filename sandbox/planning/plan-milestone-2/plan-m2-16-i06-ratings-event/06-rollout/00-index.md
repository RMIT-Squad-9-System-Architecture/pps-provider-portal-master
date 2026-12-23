---
id: PLAN-M2-16
tags: [moc, planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-23
---
# 🚀 PLAN-M2-16 - I06 Rollout (Mục lục)

> [!abstract] TL;DR
> Không cần secret mới. Rating chờ CP báo có dữ liệu mẫu. Các bước chung ở [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index|PLAN-M2-16]]

## Các bước S

| Bước | Việc | Ai |
|---|---|---|
| S1 | Xong bước S1, S2 của I03 (biến, topic) | Luong Chi Bach |
| S2 | Merge, deploy `pps-event-notification-service` #5 ở Máy 2 | Luong Chi Bach |
| S3 | CP báo dữ liệu mẫu đã lên | Team CP |
| S4 | Merge, deploy `pps-rating-service` #6 ở Máy 1 | Luong Chi Bach |
| S5 | Kiểm trên `main` | Luong Chi Bach, Tran Dinh Hai |

## Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/01-config-and-secrets\|Cấu hình và secret]] | Biến môi trường, tên secret, topic |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/02-deploy-and-migrate\|Deploy và migration]] | Thứ tự merge, Flyway |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/03-verify-on-main\|Kiểm trên main]] | Smoke test, log, bằng chứng |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/04-rollback\|Rollback]] | Quay về bản trước |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
