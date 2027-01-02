---
id: PLAN-M2-50
tags: [planning, milestone-2, sprint-6, booking, pps]
domain: I05
status: Draft
created: 2027-01-02
updated: 2027-01-02
---
# 🔎 PLAN-M2-50 - S6-07 - Kiểm trên main

> [!abstract] TL;DR
> 6 bước. Cần một tài khoản CP đang có Premium. Claude nhắc Luong Chi Bach mở trình duyệt trước.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/03-rollout/01-deploy|Deploy]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/03-rollout/03-rollback|Rollback]]

> [!warning] Cần chuẩn bị
> Một tài khoản khách trên web CP đang có Premium, và một tài khoản khách thường. Nếu phải mua Premium hay trả tiền booking trong PayPal Sandbox thì Luong Chi Bach tự bấm.

| # | Làm | Phải thấy | Kết quả | Bằng chứng |
|---|---|---|---|---|
| 1 | Khách thường chọn phòng có gói giảm, tới trang thanh toán | Giá đủ, không có dòng giảm giá | ⬜ | - |
| 2 | Khách Premium chọn đúng phòng và ngày đó | Có dòng giảm giá, tổng tiền đúng phần trăm của gói | ⬜ | - |
| 3 | Khách Premium đặt phòng đó | Booking tạo được, web PP hiện số tiền đã giảm | ⬜ | - |
| 4 | Xem `booking_quote.applied_discount` của booking đó, chỉ đọc | Đủ mã gói, tên, phần trăm, số tiền giảm | ⬜ | - |
| 5 | Từ chối booking đó | Số tiền hoàn bằng số tiền đã giảm | ⬜ | - |
| 6 | Ở màn Discounts, tạo gói `12.5`, rồi đổi thành `100` | Cả hai lần bị chặn, không có gói mới | ⬜ | - |

Kết quả bước 1 và 2 dùng luôn cho bước 6 của [[sandbox/planning/plan-milestone-2/plan-m2-26-t05-test-bookings/00-index|T05]].
