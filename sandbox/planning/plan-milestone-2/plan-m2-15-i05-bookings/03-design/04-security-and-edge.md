---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🔒 PLAN-M2-15 - I05 Bảo mật và edge

> [!abstract] TL;DR
> Booking phải thuộc provider trong token. Dữ liệu cá nhân của khách nằm ở bảng riêng và không ghi ra log.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/00-index|03-design]]

## Auth và phân quyền

- `providerId` lấy từ access token; booking của provider khác thì `403`.
- Sprint 5 tài khoản provider tự duyệt (PQ-905).
- Tin Kafka chỉ nhận khi `source` là `CP`. Giá luôn lấy từ báo giá PP đã lưu, không lấy giá CP gửi.
- Token do `pps-security-lib` (S5-09) kiểm. Laptop cũng cần token thật và hai khóa `JWE_ENC_KEYS`, `JWT_VERIFY_PUBLIC_KEYS`; token giả đã xóa ngày 2026-12-26.

## Rate limit và ACL

Rate limit ở Gateway (RL-6). ACL Kafka: nợ TD-06 của PLAN-M2-07, nên hiện chưa ngăn được một user Kafka khác đọc topic có dữ liệu khách.

## Timeout, retry, fail-closed

| Hỏng | Hành vi |
|---|---|
| Kafka | Duyệt, hủy vẫn ghi được; tin chờ trong outbox |
| Database khi CP đặt | Trả `BOOKING_UNAVAILABLE`, CP gửi lại được |
| Một shard khi xem danh sách | Trả nước còn lại, tên nước lỗi ở `unavailableCountries` (PQ-60). Cả hai nước lỗi thì `503` |
| Một shard khi CP hỏi quyền đánh giá | Trả lỗi, không trả kết quả thiếu |
| Một topic Kafka | Chỉ tin của topic đó phải chờ, topic khác vẫn gửi |
| Tin của CP sai | Vào bảng `message_quarantine`, không giữ dữ liệu khách; đọc được `correlationId` thì trả thêm `INVALID_REQUEST` |
| Một bản service dừng | Bản kia nhận việc trong khoảng 10 giây |

## 🔗 Liên kết kiến thức
- [[technical-documents/sdd/01-edge-security-resilience|SDD 01 Edge, Security]]
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD Sprint 5]]
