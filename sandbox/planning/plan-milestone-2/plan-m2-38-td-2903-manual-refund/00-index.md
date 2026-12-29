---
id: PLAN-M2-38
tags: [moc, planning, milestone-2, sprint-6, technical-debt, pps]
aliases: [PLAN-M2-38, TD-2903 Ghi nhận trả tay cho khách squad khác]
status: Draft
created: 2026-12-29
updated: 2026-12-29
---
# 🧾 PLAN-M2-38 - TD-2903 Ghi nhận trả tay cho khách squad khác (Mục lục)

> [!abstract] Phạm vi
> PayPal không hoàn được tiền cho khách của squad khác thì nhóm trả tay. Plan này thêm một **API nội bộ** để ghi nhận đã trả tay và báo cho squad của khách.

**PIC:** Tran Nhat Minh, nhận từ Luong Chi Bach ngày 29/12 · **Hạn:** 05/01 23:59, 3 h · **Reviewer:** Luong Chi Bach · **Issue:** [#340](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/340)

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/04-technical-debt|Nợ còn lại của PLAN-M2-29]]

## 🧭 Design Source

Theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]], và contract PMS phần 4 mục 6 (Manual completion of a failed refund) ở [pms-master](https://github.com/RMIT-Squad-9-System-Architecture/pms-master). Không đổi design: chỉ thêm một đường gọi nội bộ.

## 📊 Trạng thái

⬜ Chưa làm. Ngày 29/12 Luong Chi Bach hủy rollout và chuyển nợ này cho Tran Nhat Minh.

Code nháp còn trên nhánh `feature/bach/m2-38-manual-refund`, PR [Booking#13](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/13) đã đóng và **chưa merge**. Trước khi dùng lại bản nháp, Minh cần sửa hai điểm: thêm test cho hai người ghi cùng lúc, và đưa `/internal` ra khỏi `partner-paths` (nhóm đường của Customer Portal). Khi làm thì thêm `01-design` và `03-rollout/`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/00-index|PLAN-M2-29 PayPal Sandbox]]
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/04-technical-debt|Nợ còn lại của PLAN-M2-29]]
