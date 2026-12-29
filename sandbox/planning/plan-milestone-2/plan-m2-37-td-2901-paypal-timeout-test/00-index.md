---
id: PLAN-M2-37
tags: [moc, planning, milestone-2, sprint-6, technical-debt, pps]
aliases: [PLAN-M2-37, TD-2901 Test PayPal trả lời quá 5 giây]
status: Draft
created: 2026-12-29
updated: 2026-12-29
---
# 🧾 PLAN-M2-37 - TD-2901 Test PayPal trả lời quá 5 giây (Mục lục)

> [!abstract] Phạm vi
> Thêm test cho RC-04: PayPal trả lời quá 5 giây thì Booking coi là **chưa biết kết quả**, không báo hoàn thất bại. Chỉ thêm test, không đổi code chạy.

**PIC:** Tran Nhat Minh, nhận từ Luong Chi Bach ngày 29/12 · **Hạn:** 05/01 23:59, 1 h · **Reviewer:** Luong Chi Bach · **Issue:** [#339](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/339)

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/04-technical-debt|Nợ còn lại của PLAN-M2-29]]

## 🧭 Design Source

Theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]], không đổi design.

## 📊 Trạng thái

⬜ Chưa làm. Ngày 29/12 Luong Chi Bach hủy rollout và chuyển nợ này cho Tran Nhat Minh.

Code nháp còn trên nhánh `feature/bach/m2-37-paypal-timeout-test`, PR [Booking#12](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/12) đã đóng và **chưa merge**. Bản nháp chỉ thêm test, không đổi code chạy. Khi làm thì thêm `01-design`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/00-index|PLAN-M2-29 PayPal Sandbox]]
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/04-technical-debt|Nợ còn lại của PLAN-M2-29]]
