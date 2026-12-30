---
id: PLAN-M2-44
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I05
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🔎 I05-TD - Kiểm trên main

> [!abstract] TL;DR
> Bước 1 đến 3 làm ngay sau khi Booking lên; bước 4 chờ Catalogue lên; bước 5 lấy từ CI.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/03-rollout/00-index|Rollout]]

| # | Nợ | Làm | Phải thấy |
|---|---|---|---|
| 1 | Luồng cũ | Nhờ CP tìm phòng, lấy giá, đặt, rồi hủy một booking thử | Chạy như trước |
| 2 | TD-I05-05 | Gửi hai yêu cầu báo giá cùng `correlationId` | Hai câu trả lời có cùng `quoteId` |
| 3 | TD-I05-06 | Xem log job dọn 5 phút sau khi service khởi động; đếm booking trước và sau | Job không báo lỗi, số booking không đổi |
| 4 | TD-I05-10 | Lưu trữ một phòng thử | Topic `pp.booking.inventory-changed` có tin `ARCHIVED` của phòng đó |
| 5 | TD-I05-10 | Lấy kết quả test trong CI cho điểm 3 và 4 ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-review-way-d\|QA-05]]) | Các test ở Design mục 5 đều xanh |

## Bằng chứng

Chưa chạy. Ghi ảnh, log và giờ kiểm ở đây, rồi đổi trạng thái trong sổ nợ I05 cùng ngày.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/08-technical-debt|Sổ nợ I05]]
