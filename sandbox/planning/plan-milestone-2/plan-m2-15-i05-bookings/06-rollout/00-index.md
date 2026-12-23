---
id: PLAN-M2-15
tags: [moc, planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-23
---
# 🚀 PLAN-M2-15 - I05 Rollout (Mục lục)

> [!abstract] TL;DR
> Đi sau Catalogue. Các bước chung (biến, topic, deploy tay) ở [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/00-index|PLAN-M2-15]]

## Các bước S

| Bước | Việc | Ai |
|---|---|---|
| S1 | Xong bước S1, S2 của I03 (biến, topic), Catalogue #4 đã chạy | Luong Chi Bach |
| S2 | Merge, deploy `pps-booking-service` #5: Máy 1 rồi Máy 2 | Luong Chi Bach |
| S3 | Chạy [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/06-kafka-smoke-test\|Kiểm Kafka]], kiểm trên `main` | Luong Chi Bach, Tran Dinh Hai |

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
