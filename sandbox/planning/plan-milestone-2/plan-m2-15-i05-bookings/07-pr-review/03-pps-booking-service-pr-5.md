---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, code-review, pps]
domain: I05
status: Draft
created: 2026-12-26
updated: 2026-12-26
---
# 📝 PLAN-M2-15 - I05 Comment pps-booking-service#5

> [!abstract] TL;DR
> 3 comment nên sửa, 3 góp ý. Cả 6 đã đăng lên PR.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-booking-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5), commit `3a61b68` |
| Task | S5-41 đến 46 |
| Đã đọc | Toàn bộ code chính, migration, cấu hình. Test chỉ đọc tên và các đoạn liên quan |
| Điểm ổn | Khóa phòng rồi mới kiểm chỗ, nên phòng cuối không bán trùng. CP gửi lại cùng `orderId` nhận đúng kết quả cũ. Hoàn tiền dùng khóa chống trùng và hỏi lại khi không rõ kết quả. Tin sai được cách ly, không lưu dữ liệu khách. PP-API-09 chưa có là đúng kế hoạch (M2-07.8, Sprint 6) |
| Chưa kiểm | Không tự chạy test; dựa vào CI xanh. Chưa chạy trên server |

## Comment

| Mã    | File:dòng                                            | Khía cạnh | Mức        | Vấn đề                                                                                                                                                                                                                                                            | Đề xuất sửa                                                                                                                    | Link PR                                                                                                           | Trạng thái                                  | Reply của Tran Dinh Hai | Approve |
| ----- | ---------------------------------------------------- | --------- | ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------- | ------------------------------------------- | ----------------------- | ------- |
| RC-01 | `OutboxRelay.java:57`, `OutboxRepository.java:41-50` | K7        | 🟡 Nên sửa | Relay lấy 100 tin cũ nhất của mọi topic rồi mới bỏ qua topic đang lỗi. Khi `rs.booking.outcome` lỗi và có từ 100 tin chờ, `pp.booking.inventory-changed` không được gửi nữa, Search hiện sai số phòng trống. Note I05 ghi một topic lỗi không kéo theo topic khác | Lấy tin riêng theo từng topic, hoặc bỏ topic đang lỗi ngay trong câu truy vấn. Thêm test với hơn 100 tin chờ của một topic lỗi | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5#discussion_r5060509584)  | Đã đăng 2026-12-26, tên trên PR là I05-RC01 |                         |         |
| RC-02 | `InventoryCalendar.java:45-52`                       | K7        | ⚪ Góp ý    | Job 00:05 chạy VN rồi TH trong một vòng lặp, không bắt lỗi từng shard. Shard VN lỗi thì đêm đó TH cũng bị bỏ. Đêm sau tự bù vì job nhìn lại 7 ngày                                                                                                                | Bắt lỗi riêng từng shard như `OutboxRelay` đang làm                                                                            | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5#discussion_r5060540626) | Đã đăng 2026-12-26, tên trên PR là I05-RC05 |                         |         |
| RC-03 | `BookingEvents.java:63`                              | K5        | ⚪ Góp ý    | `correlationId` của `InventoryChanged` là số ngẫu nhiên, Kafka catalog ghi event dùng ID nghiệp vụ ổn định                                                                                                                                                        | Làm giống RC-03 của Catalogue#4                                                                                                | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5#discussion_r5060540704) | Đã đăng 2026-12-26, tên trên PR là I05-RC06. Code đúng D06, chỉ nhờ làm rõ câu trong Kafka catalog |                         |         |
| RC-04 | Thư mục `service/`, `MessageQuarantine.java`         | K2        | ⚪ Góp ý    | Nhận xét về module architecture: 17 file trong `service`, chỉ 4 file là nghiệp vụ chính. `MessageQuarantine` tự viết SQL                                                                                                                                          | Tách `worker`, `helper`, `dto` ngang hàng với `service`; chuyển SQL sang `repository`                                          | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5#issuecomment-8093139405) | Đã đăng 2026-12-26, tên trên PR là I05-RC02 |                         |         |
| RC-05 | `ReplicaListener.java:54-101`                        | K2        | 🟡 Nên sửa | Listener gọi thẳng repository. D10 có `Replica Projection Service` ở giữa                                                                                                                                                                                         | Thêm `ReplicaProjectionService`, listener chỉ nhận tin và gọi Service                                                          | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5#discussion_r5060520742)  | Đã đăng 2026-12-26, tên trên PR là I05-RC03 |                         |         |
| RC-06 | `EscrowService.java:49-58`                           | K2        | 🟡 Nên sửa | `EscrowService` tự gắn `@Scheduled`. D10 có `Booking Scheduler` gọi Escrow Service                                                                                                                                                                                | Thêm `BookingScheduler`, chuyển hai lịch chạy sang đó                                                                          | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5#discussion_r5060520806)  | Đã đăng 2026-12-26, tên trên PR là I05-RC04 |                         |         |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/08-technical-debt|Nợ kỹ thuật I05]]
