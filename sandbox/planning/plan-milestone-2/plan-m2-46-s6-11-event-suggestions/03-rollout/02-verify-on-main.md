---
id: PLAN-M2-46
tags: [planning, milestone-2, sprint-6, pps]
domain: I06
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🔎 S6-11 - Kiểm trên main

> [!abstract] TL;DR
> Bốn bước. Xong khi CP nhận đúng tin `rs.event.notification`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/03-rollout/00-index|Rollout]]

| # | Làm | Phải thấy |
|---|---|---|
| 1 | Hẹn Lam, nhờ yêu thích một sự kiện ở Đà Nẵng còn dưới 60 ngày | Bảng `event_favorite_schedule` có dòng mới |
| 2 | Chờ khoảng 2 phút | Dòng đó thành `PUBLISHED` |
| 3 | Nhờ Lam xem bên CP | CP nhận đúng một gợi ý, có 0 đến 2 provider, link logo mở được |
| 4 | Xem tin dồn của `pp-event-responses` và topic `rs.event.favorite.dlt` | Tin dồn về 0, không có tin lỗi mới |

- Lệnh `smoke favorite` có sẵn dùng sự kiện sau 90 ngày, nên chưa tới hạn và **không** thử được gợi ý. Muốn dùng lệnh này thì phải đổi thành dưới 60 ngày.
- Yêu thích đã `PUBLISHED` thì không gỡ được bằng `REMOVED` (SM-13 T10), nên báo Lam trước đây là tin thử.

## Bằng chứng

Chưa chạy. Ghi ảnh, log và giờ kiểm ở đây, rồi đóng issue #319, #212 và mở khóa điều kiện của [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t06-ratings|T06]].
