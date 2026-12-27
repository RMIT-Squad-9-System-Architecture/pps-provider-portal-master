---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-27
updated: 2026-12-27
---
# 🔀 INF-TD-01 - Danh sách PR và thứ tự merge

> [!abstract] TL;DR
> Merge deploy#30 → đưa 2 key PayPal lên `ENV_M1`, `ENV_M2` → merge Booking#7. Lệnh ở [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/01-config-and-secrets|Cấu hình và secret]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/00-index|PR Review]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/02-summary|Tóm tắt review]]

| Thứ tự | PR | Nội dung | Quy mô | Commit | Local | Merge xong thì |
|---|---|---|---|---|---|---|
| 1 | [pps-deploy#30](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/30) | Truyền 2 biến PayPal vào Booking ở Máy 1, 2 | 4 file, +12 | `6c799da` | ✅ Khớp | Không deploy gì |
| 2 | Không phải PR | Đưa 2 key lên GitHub secret | - | - | - | Chưa tác dụng tới lần deploy sau |
| 3 | [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) | Hoàn tiền qua PayPal Sandbox thật | 7 file, +259 -10 | `647d4db` | ✅ Khớp | Tự deploy Booking: Máy 1 rồi Máy 2 |

Kiểm tối 2026-12-27: cả hai PR nhánh `feature/hai/m2-07-5-paypal-sandbox`, không conflict, đã có đủ commit của `main`, CI xanh.

**Booking#7 chỉ merge sau khi sửa RC-05.** Lỡ merge khi server chưa có key thì đơn escrow bị hủy vẫn báo "đã hoàn tiền" dù khách không nhận được gì; đưa key lên sau cũng không trả lại các khoản đó.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/00-index|Rollout]]
