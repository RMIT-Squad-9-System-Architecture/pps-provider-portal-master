---
id: PLAN-M2-36
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-28
---
# 📝 S6-17 - Comment pps-booking-service#9

> [!abstract] TL;DR
> 2 comment, không có 🔴. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/11-pps-catalogue-service-pr-8|pps-catalogue-service-pr-8]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/13-pps-pms-integration-service-pr-6|pps-pms-integration-service-pr-6]]

| Mục | Nội dung |
|---|---|
| PR | [pps-booking-service#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/9), commit `5fd9645` |
| Domain | I05 Bookings |
| Trọng tâm | K2 lịch chỉ gọi `service`, K10 thứ tự merge |
| Điểm ổn | Phần xử lý của `InventoryCalendar` chuyển nguyên vẹn sang `EndedStayService`; giờ chạy và múi giờ giữ nguyên; test đi theo |
| Chưa kiểm | Không tự chạy test ở máy; dựa vào CI xanh (63/63 test). Chưa chạy trên server |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| RC-01 | Cả PR | K10 | 🟡 | PR này chứa cả code PayPal của Booking#7. Merge thẳng PR này là đưa PayPal lên server cùng lúc, có lỗi thì không quay lại riêng được | Không merge trước Booking#7. Giữ draft tới khi Booking#7 chạy ổn | Chưa đăng | Nháp |
| RC-02 | `BookingEvents.java:204` | K6 | ⚪ | Phần đầu chung của tin Kafka nằm trong `BookingEvents`, còn Rating và Event Notification có class `Envelope` riêng | Tách thành `messaging/Envelope` khi làm phương án thư viện chung | Chưa đăng | Nháp |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/04-module-architecture|Module architecture]]
