---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-23
---
# 📦 PLAN-M2-16 - I06 Deploy và migration

> [!abstract] TL;DR
> Rating ở Máy 1, Event Notification ở Máy 2, mỗi service một bản.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/00-index|06-rollout]]

## Migration DB

Flyway tạo bảng khi service khởi động, bằng user migration đã có.

## Deploy service

Khi GitHub Actions hết phút, merge không tự deploy: deploy tay, xem [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]].

## Thứ tự bật

Rating chờ CP báo có dữ liệu mẫu, xem [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]]. Rating trước hay sau Search đều được: topic dạng compact nên Search lên sau vẫn đọc lại được điểm. Event lên trước Search thì yêu cầu top 2 được thử lại mỗi phút.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
