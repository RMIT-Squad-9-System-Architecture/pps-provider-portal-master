---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# 🔎 PLAN-M2-16 - I06 Kiểm trên main

> [!abstract] TL;DR
> Chưa chạy.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/00-index|06-rollout]]

## Smoke test

- [ ] Workflow **deploy** xanh, container `rating` healthy
- [ ] Gọi `/api/v1/ratings/me` không có token trả `401`
- [ ] `owner.vn` thấy điểm và 24 bình luận mẫu; `owner.th` thấy 8
- [ ] Gửi tin trả lời mẫu thay CP: bấm reload thì giờ lấy đổi
- [ ] CP không chạy: reload vẫn hiện số cũ, không quá 12 giây

## Log và Datadog

Lọc `service:rating`, `service:event-notification`. Log không được có nội dung bình luận hay tên khách.

## Bằng chứng

Chưa có. Ghi link lượt deploy, ảnh màn và tin Kafka vào issue của task.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/02-datadog-logs|Onboarding 02 Datadog]]
