---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-27
updated: 2026-12-29
---
# PLAN-M2-29 - INF-TD-01 - Deploy

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/00-index|Rollout]]

## Deploy

### INF-TD-01 PayPal

- [x] Merge [pps-deploy#30](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/30). Merge PR này không deploy gì.
- [x] Merge [pps-deploy#31](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/31). Cũng không deploy gì.
- [x] Làm đủ 5 bước và tạo topic ở [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/01-config-and-secrets|Cấu hình và secret]].
- [x] Merge [pps-booking-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/8), chờ deploy xong. Tag để quay lại: `sha-5c5e1ec` (PayPal giả).
- [x] Merge [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7). Booking tự deploy ở Máy 1, chạy ổn rồi mới tới Máy 2.
- [x] Merge [pps-booking-service#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/9) (S6-17), rồi [pps-booking-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/10), mỗi lần chờ deploy xong.
- [x] Merge [pps-pms-integration-service#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/6), rồi [pps-pms-integration-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/7).
- [x] Deploy xong 02:28 ngày 29/12: Booking `sha-a8f4039` ở cả hai máy, PMS Integration `sha-7718741` ở Máy 2. Log của cả ba chỗ ghi `https://api-m.sandbox.paypal.com`.
- [ ] Kiểm theo [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/03-verify-on-main|Kiểm trên main]].

## Thứ tự bật
