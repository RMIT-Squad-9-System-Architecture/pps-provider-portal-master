---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, pps]
domain: I04
status: In Progress
created: 2026-12-21
updated: 2027-01-02
---
# 🖥️ PLAN-M2-14 - I04 Frontend

> [!abstract] TL;DR
> Giữ bố cục màn hiện có. Bỏ ngày bắt đầu, ngày kết thúc và ô "Active"; thêm nút hủy gói.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/03-design/00-index|03-design]]

## Route và màn

`/discounts`: thẻ gói ở trên, bảng phòng ở dưới. Room detail hiện tên gói.

| Màn mock | Theo M1 |
|---|---|
| Ngày bắt đầu, ngày kết thúc | Bỏ. Gói có hiệu lực tới khi hủy ([[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package\|SM-06]]) |
| Ô tick "Active" | Bỏ. Trạng thái chỉ đổi khi hủy |
| 1 đến 90%, số nguyên | Số nguyên từ 1 đến 99 (PQ-1402, đổi 02/01/2027). Code đang chạy còn nhận tới 100 và hai số lẻ, sửa trong S6-07 |
| Không có nút hủy | Có, kèm hộp hỏi lại và số phòng bị ảnh hưởng |

## Component và state

Giữ `useAsyncData` cho gói, `usePagedList` cho phòng (D13).

## Trạng thái rỗng, lỗi, loading

Giữ như mock. Gói đã hủy mặc định ẩn, có nút hiện lại kèm số lượng; không chọn được cho phòng. Thẻ gói đã hủy có nút xóa thẻ, chỉ ẩn trên màn, không xóa dữ liệu.

## i18n

Nhãn mới có đủ en, vi, th.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|PLAN-M2-08 I04]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package|SM-06]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough#6. Gói giảm giá|D20 §6]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.4. Các luồng khác|D05 §5.4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide#3.1. discount_package|ERD 3.1]]
