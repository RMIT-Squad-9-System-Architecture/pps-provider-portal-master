---
id: PLAN-M2-36
tags: [git, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-29
---
# 🔀 S6-17 - Danh sách PR và thứ tự merge

> [!abstract] TL;DR
> **Cả 11 PR đã merge** ngày 28/12 và 29/12. Phần dưới giữ lại để tra. Phương án đề xuất là M-B: 8 lần deploy thay vì 12. Lý do ở [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/14-common-findings|note 14]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/00-index|PR Review]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/02-summary|Tóm tắt review]]

## 1. Danh sách

| # | PR | Đợt | Domain | Commit | Test trên CI | Đứng trên |
|---|---|---|---|---|---|---|
| 1 | [pps-event-notification-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/7) | 1 | I06 Event | `01f2c3e` | 16/16 | `main` |
| 2 | [pps-rating-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/8) | 1 | I06 Ratings | `179b575` | 24/24 | `main` |
| 3 | [pps-search-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/7) | 1 | I03 Search | `2851b20` | 27/27 | `main` |
| 4 | [pps-catalogue-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/7) | 1 | I03 Properties, I04 Discounts | `f417202` | 51/51 | `main` |
| 5 | [pps-booking-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/8) | 1 | I05 Bookings | `f4a2c3b` | 45/45 | `main` |
| 6 | [pps-event-notification-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/8) | 2 | I06 Event | `652beef` | 20/20 | Event Notification#7 |
| 7 | [pps-rating-service#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/9) | 2 | I06 Ratings | `3cd5ad7` | 31/31 | Rating#8 |
| 8 | [pps-search-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/8) | 2 | I03 Search | `efef018` | 31/31 | Search#7 |
| 9 | [pps-catalogue-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/8) | 2 | I03 Properties, I04 Discounts | `8bd71fd` | 58/58 | Catalogue#7 |
| 10 | [pps-booking-service#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/9) | 2 | I05 Bookings | `5fd9645` | 63/63 | Booking#8 và Booking#7 |
| 11 | [pps-pms-integration-service#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/6) | 2 | PMS | `0639389` | 5/5 | `main` |

Kiểm 28/12: cả 11 PR đang mở, không conflict, CI xanh. 6 PR đợt 2 là draft, nhánh `feature/bach/m2-36-module-architecture`.

## 2. Thứ tự merge đề xuất (M-B)

| Bước | Merge | Kèm theo | Deploy ở |
|---|---|---|---|
| 1 | Event Notification#8 | Event Notification#7 tự thành đã merge | Máy 2 |
| 2 | Rating#9 | Rating#8 | Máy 1 |
| 3 | Search#8 | Search#7 | Máy 1 rồi Máy 2 |
| 4 | Catalogue#8 | Catalogue#7 | Máy 1 |
| 5 | Booking#8 | Không có | Máy 1 rồi Máy 2 |
| 6 | Booking#7 (PayPal) | Trước đó: deploy#30 và 2 key, theo [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/01-config-and-secrets\|PLAN-M2-29]] | Máy 1 rồi Máy 2 |
| 7 | Booking#9 | Không có | Máy 1 rồi Máy 2 |
| Bất kỳ | PMS Integration#6 | Không có | Máy 2 |

**Điều kiện trước mỗi bước:** PR đã được approve, chuyển khỏi draft, và service ở bước trước đã qua [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/02-verify-on-main|Kiểm trên main]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/01-merge-and-deploy|Merge và deploy]]
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/01-pr-list-and-merge-order|Thứ tự merge của PayPal]]
