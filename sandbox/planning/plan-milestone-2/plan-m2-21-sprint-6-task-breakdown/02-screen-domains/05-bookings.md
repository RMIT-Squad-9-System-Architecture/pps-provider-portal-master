---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, domain, pps]
aliases: [I05 Sprint 6, Sprint 6 Bookings]
domain: I05
status: In Progress
created: 2026-12-27
updated: 2026-12-29
---
# 📅 I05 Bookings - Sprint 6

> [!abstract] TL;DR
> Code đã lên `main`. Sprint 6 thêm giảm giá Premium, API trạng thái cho CP, PayPal thật.
> **19 h · PIC Luong Chi Bach · Deadline 05/01 23:59**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/04-discounts|I04]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/06-ratings|I06]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/00-index|PLAN-M2-15]]

## 1. Từ Sprint 5

| Trạng thái (27/12) | Task |
|---|---|
| ✅ Đã lên `main` | S5-41, S5-42, S5-43, S5-44, S5-45, S5-46 |

## 2. Việc Sprint 6

| ID | Việc | US | Mức | PIC | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S6-07 | Trừ giảm giá Premium trong báo giá (trả TD-I04-01, TD-I05-03). Plan: [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/00-index\|PLAN-M2-50]] | M2-07.6 [#203](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/203) | 🔴 | Luong Chi Bach | 04/01 23:59 | 4 h |
| S6-08 | API trạng thái booking cho CP (PP-API-09). Plan: [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/00-index\|PLAN-M2-51]] | M2-07.8 [#205](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/205) | 🔴 | Luong Chi Bach | 04/01 23:59 | 3 h |
| S6-10 | PayPal Sandbox thật: hoàn tiền, chuyển tiền ngày nhận phòng 🎁 (trả TD-I05-01, TD-I05-02) | M2-07.5 [#202](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/202) | 🟡 | Luong Chi Bach | 05/01 23:59 | 8 h |

| ID | Cần trước | Xong khi |
|---|---|---|
| S6-07 | S5-40, S5-44 lên `main` | Khách Premium được trừ, khách thường không; booking lưu snapshot gói |
| S6-08 | S5-44 lên `main`; partner key đã có | Đúng key trả trạng thái; sai key `401` |
| S6-10 | INF-TD-01; Booking #5, S6-07 và S6-08 lên `main` | Thấy giao dịch hoàn và chuyển tiền trong PayPal Sandbox |

## 3. Khối nợ I05-TD

🟡 · PIC Luong Chi Bach · hạn 02/01 23:59 · 4 h · nguồn: [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/08-technical-debt|Technical Debt]]

**Trả ở Sprint 6**

| Mã | Nợ | Cách trả, xong khi |
|---|---|---|
| TD-I05-05 | Gửi lại báo giá thì tạo báo giá mới | Trả lại câu cũ như contract §8.3 |
| TD-I05-06 | Chưa dọn `request_response`, báo giá cũ | Job dọn theo tuổi |
| TD-I05-09 | Số lần thử lại Kafka nằm trong bộ nhớ | **Để lại 30/12** vì phải đổi ERD (PQ-4202) |
| TD-I05-10 | Chưa gửi inventory `ARCHIVED` | **Làm cùng TD-I03-03** |

**Trả bằng task riêng:** TD-I05-01 payPal giả lập (S6-10) · TD-I05-02 chưa chuyển tiền cho provider (S6-10) · TD-I05-03 báo giá chưa trừ Premium (S6-07)

**Đã trả:** TD-I05-08 token giả ở local (Xong 26/12) · TD-I05-11 mã `FUNDS_RELEASED` (Xong 22/12) · TD-I05-13 relay outbox, dạng lỗi trả về (Xong 27/12)

**Giữ lại:** TD-I05-04 chưa dùng Redis định tuyến (Trả khi đo thấy chậm) · TD-I05-12 chưa có ô ghi chú lưu trữ (Trả khi team cần)

## 4. Phụ thuộc

- ⬅ **Cần I04:** S5-40 cho S6-07
- ⬅ **Cần hạ tầng:** INF-TD-01 cho S6-10
- ⬅ **Cần I03:** TD-I03-03 cho TD-I05-10
- ➡ **Cho I07:** nhận booking (S5-44) cho S6-14

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/05-bookings|I05 ở Sprint 5]] (chi tiết task S5)
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|DoD]]
