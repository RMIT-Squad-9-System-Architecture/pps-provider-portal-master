---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: In Progress
created: 2026-12-27
updated: 2026-12-27
---
# PLAN-M2-29 - Design

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/00-index|PLAN-M2-29]]

Mô tả ở [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]] §1.

## Hiện trạng

Trên server, Booking vẫn hoàn tiền giả lập. App `pp-escrow` đã có trên tài khoản PayPal Sandbox dùng chung với CP; code đã xong, chờ merge.

## Cách làm

CP thu tiền; khi booking bị hủy, Booking của PP gọi PayPal hoàn tiền. Thiếu key thì Booking tự quay về giả lập; review đề nghị bỏ cách này ([[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/04-pps-booking-service-pr-7|RC-05]]). Booking mẫu luôn giả lập, vì không ai trả tiền thật.

Phần chuyển tiền cho provider ngày nhận phòng không thuộc nợ này, làm ở S6-10.

## Rủi ro và cách quay lại

Key sai thì khoản hoàn treo mãi, nên phải thử key trước. Cách quay lại: [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/04-rollback|Rollback]].
