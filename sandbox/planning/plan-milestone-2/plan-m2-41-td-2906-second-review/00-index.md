---
id: PLAN-M2-41
tags: [moc, planning, milestone-2, sprint-6, technical-debt, pps]
aliases: [PLAN-M2-41, TD-2906 Người thứ hai đọc code thu tiền]
status: Draft
created: 2026-12-29
updated: 2026-12-29
---
# 🧾 PLAN-M2-41 - TD-2906 Người thứ hai đọc code thu tiền (Mục lục)

> [!abstract] Phạm vi
> Ba PR thu tiền của khách squad khác đã merge khi chưa có thành viên thứ hai đọc. Người nối phần này đọc lại và so với contract PMS phần 4.

**PIC:** Tran Nhat Minh (đọc), Luong Chi Bach (sửa nếu có lỗi) · **Hạn:** khi nối S6-14, S6-16, S5-54 · **Issue:** chưa tạo trên GitHub

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/04-technical-debt|Nợ còn lại của PLAN-M2-29]]

## 🧭 Design Source

Theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]], không đổi design.

## 📊 Trạng thái

⬜ Giữ chỗ, chưa làm. Không có code hay rollout. Nếu người đọc thấy lỗi thì mở PR sửa và thêm `02-pr-review/` ở đây.

| PR cần đọc | Nội dung |
|---|---|
| [Booking#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/10) | Giữ khoản thu và hoàn tiền cho khách squad khác |
| [PMS Integration#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/7) | Gọi PayPal để thu tiền |
| [deploy#31](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/31) | Cấu hình và topic Kafka |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/00-index|PLAN-M2-29 PayPal Sandbox]]
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/04-technical-debt|Nợ còn lại của PLAN-M2-29]]
