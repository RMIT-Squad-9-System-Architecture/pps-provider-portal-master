---
id: PLAN-M2-47
tags: [moc, planning, milestone-2, sprint-6, payment, pps]
aliases: [PLAN-M2-47, S6-10]
domain: I05
status: Draft
created: 2026-12-31
updated: 2027-01-02
---

# 💸 PLAN-M2-47 - S6-10 PayPal: chuyển tiền cho provider (Mục lục)

> [!abstract] Phạm vi
> Đến ngày nhận phòng, Booking tự chuyển tiền đang giữ cho provider qua PayPal Sandbox. Xác nhận thêm phần hoàn tiền đã có. Đây là điểm cộng 🎁 (PP-MONEY-U01).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21]]

**PIC:** Luong Chi Bach · **Hạn:** 05/01 23:59 (lùi ngày 02/01 vì làm sau S6-07, S6-08) · **Ước tính trên board:** 8 h · **Reviewer:** Tran Dinh Hai hoặc Tran Nhat Minh · **Issue:** [#318](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/318) (chung với S6-07, S6-08), user story M2-07.5 [#202](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/202)

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/01-design\|Design]] | Tiền đi đâu, việc còn thiếu, các trường hợp lỗi, điều kiện xong |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/04-pending-questions/00-index\|Pending Questions (Mục lục)]] | PQ-4701 đến PQ-4703 đã chốt |

Có PR thì thêm `02-pr-review/`, lúc deploy thì thêm `03-rollout/`, theo mẫu PLAN-M2-29.

## 🧭 Design Source

Theo [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines]] SM-09, SM-10, SM-11, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]] và [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-field-guide|Booking field guide]] §3.2, §3.9, §3.10. Không đổi contract và ERD.

## 📊 Trạng thái

⚪ Specs xong, PQ-4701 đến PQ-4703 đã chốt 02/01. Chưa code. Việc đầu tiên: kiểm quyền Payouts của ứng dụng PayPal Sandbox.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/00-index|PLAN-M2-29 PayPal Sandbox]]
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/08-technical-debt|Sổ nợ I05]]: TD-I05-01, TD-I05-02
- [[sandbox/planning/plan-milestone-2/plan-m2-26-t05-test-bookings/00-index|PLAN-M2-26 T05 Test Bookings]]: bước 5 và 7
