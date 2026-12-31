---
id: PLAN-M2-44
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I05
status: Done
created: 2026-12-30
updated: 2026-12-31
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

Kiểm ngày 31/12/2026, 17:50 đến 18:10, trên web thật bằng tài khoản mẫu "Sample Resort Phuket". Agent bấm trên trình duyệt của Luong Chi Bach.

| # | Kết quả | Bằng chứng |
|---|---|---|
| 1 | 🟡 Đạt một phần | Tìm phòng, lấy giá, đặt và trả tiền sandbox chạy đúng (booking lúc 16:48 thành Confirmed). Chưa thử hủy vì web CP chưa mở nút hủy |
| 2 | 🟢 Đạt bằng test | Không gửi tin giả vào Kafka thật. `aResendGetsTheSameQuoteAlsoAfterItExpired` trong `QuoteRequestTests` xanh, 10/10 |
| 3 | 🟢 Đạt | Hai bản Booking chạy từ 11:35, log không có cảnh báo của job. Database ghi 0 dòng bị xóa ở `booking_quote` và `request_response` trên cả hai shard: chưa có dòng nào đủ 7 ngày. `RetentionServiceTests` xanh |
| 4 | 🟢 Đạt | Lưu trữ "Test Room 31-12" lúc 17:54: Booking gửi tin của phòng vào `pp.booking.inventory-changed` lúc 17:54:23, Catalogue chuyển phòng sang bảng lưu trữ ngay sau đó. Catalogue chỉ chuyển khi nhận `ARCHIVED`. Không đọc trực tiếp nội dung tin trong topic |
| 5 | 🟢 Đạt | [CI Booking](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/actions/runs/52880546564): 179 test, không lỗi, 6 test PayPal Sandbox bị bỏ qua |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/08-technical-debt|Sổ nợ I05]]
