---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-27
updated: 2026-12-27
---
# PLAN-M2-30 - Design

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/00-index|PLAN-M2-30]]

Mô tả ở [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]] §1.

## Hiện trạng

## Cách làm

Bảng quyền lấy từ D06 §8, bổ sung theo contract PMS ([[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/05-spec-check|Đối chiếu spec]], L5):

- `pp-pms` được ghi thêm `pms.reservation.payment.outcome`.
- Tài khoản của PMS chỉ dùng topic `pms.*`, chỉ vào được từ Máy 5, giới hạn 5 MiB mỗi giây.

## Rủi ro và cách quay lại
