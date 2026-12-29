---
id: PLAN-M2-29
tags: [moc, planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
aliases: [PLAN-M2-29, INF-TD-01 PayPal Sandbox]
status: In Progress
created: 2026-12-27
updated: 2026-12-29
---
# 🧾 PLAN-M2-29 - INF-TD-01 PayPal Sandbox (Mục lục)

> [!abstract] Phạm vi
> Booking hoàn tiền, thu tiền của khách squad khác, và PMS Integration thu phí gói qua PayPal Sandbox thật thay cho giả lập. Mô tả nợ: [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]].

**PIC:** Luong Chi Bach (nhận từ Tran Dinh Hai 28/12) · **Hạn:** 29/12 23:59 (còn thử trên server) · **Reviewer:** Tran Dinh Hai hoặc Tran Nhat Minh · **Issue:** [#321](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/321)

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/01-design\|Design]] | Hiện trạng, cách làm, rủi ro |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/00-index\|📁 PR Review]] | Review deploy#30, Booking#7; 3 PR mới chưa review |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/00-index\|📁 Rollout]] | Secret cần có, deploy, kiểm, quay lại |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/04-technical-debt\|Nợ còn lại]] | Nợ đã trả, 5 nợ TD-29NN |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/05-pending-questions/00-index\|📁 Pending Questions]] | 1 câu mở, 4 câu đã chốt |

## 📊 Trạng thái

🟡 **Code xong hết phần của INF-TD-01** (28/12), kể cả các chỗ lệch spec L1 → L5. Test với PayPal Sandbox thật: Booking 6/6, PMS Integration 2/2. 3 PR mới: [Booking#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/10), [PMS Integration#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/7), [deploy#31](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/31); CI: xanh hết (28/12).

**Đã merge hết** (28/12 và 29/12). Booking ở cả hai máy và PMS Integration đã nối PayPal Sandbox thật (xem log 29/12).

**Còn lại, hạn 29/12 23:59:** thử hoàn tiền trên server theo [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/05-guide-test-after-deploy|guide]].
