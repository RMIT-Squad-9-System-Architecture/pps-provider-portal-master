---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-21
---
# 🔒 PLAN-M2-15 - I05 Bảo mật và edge

> [!abstract] TL;DR
> Booking phải thuộc provider trong token. Dữ liệu cá nhân của khách nằm ở bảng riêng và không ghi ra log.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/00-index|03-design]]

## Auth và phân quyền

- `providerId` lấy từ access token; booking của provider khác thì `403`.
- Sprint 5 tài khoản provider tự duyệt (PQ-905).
- Tin Kafka chỉ nhận khi `source` là `CP`. Giá luôn lấy từ báo giá PP đã lưu, không lấy giá CP gửi.
- Trước khi có S5-09, laptop dùng `PPS_DEV_TOKEN_ENABLED=true` và header `Authorization: Bearer dev-<providerId>`. Cờ này mặc định tắt và không bao giờ bật được với profile `prod`. Xóa khi S5-09 merge.

## Rate limit và ACL

Rate limit ở Gateway (RL-6). ACL Kafka: nợ TD-06 của PLAN-M2-07, nên hiện chưa ngăn được một user Kafka khác đọc topic có dữ liệu khách.

## Timeout, retry, fail-closed

| Hỏng | Hành vi |
|---|---|
| Kafka | Duyệt, hủy vẫn ghi được; tin chờ trong outbox |
| Database khi CP đặt | Trả `BOOKING_UNAVAILABLE`, CP gửi lại được |
| Một shard khi xem danh sách, hỏi quyền đánh giá | Trả lỗi, không trả kết quả thiếu |
| Tin của CP sai | Vào bảng `message_quarantine`, không giữ dữ liệu khách; đọc được `correlationId` thì trả thêm `INVALID_REQUEST` |
| Một bản service dừng | Bản kia nhận việc trong khoảng 10 giây |

## 🔗 Liên kết kiến thức
- [[technical-documents/sdd/01-edge-security-resilience|SDD 01 Edge, Security]]
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD Sprint 5]]
