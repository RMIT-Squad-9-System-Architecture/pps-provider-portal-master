---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-21
---
# 🔎 PLAN-M2-15 - I05 Kiểm trên main

> [!abstract] TL;DR
> Chưa chạy. Phần cần token chờ S5-07, S5-09 của I01.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/06-rollout/00-index|06-rollout]]

## Smoke test

- [ ] Workflow **deploy** xanh, container `booking` ở Máy 1 và Máy 2 healthy
- [ ] `owner.vn` thấy 12 booking chờ duyệt, trang đầu 10
- [ ] Tin quote rồi create mẫu: booking hiện ở màn; gửi lại không thêm booking
- [ ] Duyệt: có tin trên `rs.booking.outcome`; số trống ở Room detail giảm
- [ ] Hai tab cùng duyệt: tab sau thấy thông báo booking đã đổi
- [ ] `owner.th` mở booking của `owner.vn` bị `403`

## Log và Datadog

Lọc `service:booking`. Tìm `Every seed booking is in place` (seed xong) và `Outbox message ... not sent` (thường do CP chưa tạo `rs.booking.outcome`). Log không được có tên, email, điện thoại khách.

## Bằng chứng

Chưa có. Ghi link lượt deploy, ảnh màn và tin Kafka (đã che dữ liệu khách) vào issue của task.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/02-datadog-logs|Onboarding 02 Datadog]]
