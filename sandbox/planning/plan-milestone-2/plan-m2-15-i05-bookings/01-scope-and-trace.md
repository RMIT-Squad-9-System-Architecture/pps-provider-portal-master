---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-21
---
# 🎯 PLAN-M2-15 - I05 Phạm vi và truy vết

> [!abstract] TL;DR
> I05 gồm màn Bookings của lễ tân và phần ẩn: nhận booking từ CP, giữ phòng, báo kết quả.
> 6 task, trong đó S5-45 được trễ sang Sprint 6.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/00-index|PLAN-M2-15]]

## Chuỗi truy vết US → AC → task → API → màn → service

| US | Điều kiện chấp nhận (AC) | Task | API, topic | Màn | Service |
|---|---|---|---|---|---|
| M2-07.3 | Danh sách công việc, chờ duyệt mới nhất lên đầu | S5-41 [#286](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/286) | `GET /bookings`, `/counts`, `/branches`, `/{id}` | Bookings | Booking |
| M2-07.3 | Chỉ lễ tân duyệt; từ chối, hủy, lưu trữ | S5-42 [#287](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/287) | `POST .../approval`, `/cancellation`; `PUT`, `DELETE .../workflow-archive`; `rs.booking.outcome` | Bookings | Booking |
| M2-07.2 | Số phòng không quá số khách; gửi inventory snapshot | S5-43 [#288](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/288) | `pp.booking.inventory-changed` | Room detail (số trống) | Booking, Catalogue |
| M2-07.1 | Lưu khách, hạng thành viên; trả lời kèm correlation ID | S5-44 [#289](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/289) | `rs.booking.quote`, `create`, `eligibility` | Bookings | Booking |
| M2-07.4 | Trạng thái hoàn tiền tách khỏi trạng thái hủy | S5-45 [#290](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/290) 🟡 | `POST .../funds-retry` | Bookings | Booking |
| M2-13.1 | Dữ liệu mẫu | S5-46 [#291](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/291) | Seed, `topics.txt` | Bookings | Booking, `pps-deploy` |

## Ngoài phạm vi

- Khách tự hủy từ CP (`rs.booking.cancel`, PP-API-08): contract có, không task Sprint 5 nào nhắc tới; làm cùng S5-45 (PQ-1502).
- PayPal thật (TD-07), giảm giá Premium (M2-07.6), API trạng thái booking cho CP (M2-07.8): Sprint 6.
- Booking của squad đối tác qua PMS: bảng đã có cột, chưa có luồng.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/05-bookings|PLAN-M2-08 I05]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]]
