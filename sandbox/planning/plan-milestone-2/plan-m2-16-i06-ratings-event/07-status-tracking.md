---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# 📍 PLAN-M2-16 - I06 Status Tracking

> [!abstract] TL;DR
> Cập nhật 2026-12-22. Rating xong ở laptop, 8/8 test; [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) chờ review, chưa lên `main`. Event 11/11 test, [Event Notification #5](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5) chờ review.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index|PLAN-M2-16]]

## Trạng thái task

| Task | Issue | Mức | Trạng thái | Chờ gì |
|---|---|---|---|---|
| S5-53 | [#298](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/298) | 🔴 | 🔵 [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) chờ review | Review; S5-09 (token) |
| S5-47 | [#292](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/292) | 🔴 | 🔵 [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) chờ review | Review; S5-09 (token) |
| S5-48 | [#293](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/293) | 🔴 | 🔵 [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) chờ review | Review; S5-09 (token) |
| S5-50 | [#295](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/295) | 🔴 | 🔵 [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) chờ review | Review; S5-09 (token) |
| S5-49 | [#294](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/294) | 🟡 | 🔵 [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) chờ review | Review; S5-09 (token) |
| S5-51 | [#296](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/296) | 🟡 | 🟡 Chờ review | [Event Notification #5](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5) |
| S5-52 | [#297](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/297) | 🟡 | 🟡 Chờ review | [Event Notification #5](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5), [Search #5](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5), [Deploy #26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26) |

## Đã kiểm ở laptop (2026-12-22)

- 8/8 test với PostgreSQL và Kafka thật: điểm khớp tính tay từ dữ liệu mẫu, số khớp ví dụ của contract, 4 lần gửi cùng `correlationId`, tin sai hoặc trùng không đổi dữ liệu.
- Trên web: mở màn thấy 4.0 với 24 lượt; bấm reload, tin mẫu thay CP trả lời thì số, bình luận và giờ lấy đổi theo. CP im lặng thì sau 10 giây vẫn hiện số cũ.
- Chưa kiểm: server, CP thật, Search nhận điểm từ Rating.

## Chi tiết từng task

### S5-53 Hạ tầng, dữ liệu mẫu

| | |
|---|---|
| **Sẽ làm** | Khai báo topic; thống kê và bình luận mẫu cho 2 provider |
| **Xong khi** | Mở màn Ratings thấy số mẫu; tính tay khớp |

### S5-47 Điểm tổng, bình luận

| | |
|---|---|
| **Sẽ làm** | Hai API đọc từ bản đã lưu; lọc, sắp xếp, phân trang bình luận |
| **Xong khi** | Màn hiện đúng, provider khác không thấy |

### S5-48 Ba hạng mục

| | |
|---|---|
| **Sẽ làm** | Service, Friendliness, Room: điểm, số lượt, % từng câu phản hồi, đúng số CP gửi |
| **Xong khi** | So khớp với tin mẫu của contract |

### S5-50 Điểm cho Search

| | |
|---|---|
| **Sẽ làm** | Có số mới từ CP thì gửi `pp.rating.summary-updated`; hỏi CP mỗi 10 phút nếu chốt PQ-1605 |
| **Xong khi** | Tin mẫu làm điểm trong event đổi; tin cũ hơn không làm đổi |

### S5-49 Hỏi CP khi reload

| | |
|---|---|
| **Sẽ làm** | Gửi yêu cầu, ghép trả lời, gửi lại 2, 4, 8 giây, tối đa 4 lần |
| **Xong khi** | Trả lời mẫu làm giờ lấy đổi; CP tắt thì vẫn xem được số cũ |

### S5-51 Nhận yêu thích sự kiện

| | |
|---|---|
| **Đã làm** | Ghi lịch khi `ADDED`, xóa khi `REMOVED`, đổi ngày thì tính lại (SM-13 T1, T8, T9, T10); bỏ tin trùng; tin sai vào `rs.event.favorite.dlt` |
| **Xong khi** | Tin mẫu ghi và xóa đúng dòng |

### S5-52 Hai provider điểm cao nhất

| | |
|---|---|
| **Đã làm** | Search trả 2 provider điểm cao nhất còn phòng mọi đêm của sự kiện; Event lưu kết quả (SM-13 T2 đến T7). T4 gộp lưu và gửi cho CP vào một bước nên cả hai có chung công tắc, đang tắt trên server tới M2-09.3 |
| **Xong khi** | 3 provider mẫu cùng thành phố, trả đúng 2 |

## 🔗 Liên kết kiến thức
- [[sandbox/status-tracking|Status Tracking chung]]
