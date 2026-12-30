---
id: PLAN-M2-45
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I06
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🚢 I06-TD - Deploy

> [!abstract] TL;DR
> Event Notification có code mới, lên sau Search. Script chạy lại đi cùng PR `pps-deploy`. Công tắc gợi ý sự kiện vẫn tắt.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/03-rollout/00-index|Rollout]] · [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Rollout chung của cả đợt]]

## 1. Thay đổi database

Không có (PQ-4202).

## 2. Checklist

- [ ] Đã qua [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/05-working-rules|Quy tắc làm code của cả đợt]]: đúng tên nhánh, agent đã kiểm và review, build và test sạch trước khi push
- [ ] PR Event có CI xanh và được duyệt
- [ ] Merge Event, chờ deploy xong ở Máy 2
- [ ] Chạy lại deploy cho Rating với tag đang chạy `sha-0b871ed`, để Rating nhận tài khoản Kafka mới
- [ ] Script chạy lại yêu thích đã có trong `pps-deploy` trên `main`
- [ ] `PPS_EVENT_SUGGESTIONS_ENABLED` vẫn tắt
- [ ] Kiểm theo [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/03-rollout/02-verify-on-main|Kiểm trên main]]
