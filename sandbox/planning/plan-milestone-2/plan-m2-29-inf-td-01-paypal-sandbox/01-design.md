---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: In Progress
created: 2026-12-27
updated: 2026-12-29
---
# PLAN-M2-29 - Design

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/00-index|PLAN-M2-29]]

Mô tả ở [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]] §1.

## Hiện trạng

Từ 29/12, Booking ở cả hai máy và PMS Integration đã nối PayPal Sandbox thật, dùng app `pp-escrow` trên tài khoản dùng chung với CP. Còn thử hoàn tiền trên server.

## Cách làm

| Ai trả tiền | Ai thu | Ai hoàn | Code |
|---|---|---|---|
| Khách của Customer Portal | CP | Booking | `EscrowService`, Booking#7 |
| Khách của squad khác, qua Shared PMS | Booking, bằng link PayPal trong báo giá | Booking | `OwnerPaymentService`, [Booking#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/10) |
| Provider mua gói PMS 200 USD một năm | PMS Integration | Không hoàn | `PayPalGateway`, [PMS Integration#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/7) |

Thiếu key thì không gọi PayPal và không báo thành công: khoản hoàn nằm chờ, báo giá cho squad khác bị từ chối, phí gói không trả được. Booking mẫu luôn giả lập, vì không ai trả tiền thật.

Phần nhận tin từ PMS thuộc S6-14, S6-16; luồng mua gói thuộc S5-54. Ba task này gọi vào code ở trên.

Phần chuyển tiền cho provider ngày nhận phòng không thuộc nợ này, làm ở S6-10.

## Rủi ro và cách quay lại

Key sai thì khoản hoàn treo mãi, nên phải thử key trước. Cách quay lại: [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/04-rollback|Rollback]].
