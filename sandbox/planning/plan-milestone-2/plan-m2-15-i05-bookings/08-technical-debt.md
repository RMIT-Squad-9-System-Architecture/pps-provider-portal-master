---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-26
---
# 🧾 PLAN-M2-15 - I05 Technical Debt

> [!abstract] TL;DR
> Những chỗ cố ý làm gọn để kịp hạn. Mã TD-I05-NN.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/00-index|PLAN-M2-15]]

## Việc trễ sang Sprint 6

- PayPal thật và chuyển tiền cho provider (M2-07.5, chờ TD-07).
- Giảm giá Premium (M2-07.6) và các dòng "Sprint 6" ở bảng dưới.

## Chỗ làm tắt và rủi ro

| ID        | Nợ                                                                                          | Rủi ro                                                                                  | Trả khi                                    |
| --------- | ------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | ------------------------------------------ |
| TD-I05-01 | Hoàn tiền chạy qua PayPal giả lập                                                           | CP nhận `SUCCEEDED` nhưng không có tiền thật chuyển                                     | TD-07, M2-07.5                             |
| TD-I05-02 | Chưa chuyển tiền cho provider vào ngày nhận phòng (SM-09 T2)                                | Tiền giữ mãi                                                                            | M2-07.5                                    |
| TD-I05-03 | Báo giá chưa trừ giảm giá Premium                                                           | Khách Premium trả đủ giá                                                                | M2-07.6, Sprint 6                          |
| TD-I05-04 | Chưa dùng Redis định tuyến                                                                  | Thêm một lượt đọc `booking_global` mỗi yêu cầu                                          | Khi đo thấy chậm                           |
| TD-I05-05 | Báo giá gửi lại sẽ tạo báo giá mới, không trả lại câu cũ như contract §8.3                  | Thừa dòng báo giá, không giữ phòng nên vô hại                                           | Sprint 6                                   |
| TD-I05-06 | Chưa dọn `request_response`, báo giá cũ. Outbox đã tự xóa tin gửi quá 7 ngày                | Bảng lớn dần                                                                            | Sprint 6                                   |
| TD-I05-08 | Token giả ở local                                                                           | Không còn                                                                               | ✅ Xong 2026-12-26: dùng `pps-security-lib` |
| TD-I05-09 | Đếm số lần thử lại của Kafka nằm trong bộ nhớ, D06 §5.3 yêu cầu lưu bền                     | Service khởi động lại thì đếm lại từ đầu, tin lỗi được thử thêm vài lần rồi mới cách ly | Sprint 6                                   |
| TD-I05-10 | Chưa gửi `InventoryChanged` với `status=ARCHIVED` khi phòng ngừng hoạt động (Kafka catalog) | Search vẫn ẩn phòng nhờ event của Catalogue, chỉ thừa số liệu đêm                       | Cùng TD-I03-03, Sprint 6                   |
| TD-I05-11 | Đã trả (S5-45): có mã `FUNDS_RELEASED`                                                      | Không còn                                                                               | Xong 2026-12-22                            |
| TD-I05-12 | `workflow_archive.note` có cột nhưng API và UI chưa có ô ghi chú                            | Lễ tân chưa ghi được lý do lưu trữ                                                      | Khi team cần                               |
| TD-I05-13 | Relay outbox và dạng lỗi trả về giống TD-I03-13, TD-I03-14                                  | Như trên                                                                                | Luong Chi Bach đã phản hồi 2026-12-26: sửa ngay, [xem reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304#issuecomment-8095365474) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]]
