---
id: PLAN-M2-51
tags: [planning, milestone-2, sprint-6, booking, pps]
domain: I05
status: Draft
created: 2027-01-02
updated: 2027-01-02
---
# 🔎 PLAN-M2-51 - S6-08 - Kiểm trên main

> [!abstract] TL;DR
> 6 bước. Partner key lấy từ env pool và truyền qua file tạm, không hiện trong lệnh, log hay ảnh.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/03-rollout/01-deploy|Deploy]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/03-rollout/03-rollback|Rollback]]

| # | Làm | Phải thấy | Kết quả | Bằng chứng |
|---|---|---|---|---|
| 1 | Gọi không có key | `401` | 🟢 Đạt từ trước | Thử 02/01, Gateway trả `401` |
| 2 | Gọi với key sai | `401` | ⬜ | - |
| 3 | Gọi với key đúng, booking thật của CP, đúng khách | `200`, trạng thái khớp với web PP | ⬜ | - |
| 4 | Như bước 3 nhưng `customerId` khác | `403 NOT_BOOKING_OWNER` | ⬜ | - |
| 5 | Gọi với `bookingId` không có | `404 BOOKING_NOT_FOUND` | ⬜ | - |
| 6 | Hỏi CP: log có còn dòng `Could not reconcile booking` không | Không còn dòng mới | ⬜ | - |

- Bằng chứng chỉ ghi mã trả về và trạng thái. Không ghi tên, email hay số điện thoại của khách.
- Kết quả dùng luôn cho bước 8 của [[sandbox/planning/plan-milestone-2/plan-m2-26-t05-test-bookings/00-index|T05]].
