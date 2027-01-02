---
id: PLAN-M2-50
tags: [moc, planning, milestone-2, sprint-6, booking, pps]
aliases: [PLAN-M2-50, S6-07]
domain: I05
status: Draft
created: 2027-01-02
updated: 2027-01-02
---
# 🎫 PLAN-M2-50 - S6-07 Trừ giảm giá Premium (Mục lục)

> [!abstract] Phạm vi
> Booking trừ giảm giá khi khách Premium hỏi giá, và giữ lại thông tin gói đã áp dụng cùng booking. Sửa `pps-booking-service`, và một chỗ nhỏ trên web: màn Discounts chỉ nhận số nguyên từ 1 đến 99.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21]]

**PIC:** Luong Chi Bach · **Hạn:** 04/01 23:59 (Luong Chi Bach lùi ngày 02/01) · **Issue:** [#318](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/318) · **Ước tính trên board:** 4 h · **Reviewer:** Tran Dinh Hai hoặc Tran Nhat Minh · **User story:** M2-07.6 [#203](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/203)

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/01-design\|Design]] | Vấn đề, cách tính, việc phải làm, trường hợp biên, test |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/03-rollout/00-index\|Rollout]] | Các bước, cách kiểm và quay lại |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/04-pending-questions/00-index\|Pending Questions]] | PQ-5001, PQ-5002 đã chốt 02/01 |

Có PR thì thêm `02-pr-review/`.

## 🧭 Design Source

Theo contract với CP `pp-provided/02-booking-payment.md` mục PP-API-06, PP-API-07, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]] và [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-field-guide|Booking field guide]] (`booking_quote.applied_discount`). Không đổi contract, ERD và database.

## 📊 Trạng thái

⚪ Specs xong 02/01, chưa code. Hai câu hỏi đã chốt 02/01.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/08-technical-debt|Sổ nợ I05]]: TD-I05-03 · [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/08-technical-debt|Sổ nợ I04]]: TD-I04-01
- [[sandbox/planning/plan-milestone-2/plan-m2-26-t05-test-bookings/00-index|PLAN-M2-26 T05 Test Bookings]]: bước 6
- [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/00-index|PLAN-M2-51 S6-08]]: sửa cùng service
