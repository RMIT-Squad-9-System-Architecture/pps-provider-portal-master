---
id: PLAN-M2-51
tags: [moc, planning, milestone-2, sprint-6, booking, pps]
aliases: [PLAN-M2-51, S6-08]
domain: I05
status: Draft
created: 2027-01-02
updated: 2027-01-02
---
# 🔁 PLAN-M2-51 - S6-08 API trạng thái booking cho CP (Mục lục)

> [!abstract] Phạm vi
> CP lỡ tin báo thì gọi một API của PP để hỏi lại booking (PP-API-09). Chỉ sửa `pps-booking-service`; Gateway đã có sẵn đường vào.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21]]

**PIC:** Luong Chi Bach · **Hạn:** 04/01 23:59 (Luong Chi Bach lùi ngày 02/01) · **Issue:** [#318](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/318) · **Ước tính trên board:** 3 h · **Reviewer:** Tran Dinh Hai hoặc Tran Nhat Minh · **User story:** M2-07.8 [#205](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/205)

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/01-design\|Design]] | Vấn đề, hiện trạng, việc phải làm, trường hợp biên, test |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/03-rollout/00-index\|Rollout]] | Các bước, cách kiểm và quay lại |

Có PR thì thêm `02-pr-review/`.

## 🧭 Design Source

Theo contract với CP `pp-provided/02-booking-payment.md` mục PP-API-09, `00-conventions.md` §3 và §6, [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]] §2 đến §4, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]] §6 (Partner Booking Controller). Không đổi contract, ERD và database.

## 📊 Trạng thái

⚪ Specs xong 02/01, chưa code. Không có câu hỏi chờ chốt.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-26-t05-test-bookings/00-index|PLAN-M2-26 T05 Test Bookings]]: bước 8
- [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/00-index|PLAN-M2-50 S6-07]]: sửa cùng service
