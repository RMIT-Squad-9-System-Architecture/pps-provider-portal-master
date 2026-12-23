---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-23
---
# 📦 PLAN-M2-13 - I03 Deploy và migration

> [!abstract] TL;DR
> Service tự chạy migration khi khởi động, bằng user migration riêng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/00-index|06-rollout]]

## Migration DB

Flyway chạy cho `catalogue_global`, rồi `catalogue_vn`, `catalogue_th`. Search chạy tương tự cho `search_global`, `search_vn`, `search_th`. Lỗi ở một database thì service không lên, nên không nhận request với schema dở dang.

## Deploy service

Bình thường: merge vào `main` → CI build image → `pps-deploy` đưa lên máy. Khi GitHub Actions hết phút: deploy tay, xem [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]]. Catalogue chạy một bản ở Máy 1; Search chạy hai bản ở Máy 1, Máy 2.

## Thứ tự bật

Catalogue lên trước Booking: Booking cần event chi nhánh, phòng để biết phòng nào đang bán. Topic dạng compact nên Booking lên sau vẫn đọc lại được từ đầu.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
