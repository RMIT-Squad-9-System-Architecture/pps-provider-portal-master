---
id: PLAN-M2-46
tags: [planning, milestone-2, sprint-6, pps]
domain: I06
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🚢 S6-11 - Bật công tắc

> [!abstract] TL;DR
> Bật sau khi đợt nợ đã lên `main` và quyền Kafka đã khóa xong. Luong Chi Bach thao tác trên server.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/03-rollout/00-index|Rollout]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/03-rollout/02-verify-on-main|Kiểm trên main]]

## 1. Điều kiện

- [ ] PQ-4601 đã chốt (PQ-4502 đã chốt A2 ngày 30/12)
- [ ] Script chạy lại yêu thích ([[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/01-design|TD-I06-08]]) đã có trên `main` và đã thử trên laptop
- [ ] Đã qua [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/05-working-rules|Quy tắc làm code của cả đợt]]: đúng tên nhánh, agent đã kiểm và review, build và test sạch trước khi push
- [ ] PR phân quyền Kafka của `pps-deploy` (PR thứ 8), có dòng truyền biến, đã merge ([[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Rollout chung của cả đợt]])
- [ ] Event chạy bằng tài khoản `pp-event`, log không có lỗi quyền Kafka
- [ ] Topic `rs.event.notification` do CP tạo đã có trên broker

## 2. Xem các yêu thích đang chờ

Chạy ở database `event_notification`, chỉ đọc:

```sql
SELECT favorite_id, city_code, start_date, event_snapshot ->> 'name' AS event_name, due_at
FROM event_favorite_schedule
WHERE status = 'SCHEDULED' AND due_at <= now()
ORDER BY due_at;
```

- [ ] Có yêu thích thử thì gửi `REMOVED` cho yêu thích đó trước khi bật
- [ ] Báo Lam số gợi ý sẽ gửi ngay sau khi bật

## 3. Bật

- [ ] Đặt `PPS_EVENT_SUGGESTIONS_ENABLED=true` trong `ENV_M2`
- [ ] Chạy lại deploy Event Notification ở Máy 2 với tag đang chạy
- [ ] Container healthy, log không có lỗi
- [ ] Ghi biến vào DevOps registry (cùng TD-I03-06)
