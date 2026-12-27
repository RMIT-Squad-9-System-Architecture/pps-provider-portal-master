---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 📍 PLAN-M2-16 - I06 Status Tracking

> [!abstract] TL;DR
> Cập nhật 2026-12-27, đã gộp I01, đã sửa theo review ngày 2026-12-26. Rating 24/24 test; [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) chờ review lại, chưa lên `main`. Event 16/16 test, [Event Notification #5](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5) chờ review.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index|PLAN-M2-16]]

## Trạng thái task

| Task | Issue | Mức | Trạng thái | Chờ gì |
|---|---|---|---|---|
| S5-53 | [#298](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/298) | 🔴 | ✅ Done, merge và deploy 27/12 | [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) |
| S5-47 | [#292](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/292) | 🔴 | ✅ Done, merge và deploy 27/12 | [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) |
| S5-48 | [#293](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/293) | 🔴 | ✅ Done, merge và deploy 27/12 | [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) |
| S5-50 | [#295](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/295) | 🔴 | ✅ Done, merge và deploy 27/12 | [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) |
| S5-49 | [#294](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/294) | 🟡 | ✅ Done, merge và deploy 27/12 | [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) |
| S5-51 | [#296](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/296) | 🟡 | ✅ Done, merge và deploy 27/12 | [Event Notification #5](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5) |
| S5-52 | [#297](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/297) | 🟡 | ✅ Done, merge và deploy 27/12 | [Event Notification #5](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5), [Search #5](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5), [Deploy #26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26) |

## Đã kiểm ở laptop (2026-12-22)

- 13/13 test với PostgreSQL và Kafka thật: điểm khớp tính tay từ dữ liệu mẫu, số khớp ví dụ của contract, 4 lần gửi cùng `correlationId`, tin sai hoặc trùng không đổi dữ liệu.
- Trên web: mở màn thấy 4.0 với 24 lượt; bấm reload, tin mẫu thay CP trả lời thì số, bình luận và giờ lấy đổi theo. CP im lặng thì sau 10 giây vẫn hiện số cũ.
- Chưa kiểm: server, CP thật, Search nhận điểm từ Rating.

## Chi tiết từng task

### S5-53 Hạ tầng, dữ liệu mẫu

| | |
|---|---|
| **Làm được** | Topic của I06 khai báo trong `topics.txt`; `owner.vn` có 24 đánh giá mẫu, `owner.th` có 8 |
| **Code** | `RatingSeeder`; `pps-deploy`: `topics.txt`, `PPS_SEED_ENABLED` ở Máy 1 |
| **Test** | `theDemoNumbersMatchACountByHand` |
| **Còn lại** | Kiểm trên `main`. CP báo dữ liệu mẫu đã lên server ngày 2026-12-23 ([PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6)) |

### S5-47 Điểm tổng, bình luận

| | |
|---|---|
| **Làm được** | Điểm tổng, phân bố sao, bình luận lọc theo sao, sắp xếp, 5 dòng mỗi trang; provider chỉ thấy của mình |
| **Code** | `RatingController` → `RatingService` → `StatisticsRepository`, `ReviewRepository` |
| **Test** | `commentsAreCopiedFilteredSortedAndPaged`, `theDemoNumbersMatchACountByHand` |
| **Còn lại** | Kiểm trên `main` |

### S5-48 Ba hạng mục

| | |
|---|---|
| **Làm được** | Service, Friendliness, Room: điểm, số lượt, % từng câu phản hồi, đúng số CP gửi |
| **Code** | `RatingStatistics`, `Subcategory` |
| **Test** | `openingTheScreenAsksCpAndShowsExactlyItsNumbers` |
| **Còn lại** | Kiểm trên `main` |

### S5-50 Điểm cho Search

| | |
|---|---|
| **Làm được** | Mỗi 10 phút hỏi CP điểm tổng (PQ-1605); điểm đổi thì gửi `pp.rating.summary-updated`, không đổi hoặc cũ hơn thì không gửi |
| **Code** | `RatingScheduler` → `SummaryService` → `SummaryRepository` |
| **Test** | `summariesOfCpReachSearchOnlyWhenTheyChange` |
| **Còn lại** | Provider mới cần S5-22 (TD-I06-04); kiểm trên `main` |

### S5-49 Hỏi CP khi reload

| | |
|---|---|
| **Làm được** | Gửi yêu cầu, ghép trả lời, gửi lại sau 2, 4, 8 giây, tối đa 4 lần; CP im lặng thì vẫn hiện số cũ và báo `stale` |
| **Code** | `RequestService`, `RequestSender`, `AnswerListener`, `AnswerService` |
| **Test** | `aSilentCpGetsFourSendsAndTheOldNumbersStay`, `anErrorOfCpIsRetriedOnlyWhenItCanBe`, `wrongAndRepeatedAnswersChangeNothing` |
| **Còn lại** | Thử với CP thật |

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
