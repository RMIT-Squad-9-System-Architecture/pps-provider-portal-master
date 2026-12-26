---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-21
---
# 🖥️ PLAN-M2-15 - I05 Frontend

> [!abstract] TL;DR
> UI đã có đủ và `bookingService.ts` đã viết sẵn nhánh gọi API thật.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/00-index|03-design]]

## Route và màn

| Route | Màn |
|---|---|
| `/bookings?list=&branch=<branchId>` | Danh sách, right bar lọc, hộp thoại chi tiết |

## Component và state

Giữ nguyên `ui → hook → service → http`. Việc phải làm khi nối API:

- [ ] Bỏ nhánh mock trong `bookingService.ts`, giữ chữ ký hàm (DoD F1)
- [x] Nhãn cho `REFUND_PENDING` (PQ-1503)

## Trạng thái rỗng, lỗi, loading

Đã có. `409` thì UI tự đọc lại booking. Đã thử với API thật ở local: danh sách, duyệt, từ chối.

## i18n

Thêm nhãn `REFUND_PENDING` cho `en`, `vi`, `th`. Mã booking là UUID nên dài hơn mã mock (`BK-VN-1001`).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10 Screen Acceptance]]
