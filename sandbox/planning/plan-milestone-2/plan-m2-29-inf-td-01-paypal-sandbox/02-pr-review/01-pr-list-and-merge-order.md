---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, code-review, pps]
status: Done
created: 2026-12-27
updated: 2026-12-29
---
# 🔀 INF-TD-01 - Danh sách PR và thứ tự merge

> [!abstract] TL;DR
> Merge deploy#30, deploy#31 → đưa 2 key PayPal lên `ENV_M1`, `ENV_M2` và tạo topic mới → merge **Booking#8** → Booking#7 → Booking#9 → Booking#10. PMS Integration#6 rồi #7 lúc nào cũng được, sau khi có key. Lệnh ở [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/01-config-and-secrets|Cấu hình và secret]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/00-index|PR Review]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/02-summary|Tóm tắt review]]

| Thứ tự | PR | Nội dung | Quy mô | Commit | Local | Merge xong thì |
|---|---|---|---|---|---|---|
| 1 | [pps-deploy#30](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/30) | Truyền 2 biến PayPal vào Booking ở Máy 1, 2 | 4 file, +12 | `9d0120a` | ✅ Khớp | Không deploy gì |
| 2 | Không phải PR | Đưa 2 key lên GitHub secret | - | - | - | Chưa tác dụng tới lần deploy sau |
| 3 | [pps-booking-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/8) | Refactor thư mục của S6-17. Booking#7 đứng trên PR này | Chỉ chuyển class | `f4a2c3b` | ✅ Khớp | Tự deploy Booking: Máy 1 rồi Máy 2 |
| 4 | [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) | Hoàn tiền qua PayPal Sandbox thật | 13 file, +447 -59 so với Booking#8 | `d0fb779` | ✅ Khớp | Tự deploy Booking: Máy 1 rồi Máy 2 |
| 5 | [pps-deploy#31](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/31) | Key cho PMS Integration, topic `pp.booking.payment-outcome`, địa chỉ web của Squad 10 | 5 file, +13 so với deploy#30 | `c4c7a05` | ✅ Khớp | Không deploy gì. **Merge ngay sau deploy#30** |
| 6 | Không phải PR | Chạy `create-topics.sh` trên Máy 4 | - | - | - | Có topic mới |
| 7 | [pps-booking-service#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/9) | Module architecture của S6-17 | Xem PLAN-M2-36 | `5fd9645` | ✅ Khớp | Tự deploy Booking |
| 8 | [pps-booking-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/10) | Thu và hoàn tiền của khách squad khác; sửa RC-06 | Đứng trên Booking#9 | `ae7fb77` | ✅ Khớp | Tự deploy Booking, chạy migration V4, V6, V7 |
| 9 | [pps-pms-integration-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/7) | Gọi PayPal để thu phí gói PMS | Đứng trên PMS Integration#6 | `20bf414` | ✅ Khớp | Tự deploy PMS Integration ở Máy 2 |

**Tất cả đã merge** ngày 28/12. deploy#31, Booking#10, PMS Integration#7 merge khi chưa ai review: TD-2906.

Kiểm 2026-12-28: deploy#30, Booking#8, Booking#7, Booking#9 không conflict, CI xanh. CI của deploy#31, Booking#10, PMS Integration#7: xanh hết (28/12). Booking#7 đã rebase lên Booking#8. [Booking#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/9) của S6-17 chứa cả code của Booking#7, nên **không merge Booking#9 trước**.

**RC-05 đã sửa ở `d0fb779`.** Lỡ merge khi server chưa có key thì khoản hoàn nằm chờ, có key và deploy lại thì tự hoàn. Vẫn nên đưa key lên trước, để khách không phải chờ.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/00-index|Rollout]]
