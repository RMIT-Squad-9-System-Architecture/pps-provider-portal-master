---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# 🎯 PLAN-M2-16 - I06 Phạm vi và truy vết

> [!abstract] TL;DR
> Rating Service lấy thống kê và bình luận từ CP qua Kafka, lưu lại và hiện cho provider. Event Notification nhận sự kiện khách yêu thích.
> 7 task: 4 bắt buộc (S5-47, 48, 50, 53), 3 được trễ (S5-49, 51, 52).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index|PLAN-M2-16]]

## Chuỗi truy vết US → AC → task → API → màn → service

| US | Điều kiện chấp nhận (AC) | Task | API, topic | Màn | Service |
|---|---|---|---|---|---|
| M2-08.1 | Điểm tổng 1 đến 5 và bình luận của provider | S5-47 [#292](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/292) 🔴 | `GET /ratings/me`, `/ratings/me/comments` | Ratings, Tổng quan | Rating |
| M2-08.2 | Service, Friendliness, Room: số lượt và % từng lựa chọn | S5-48 [#293](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/293) 🔴 | `GET /ratings/me` | Ratings | Rating |
| M2-08.3 | Hỏi CP có correlation ID, gửi lại khi lỗi | S5-49 [#294](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/294) 🟡 | `rs.rating.statistics`, `rs.rating.reviews` | Nút reload | Rating |
| M2-08.4 | Event điểm tổng cho Search | S5-50 [#295](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/295) 🔴 | `pp.rating.summary-updated` | Không | Rating |
| M2-09.1 | Chỉ dùng dữ liệu sự kiện của CP | S5-51 [#296](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/296) 🟡 | `rs.event.favorite` | Không | Event Notification |
| M2-09.2 | 2 provider điểm cao nhất của thành phố | S5-52 [#297](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/297) 🟡 | `pp.search.top-providers` | Không | Event Notification, Search |
| M2-13.1 | Dữ liệu mẫu | S5-53 [#298](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/298) 🔴 | Seed, `topics.txt` | Ratings | Rating, `pps-deploy` |

## Ngoài phạm vi

- Gửi thông báo sự kiện cho CP (`rs.event.notification`, M2-09.3) và lịch báo trước 60 ngày (M2-09.4): Sprint 6, 7.
- Provider trả lời bình luận: không có trong yêu cầu.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/06-ratings|PLAN-M2-08 I06]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]]
