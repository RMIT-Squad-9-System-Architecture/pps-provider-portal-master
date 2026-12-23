---
id: PLAN-M2-13
tags: [moc, planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-23
---
# 🚀 PLAN-M2-13 - I03 Rollout (Mục lục)

> [!abstract] TL;DR
> Các bước chung cho I03 đến I06 (thứ tự merge, chuẩn bị server, deploy tay) ở [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]]. GitHub Actions hết phút nên merge **không** tự deploy.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/00-index|PLAN-M2-13]]

## Các bước S

| Bước | Việc | Ai |
|---|---|---|
| S1 | Thêm 12 biến database vào `ENV_M1`, 8 biến và `R2_ROOM_IMAGES_PUBLIC_URL` vào `ENV_M2` | Luong Chi Bach |
| S2 | Merge `pps-deploy` #26, báo kênh squad, chạy `create-topics.sh` trên Máy 4 | Luong Chi Bach |
| S3 | Tạo `pg_trgm` cho `search_vn`, `search_th` trên Máy 6 | Luong Chi Bach |
| S4 | Merge, deploy `pps-catalogue-service` #4 | Luong Chi Bach |
| S5 | Merge, deploy `pps-search-service` #5, sau Booking và Event | Luong Chi Bach |
| S6 | Kiểm trên `main` | Luong Chi Bach, Tran Dinh Hai |

## Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/01-config-and-secrets\|Cấu hình và secret]] | Biến môi trường, tên secret, topic |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/02-deploy-and-migrate\|Deploy và migration]] | Thứ tự merge, Flyway |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/03-verify-on-main\|Kiểm trên main]] | Smoke test, log, bằng chứng |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/04-rollback\|Rollback]] | Quay về bản trước |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains\|Phát hành I03 đến I06]] | Thứ tự 8 PR, chuẩn bị server, CI và deploy tay |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/06-kafka-smoke-test\|Kiểm Kafka]] | Script đóng vai CP, kết quả phải thấy |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
