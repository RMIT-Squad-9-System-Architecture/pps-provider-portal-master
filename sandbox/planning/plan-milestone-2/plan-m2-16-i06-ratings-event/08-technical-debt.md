---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🧾 PLAN-M2-16 - I06 Technical Debt

> [!abstract] TL;DR
> Rating đã code (2026-12-22). Dưới đây là phần hoãn và chỗ làm tắt.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index|PLAN-M2-16]]

**Plan trả nợ Sprint 6:** [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/00-index|PLAN-M2-45 I06-TD Nợ của Ratings & Event]]

## Việc trễ sang Sprint 6

- Bật `PPS_EVENT_SUGGESTIONS_ENABLED` trên server cùng M2-09.3: hỏi Search và gửi `rs.event.notification` cho CP.
- Gửi thông báo sự kiện cho CP và lịch 60 ngày (M2-09.3, M2-09.4).

## Chỗ làm tắt và rủi ro

| ID | Nợ dự kiến | Rủi ro | Trả khi |
|---|---|---|---|
| TD-I06-01 | Chỉ giữ 200 bình luận mới nhất (PQ-1604) | Provider lớn không lọc được bình luận cũ | Khi có provider vượt 200 |
| TD-I06-02 | Token giả ở local | Không còn | ✅ Xong 2026-12-26: dùng `pps-security-lib` |
| TD-I06-03 | Bình luận CP đã xóa vẫn còn tới lần reload sau | Hiện bình luận cũ một lúc | Mỗi lần reload thay cả danh sách |
| TD-I06-04 | Điểm mỗi 10 phút chỉ hỏi cho provider đã có trong bảng | Provider mới chưa có điểm ở Search tới khi mở màn Ratings | Chưa hẹn; không đổi ERD ở đợt nợ Sprint 6 (PQ-4202, 30/12) |
| TD-I06-05 | CP chưa có đánh giá nào cho provider mẫu thì lượt hỏi đầu tiên thay số mẫu bằng 0 | Demo thấy màn trống | ✅ Đã đóng 2026-12-23: CP có đánh giá mẫu cho `owner.vn`, `owner.th` |
| TD-I06-06 | Đếm số lần thử lại của Kafka nằm trong bộ nhớ, D06 §5.3 yêu cầu lưu bền | Service khởi động lại thì đếm lại từ đầu | Chưa hẹn; không đổi ERD ở đợt nợ Sprint 6 (PQ-4202, 30/12) |
| TD-I06-07 | Relay outbox của Rating, Event và dạng lỗi trả về của Rating giống TD-I03-13, TD-I03-14 | Không còn | ✅ Xong 2026-12-27: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/06-outbox-relay\|Outbox relay]]. Outbox của Event gửi tin độc lập, nên chỉ cần tách theo topic |
| TD-I06-08 | Chưa có cách chạy lại yêu thích vào `rs.event.favorite.dlt` vì `SEARCH_UNAVAILABLE`. Lịch dừng ở `DEAD_LETTERED`, chỉ chạy lại khi CP gửi `ADDED` với ngày mới (SM-13 T8), hoặc khách bỏ yêu thích rồi thêm lại (T9, T1) | Search hỏng lâu thì khách đó không nhận gợi ý. Hiện chưa ai bị vì công tắc đang tắt | Trước khi bật `PPS_EVENT_SUGGESTIONS_ENABLED` (M2-09.3), theo phát lại có kiểm soát ở D06 §5.5. Trả ở đợt nợ Sprint 6 bằng script, không đổi ERD ([[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/04-pending-questions/02-closed-history\|PQ-4502]], 30/12); chưa viết code |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
____
